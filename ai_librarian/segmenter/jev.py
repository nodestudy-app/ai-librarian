"""Jev (TypeSafe), the closed System One model, as a zero-shot boundary scorer: decision 0007's closed reference.

Jev answers the same typed question the satellite is asked, over the same window text, and returns the
probability of "yes" in one request. Here it is a `BoundaryScorer` like `LayaBoundaryModel`, so the same
calibration, evaluation and paired comparison read it, and the number it earns is comparable with S0's.

Three rules, all enforced and none only written down:

  public and synthetic text only   Nothing a student wrote is ever sent: the callers that reach this scorer
                                   take a synthetic corpus or a registered public anchor, never a path to
                                   participant data (decisions 0003 and 0007).
  never a teacher                  The provider's customer agreement (section 2.3 b) forbids using the service
                                   or its output to distil a model or to train one to imitate it, so a Jev
                                   checkpoint cannot label text for S2: `satellite label` refuses it.
  nothing degrades silently        A call that fails after its retries raises; a run never mixes two model
                                   versions (`jev-latest` is an alias that moves, so the version that
                                   answered is recorded and a second one stops the run).

Every answer is cached by the exact request, so a rerun costs nothing and a released cache reproduces the
number without the key. The key is read from an environment variable and never printed or stored.

Standard library only.
"""

from __future__ import annotations

import json
import math
import os
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from typing import Callable, Sequence

from ..retrieval.cache import DiskCache, cache_key
from .manifest import TrainingManifest
from .questions import QUESTIONS, Question, Window, render_state

BASE_URL = "https://api.typesafe.ai"
DEFAULT_MODEL = "jev-latest"
DEFAULT_KEY_ENV = "TYPESAFE_API_KEY"
DEFAULT_CACHE = "runs/cache/jev.sqlite3"
BACKBONE_PREFIX = "typesafe:"
RETRYABLE = frozenset({429, 500, 502, 503, 504})
_EPS = 1e-6                         # a probability is clipped here, so a margin is never infinite


class JevError(RuntimeError):
    def __init__(self, status: int, detail: str = ""):
        super().__init__(f"Jev answered HTTP {status}" + (f": {detail}" if detail else ""))
        self.status = status


Post = Callable[[dict], dict]


def _http_post(base_url: str, key: str, timeout: float) -> Post:
    def post(body: dict) -> dict:
        request = urllib.request.Request(
            f"{base_url}/v1/systemone", data=json.dumps(body, ensure_ascii=False).encode("utf-8"), method="POST",
            headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"})
        try:
            with urllib.request.urlopen(request, timeout=timeout) as response:
                return json.loads(response.read().decode("utf-8"))
        except urllib.error.HTTPError as error:
            raise JevError(error.code, error.read()[:200].decode("utf-8", "replace")) from None
        except (urllib.error.URLError, TimeoutError) as error:
            raise JevError(0, type(error).__name__) from None
    return post


def logit(p: float) -> float:
    p = min(1.0 - _EPS, max(_EPS, p))
    return math.log(p / (1.0 - p))


class JevBoundaryModel:
    """`margins(windows)`: the logit of p(boundary) per window, positive when a new topic starts there."""

    def __init__(self, question: Question, *, model: str = DEFAULT_MODEL, base_url: str = BASE_URL,
                 key_env: str = DEFAULT_KEY_ENV, cache: DiskCache | str | None = DEFAULT_CACHE, workers: int = 8,
                 timeout: float = 60.0, retries: int = 5, post: Post | None = None,
                 sleep: Callable[[float], None] = time.sleep):
        if question.qtype != "noul":
            raise ValueError(f"Jev is asked the yes/no primitive only; {question.id} is a {question.qtype}")
        self.question, self.requested_model, self.base_url, self.key_env = question, model, base_url, key_env
        self.workers, self.timeout, self.retries, self._sleep = workers, timeout, retries, sleep
        self.cache = DiskCache(cache) if isinstance(cache, str) else cache
        self._post = post
        self.served_by: set[str] = set()                    # the versions that answered, normally exactly one
        self.backbone = f"{BACKBONE_PREFIX}{model}"
        self.device = "api"

    @property
    def revision(self) -> str:
        """The model version that actually answered: `jev-latest` is an alias, so this is what a report pins."""
        if not self.served_by:
            return self.requested_model
        if len(self.served_by) > 1:
            raise RuntimeError(f"Jev answered from more than one version in one run: {sorted(self.served_by)}")
        return next(iter(self.served_by))

    def request_body(self, state: str) -> dict:
        return {"model": self.requested_model, "state": state, "questions": {"boundary": {
            "type": "noul", "instructions": self.question.instructions,
            "criteria": {"true": self.question.criteria["true"], "false": self.question.criteria["false"]}}}}

    def _transport(self) -> Post:
        if self._post is None:
            key = os.environ.get(self.key_env)
            if not key:
                raise RuntimeError(f"set {self.key_env} to the TypeSafe API key before scoring with Jev "
                                   "(every answer is cached, so a rerun over the same windows needs none)")
            self._post = _http_post(self.base_url, key, self.timeout)
        return self._post

    def _yes(self, state: str) -> float:
        body = self.request_body(state)
        key = cache_key("jev", body)
        if self.cache is not None:
            hit = self.cache.get_json("jev", key)
            if hit is not None:
                self.served_by.add(hit["model"])
                return hit["yes"]
        post = self._transport()
        for attempt in range(self.retries + 1):
            try:
                response = post(body)
                break
            except JevError as error:
                if error.status not in RETRYABLE or attempt == self.retries:
                    raise
                self._sleep(min(30.0, 2.0 ** attempt))
        yes = float(response["answers"]["boundary"]["noul"])
        model = str(response["model"])
        self.served_by.add(model)
        if self.cache is not None:
            self.cache.put_json("jev", key, {"yes": yes, "model": model})
        return yes

    def margins(self, windows: Sequence[Window], batch_size: int = 0) -> list[float]:
        """The same signature as the Laya scorer. `boundary_option` says which of the two answers means a
        boundary, so a question asked in the "same topic" polarity is flipped here and nowhere else."""
        states = [render_state(w) for w in windows]
        with ThreadPoolExecutor(max_workers=max(1, self.workers)) as pool:
            yes = list(pool.map(self._yes, states))
        _ = self.revision                                    # raises when two versions answered
        return [logit(p if self.question.boundary_option == 1 else 1.0 - p) for p in yes]

    @classmethod
    def load(cls, manifest: TrainingManifest, **options) -> JevBoundaryModel:
        """Rebuild the scorer a `satellite fit --scorer jev` run recorded. The cache named by the environment (or
        the default) answers every window it already holds without a key."""
        return cls(QUESTIONS[manifest.question], model=manifest.hyper.get("requested_model", DEFAULT_MODEL),
                   cache=os.environ.get("AI_LIBRARIAN_JEV_CACHE", DEFAULT_CACHE), **options)


def is_jev(manifest: TrainingManifest) -> bool:
    return manifest.backbone.startswith(BACKBONE_PREFIX)
