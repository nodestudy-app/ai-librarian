"""Ablation: the 2a confirmatory cells on five template corpora built from the 44-topic bank.
B - C and B - F, fact_rr on factual and fact_set_rr on multi-hop, pooled over the five corpora, with a document
bootstrap stratified by corpus (10,000 resamples, seed 20260915); NI margin 0.05 for B - C on factual fact_rr."""
import json, sys
from collections import defaultdict
from pathlib import Path
import numpy as np

M = Path(sys.argv[1]); OUT = Path(sys.argv[2])
SEEDS = [20261201, 20261202, 20261203, 20261204, 20261205]
CELLS = [("oracle", "lexical", "g-oracle-lexical"), ("oracle", "laya", "g-oracle-laya"),
         ("s0", "lexical", "g-s0-own-lexical"), ("s0", "laya", "g-s0-own-laya"),
         ("s2", "lexical", "g-s2-own-lexical"), ("s2", "laya", "g-s2-own-laya")]
METRICS = [("fact_rr", "factual"), ("fact_set_rr", "multi_hop"), ("contained_rr", "factual")]
rng = np.random.default_rng(20260915)
NB = 10000


def rows(p):
    return {r["item_id"]: r for r in json.loads(p.read_text(encoding="utf-8"))["rows"]}


def devices(p):
    return json.loads(p.read_text(encoding="utf-8")).get("selector_device")


out, lines = [], []
for seg, sel, cid in CELLS:
    for col, kind in METRICS:
        for other in ("C", "F"):
            strata = []   # per corpus: arrays of per-document (sum diff, n)
            devs = set()
            for s in SEEDS:
                d = M / f"c44_{s}" / cid / "reports"
                b, o = rows(d / "B.json"), rows(d / f"{other}_truncate.json")
                devs.add(devices(d / "B.json"))
                per = defaultdict(lambda: [0.0, 0])
                for k, rb in b.items():
                    if rb.get("kind") != kind or k not in o:
                        continue
                    vb, vo = rb.get(col), o[k].get(col)
                    if vb is None or vo is None:
                        continue
                    doc = k.split(":")[0]
                    per[doc][0] += vb - vo; per[doc][1] += 1
                arr = np.array(list(per.values()), dtype=float)
                strata.append(arr)
            S = np.concatenate([a[:, 0] for a in strata]); N = np.concatenate([a[:, 1] for a in strata])
            point = S.sum() / N.sum()
            boots = np.empty(NB)
            for i in range(NB):
                ss = nn = 0.0
                for a in strata:
                    idx = rng.integers(0, len(a), len(a))
                    ss += a[idx, 0].sum(); nn += a[idx, 1].sum()
                boots[i] = ss / nn
            lo, hi = np.percentile(boots, [2.5, 97.5])
            per_corpus = [round(float(a[:, 0].sum() / a[:, 1].sum()), 3) for a in strata]
            rec = {"segmenter": seg, "selector": sel, "metric": col, "kind": kind, "contrast": f"B-{other}",
                   "diff": round(float(point), 4), "low": round(float(lo), 4), "high": round(float(hi), 4),
                   "n_questions": int(N.sum()), "per_corpus": per_corpus, "selector_device": sorted(map(str, devs))}
            if col == "fact_rr" and other == "C":
                rec["noninferior_0.05"] = bool(lo > -0.05)
            out.append(rec)
OUT.mkdir(parents=True, exist_ok=True)
(OUT / "ablacao_44.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
for r in out:
    ni = "" if "noninferior_0.05" not in r else ("  NI" if r["noninferior_0.05"] else "  não-NI")
    print(f"{r['segmenter']:6} {r['selector']:7} {r['metric']:12} {r['contrast']}  {r['diff']:+.3f} [{r['low']:+.3f}; {r['high']:+.3f}]  n={r['n_questions']}  {r['per_corpus']}{ni} {r['selector_device']}")
