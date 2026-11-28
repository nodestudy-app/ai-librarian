"""The boundary-threshold grid of phase 2a (preregistration 8.1): for each satellite checkpoint, the thresholds that make
it cut at r times the oracle's boundary rate on the development corpus.

    python scripts/threshold_grid.py --dev runs/dev --checkpoints runs/sat --out docs/fase-2/grade-limiar.json

A threshold is not comparable between checkpoints (S1 cuts at 0.07, S0 at 0.57), so the sweep walks the cut rate instead.
The oracle cuts `rate` = boundaries / windows of `runs/dev` (seed 202). For each checkpoint and each r in `RATIOS`, the
threshold t(r) is the one for which exactly k = round(r * boundaries) windows have a calibrated p(boundary) >= t, the
rule `SatelliteSegmenter.predict_boundaries` applies. The probabilities are the ones the arm uses: `boundary_probabilities`
(margin over the fitted temperature), per document, windows pooled over the corpus. t is the midpoint between the k-th and
the (k+1)-th largest probability, rounded to 6 decimals, so it survives being printed on a command line. A point the
checkpoint cannot reach (k = 0 or k = every window; tied probabilities across the k-th cut; a gap smaller than the
rounding) is dropped from the file with its reason, before any confirmatory run. The checkpoint's own threshold, the one
in its manifest, is the ninth point (`label` "own"), with the rate it happens to cut at.

The file (`schema` 1) records the sha256 of `runs/dev/manifest.json`, the dev counts, and for each checkpoint its hub
revision and the sha256 of its manifest. It reads no corpus but `--dev` and runs no model but the checkpoints (torch, on
a machine that has it); nothing here calls an API.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from ai_librarian.experiment.corpus import load_corpus_documents  # noqa: E402
from ai_librarian.experiment.oracle import boundary_labels  # noqa: E402
from ai_librarian.segmenter.manifest import MANIFEST_FILE, TrainingManifest  # noqa: E402

SCHEMA = 1
RATIOS = (0.25, 0.5, 0.75, 1.0, 1.5, 2.0, 3.0, 4.0)
CHECKPOINTS = ("s0", "s1", "s2")
DECIMALS = 6


def sha256_file(path: Path | str) -> str:
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def dev_labels(dev: Path | str) -> list[int]:
    """The oracle's boundary label of every window of the development corpus, document by document."""
    labels: list[int] = []
    for doc in load_corpus_documents(dev):
        labels.extend(boundary_labels(doc))
    return labels


def checkpoint_probabilities(segmenter, dev: Path | str) -> list[float]:
    """Calibrated p(boundary) of every window of the development corpus, in the order of `dev_labels`."""
    probs: list[float] = []
    for doc in load_corpus_documents(dev):
        probs.extend(segmenter.boundary_probabilities(doc.sentences))
    return probs


def cut_count(probs: list[float], t: float) -> int:
    return sum(1 for p in probs if p >= t)


def threshold_for(probs_desc: list[float], k: int) -> tuple[float | None, str | None]:
    """The threshold that cuts exactly the k most probable windows, or None and why not."""
    n = len(probs_desc)
    if k <= 0:
        return None, "the target is zero cuts"
    if k >= n:
        return None, "the target is every window"
    hi, lo = probs_desc[k - 1], probs_desc[k]
    if hi == lo:
        return None, f"tied probabilities ({hi!r}) across the {k}-th cut: no threshold cuts exactly {k}"
    t = round((hi + lo) / 2, DECIMALS)
    if not 0.0 < t < 1.0:
        return None, f"the threshold {t} is not a probability strictly between 0 and 1"
    if cut_count(probs_desc, t) != k:
        return None, f"the gap between the {k}-th and the next probability is below {10 ** -DECIMALS}"
    return t, None


def checkpoint_grid(probs: list[float], oracle_boundaries: int, own_threshold: float, ratios=RATIOS) -> dict:
    n = len(probs)
    desc = sorted(probs, reverse=True)
    points, dropped = [], []
    for r in ratios:
        k = int(math.floor(r * oracle_boundaries + 0.5))
        t, why = threshold_for(desc, k)
        if t is None:
            dropped.append({"r": r, "target_cuts": k, "reason": why})
        else:
            points.append({"label": f"r{r:g}", "r": r, "target_cuts": k, "threshold": t, "cuts": k, "rate": k / n})
    cuts = cut_count(probs, own_threshold)
    points.append({"label": "own", "r": cuts / oracle_boundaries, "target_cuts": None, "threshold": own_threshold,
                   "cuts": cuts, "rate": cuts / n})
    return {"points": points, "dropped": dropped}


def compute(dev: Path | str, checkpoints: Path | str, names=CHECKPOINTS, ratios=RATIOS, loader=None) -> dict:
    """The whole file. `loader(directory)` returns a segmenter with `boundary_probabilities`; by default the real
    satellite (torch)."""
    if loader is None:
        from ai_librarian.segmenter.satellite import load_satellite as loader
    dev, checkpoints = Path(dev), Path(checkpoints)
    dev_manifest = dev / "manifest.json"
    if not dev_manifest.is_file():
        raise FileNotFoundError(f"{dev_manifest} not found: the grid is computed on the development corpus only")
    oracle = dev_labels(dev)
    n, boundaries = len(oracle), sum(1 for y in oracle if y)
    if not n or not boundaries:
        raise ValueError("the development corpus has no windows or no oracle boundary")
    out = {"schema": SCHEMA, "dev": {"corpus": dev.name, "manifest_sha256": sha256_file(dev_manifest), "windows": n,
                                     "oracle_boundaries": boundaries, "oracle_rate": boundaries / n},
           "ratios": list(ratios), "rounding_decimals": DECIMALS, "checkpoints": {}}
    for name in names:
        directory = checkpoints / name
        manifest = TrainingManifest.read(directory)
        probs = checkpoint_probabilities(loader(directory), dev)
        if len(probs) != n:
            raise ValueError(f"{name}: {len(probs)} probabilities for {n} windows")
        grid = checkpoint_grid(probs, boundaries, manifest.threshold, ratios)
        out["checkpoints"][name] = {"signal": manifest.signal, "backbone": manifest.backbone,
                                    "revision": manifest.revision,
                                    "manifest_sha256": sha256_file(directory / MANIFEST_FILE),
                                    "question": manifest.question, "temperature": manifest.temperature,
                                    "own_threshold": manifest.threshold, **grid}
    return out


def read_grid(path: Path | str) -> dict:
    """The file `compute` wrote, checked for what the sweep relies on."""
    grid = json.loads(Path(path).read_text(encoding="utf-8"))
    if grid.get("schema") != SCHEMA:
        raise ValueError(f"{path}: schema {grid.get('schema')!r}, expected {SCHEMA}")
    return grid


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--dev", type=Path, default=Path("runs/dev"), help="the development corpus (seed 202)")
    ap.add_argument("--checkpoints", type=Path, default=Path("runs/sat"), help="the directory holding s0, s1 and s2")
    ap.add_argument("--names", default=",".join(CHECKPOINTS))
    ap.add_argument("--out", type=Path, default=Path("docs/fase-2/grade-limiar.json"))
    a = ap.parse_args(argv)
    grid = compute(a.dev, a.checkpoints, tuple(x for x in a.names.split(",") if x))
    a.out.parent.mkdir(parents=True, exist_ok=True)
    a.out.write_text(json.dumps(grid, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    for name, c in grid["checkpoints"].items():
        print(f"{name}: {len(c['points'])} points, dropped {[(d['r'], d['reason']) for d in c['dropped']]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
