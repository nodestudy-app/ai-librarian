"""A content-addressed cache for every provider call the pipeline makes.

Embeddings, rerank scores and generated contexts are keyed by the provider's name and the exact
input, so a rerun pays nothing, two arms that embed the same text share the vector, and a released
cache file lets a reader reproduce a number without the provider's API key. One SQLite file, stdlib
only; `runs/` is outside git, and a cache that backs a number in the paper is published with it.
"""

from __future__ import annotations

import hashlib
import json
import sqlite3
import threading
from collections import Counter
from pathlib import Path


def cache_key(*parts) -> str:
    return hashlib.sha256(json.dumps(parts, ensure_ascii=False, sort_keys=True).encode("utf-8")).hexdigest()


class DiskCache:
    def __init__(self, path: str | Path):
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self._lock = threading.Lock()
        self._conn = sqlite3.connect(str(self.path), check_same_thread=False)
        self._conn.execute("CREATE TABLE IF NOT EXISTS cache (space TEXT NOT NULL, key TEXT NOT NULL, "
                           "value BLOB NOT NULL, PRIMARY KEY (space, key))")
        self._conn.commit()
        self.hits: Counter = Counter()
        self.misses: Counter = Counter()

    def get(self, space: str, key: str) -> bytes | None:
        with self._lock:
            row = self._conn.execute("SELECT value FROM cache WHERE space = ? AND key = ?", (space, key)).fetchone()
            (self.hits if row else self.misses)[space] += 1
        return row[0] if row else None

    def put(self, space: str, key: str, value: bytes) -> None:
        with self._lock:
            self._conn.execute("INSERT OR REPLACE INTO cache (space, key, value) VALUES (?, ?, ?)", (space, key, value))
            self._conn.commit()

    def get_json(self, space: str, key: str):
        raw = self.get(space, key)
        return None if raw is None else json.loads(raw.decode("utf-8"))

    def put_json(self, space: str, key: str, value) -> None:
        self.put(space, key, json.dumps(value, ensure_ascii=False).encode("utf-8"))

    def stats(self) -> dict:
        return {"path": str(self.path), "hits": dict(self.hits), "misses": dict(self.misses)}
