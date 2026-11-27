"""Unpack Koshorek et al.'s Wiki-727K and Wiki-50 into `eval/anchors/`, the Wiki-727K as a deterministic
sample.

The release is 727,746 articles in `wiki_727/{train,dev,test}/aa/bb/cc/<id>` (5.1 GB unpacked, 532 thousand
directories). The satellite is trained and scored on a few thousand windows, not on 700 thousand
articles, so this keeps an article only when `sha256(member path)` is divisible by that split's stride:
the same tarball and the same strides give the same files on any machine, and `SUBSET.json` records the
rule, the strides, the counts and the sha256 of the tarball it came from, so a report can say exactly
which sample it read. Use stride 1 for the whole release.

    python scripts/koshorek_subset.py --tar-727k wiki_727K.tar.bz2 --tar-50 wiki_test_50.tar.bz2 \
        --out eval/anchors --train-stride 100 --dev-stride 100 --test-stride 50

Nothing here executes anything from the archives: members are read as bytes and written as plain files,
and a member with an absolute path, a `..` or a link is refused.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
import tarfile
from pathlib import Path


def keep(member_name: str, stride: int) -> bool:
    """The sampling rule: stable under reordering, independent of the machine."""
    return stride <= 1 or int(hashlib.sha256(member_name.encode("utf-8")).hexdigest(), 16) % stride == 0


def _safe(name: str) -> bool:
    parts = name.split("/")
    return not name.startswith("/") and ".." not in parts and ":" not in parts[0]


def sha256_of(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        while chunk := f.read(1 << 22):
            h.update(chunk)
    return h.hexdigest()


def extract(tar_path: Path, dest: Path, strip: str, strides: dict[str, int] | None = None) -> dict:
    """Write the kept regular files of `tar_path` under `dest`, with `strip` removed from the front of
    each name. `strides` maps a top-level split ('train', 'dev', 'test') to its stride; None keeps all."""
    seen: dict[str, int] = {}
    kept: dict[str, int] = {}
    with tarfile.open(tar_path, "r|bz2") as tar:                 # a stream: the archive is read once
        for m in tar:
            if not m.isfile():
                if m.issym() or m.islnk() or m.isdev():
                    raise ValueError(f"{tar_path.name}: refusing link or device member {m.name}")
                continue
            if not _safe(m.name):
                raise ValueError(f"{tar_path.name}: refusing unsafe member name {m.name!r}")
            rel = m.name[len(strip):].lstrip("/") if m.name.startswith(strip) else m.name
            split = rel.split("/")[0] if strides else "all"
            seen[split] = seen.get(split, 0) + 1
            if strides is not None and not keep(m.name, strides.get(split, 1)):
                continue
            out = dest / rel
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_bytes(tar.extractfile(m).read())
            kept[split] = kept.get(split, 0) + 1
    return {"articles_in_release": dict(sorted(seen.items())), "articles_kept": dict(sorted(kept.items()))}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--tar-727k", type=Path, required=True)
    ap.add_argument("--tar-50", type=Path, required=True)
    ap.add_argument("--out", type=Path, default=Path("eval/anchors"))
    ap.add_argument("--train-stride", type=int, default=100)
    ap.add_argument("--dev-stride", type=int, default=100)
    ap.add_argument("--test-stride", type=int, default=50)
    a = ap.parse_args(argv)

    strides = {"train": a.train_stride, "dev": a.dev_stride, "test": a.test_stride}
    big = extract(a.tar_727k, a.out / "wiki727k" / "wiki_727", strip="wiki_727/", strides=strides)
    (a.out / "wiki727k" / "SUBSET.json").write_text(json.dumps({
        "source": "wiki_727K.tar.bz2 (github.com/koomri/text-segmentation, the authors' Dropbox folder)",
        "source_sha256": sha256_of(a.tar_727k),
        "rule": "keep a member iff int(sha256(member path), 16) % stride == 0; stride 1 keeps all",
        "strides": strides, **big}, indent=1) + "\n", encoding="utf-8")

    small = extract(a.tar_50, a.out / "wiki50" / "wiki_50", strip="data/")
    (a.out / "wiki50" / "SUBSET.json").write_text(json.dumps({
        "source": "wiki_test_50.tar.bz2 (same folder)", "source_sha256": sha256_of(a.tar_50),
        "rule": "all 50 articles, `data/<id>` unpacked as `wiki_50/<id>`", **small}, indent=1) + "\n", encoding="utf-8")
    print(json.dumps({"wiki727k": big, "wiki50": small}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
