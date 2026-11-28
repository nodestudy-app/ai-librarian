"""The confirmatory analysis of phase 2a: B against C and F, cell by cell, over several corpora (pre-registration, sections 6, 7, 8.1).

    python scripts/confirm_2a.py [NAME=]DIR_OR_GRID [[NAME=]DIR_OR_GRID ...] [--out-dir <dir>] [--confirmatory-rule truncate]
        [--n-boot-confirmatory 50000] [--n-boot-other 10000] [--seed 20260915] [--delta 0.05] [--allow-missing]

Each input is one corpus: a `grid.json` (or the directory that holds it) in the format of `scripts/sweep_2a.py`, whose
cells say which reports they hold (`runs: [{name, report}]`, a report path being absolute or relative to the grid file)
and may carry `status`: confirmatory | descriptive | ablation | exploratory. A cell without `status` is exploratory.
A directory that has no grid.json but has `e2_budget/` is read as a pilot results directory
(`experiment/results/<run>/`, the layout of `scripts/record_comparisons.py`); a pilot has no exact-budget runs, so then
the confirmatory rule defaults to `standard`.

Runs read per cell: `B`, and `C`, `F` (the standard rule: whole chunks), `C_truncate`, `F_truncate`, `C_fill`, `F_fill`.
The rule `--confirmatory-rule` (truncate) takes the cell's status; the other rules are descriptive (standard) or
ablation (fill), with intervals and no test. A confirmatory cell must be one of {oracle, S0, S2} x {lexical, laya}
selector (S1 is exploratory whatever the label says).

What it computes, for each cell and rule and comparison (B - C, B - F), in questions pooled over corpora:
  - fact_rr and contained_rr over the factual questions, fact_set_rr over the multi-hop ones (the three families, Holm
    at 0.05 over the cells that are confirmatory in each), and as descriptive fact_rr over all questions and fact_hit;
  - exception, `NONINFERIORITY` (default: B - C on fact_rr of the factual questions, where C is at the ceiling and B - C
    cannot be positive): those cells get a one-sided non-inferiority test, H0 difference <= -delta against H1 > -delta,
    with p = P*(d* <= -delta) over the document resamples (the percentile convention of the other p, floor 1/n_boot, no
    factor 2; `ai_librarian/analysis/stats2a.py`, `summarise`). Holm runs over the whole family, mixing these one-sided p
    with the two-sided p of the other cells. Reading: "B não inferior" (Holm's p under 0.05) or "inferioridade não
    descartada"; `below_zero` is descriptive (the 95% interval wholly below zero). Equivalence does not apply to them:
    `noninferiority_margin_needed` = (z_.95 + z_.8) SE and its Holm worst case (z_{1-.05/k} + z_.8) SE replace it.
  - the mean difference, its 95% interval, a two-sided p, and for the confirmatory cells the reading (B above / B below
    when Holm's p is under 0.05; equivalent by TOST against +-delta at a 90% interval with Holm over the TOST p;
    inconclusive; TOST's Holm runs over the two-sided cells of the family only, the 6 of B - F in fact_rr, since
    equivalence does not apply to the non-inferiority cells), the cells without power for equivalence (margin needed
    above delta, and in Holm's worst case over those same cells), the stable sign (Holm significant and the same sign
    in at least ceil(0.8 k) of the k corpora that have the metric, with a warning when k is below the number of
    catalogues), and as sensitivities the two-stage
    bootstrap and DerSimonian-Laird with the Hartung-Knapp interval;
  - the manipulation check of section 4 on every confirmatory cell and curve point, per corpus: the mean sent_tokens of
    C and of F between 98% and 100% of B's (exact-budget rules only; the standard rule is 3-15% below B by design), no
    question of C or F above B, and a clean code_commit (no `+dirty`, none missing) in B and in the arm. A cell that
    fails is an "instrument failure": it leaves its families (Holm over the cells that remain, with a warning), gets no
    reading, and is listed; a curve with a failed point leaves the Holm of the curves;
  - the fact_rr x contained_rr disagreements per cell (section 2): per arm and factual question, where the two metrics
    credit different positions, by cause, (a) fact_rr above contained_rr (the fact found outside the expected page) and
    (b) contained_rr above fact_rr (the expected page without the sentence); and whether the two readings differ, with
    "B não inferior" compatible with "B acima" and "equivalente" and "inferioridade não descartada" with "B abaixo"
    and "inconclusiva";
  - the curves of the sweep (cells of one segmenter and selector ordered by their axis, `r` or else `threshold` or
    `top_k`): simultaneous max-t band, intersection-union p of crossing zero, the crossing's position and interval, and
    Holm over the confirmatory curves ({B - C, B - F} x {S0, S2} x {lexical, laya} on fact_rr of the factual questions).

Resampling is by document, stratified by corpus (`ai_librarian/analysis/stats2a.py`). Output: `confirm_2a.json` and
`confirm_2a.md` in `--out-dir`.
"""

from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from ai_librarian.analysis import stats2a as st  # noqa: E402
from ai_librarian.eval import document_of  # noqa: E402

STATUSES = ("confirmatory", "descriptive", "ablation", "exploratory")
RULES = {"standard": ("C", "F"), "truncate": ("C_truncate", "F_truncate"), "fill": ("C_fill", "F_fill")}
COMPARISONS = ("B-C", "B-F")
# key -> (source column, subset of questions); the first three are the pre-registered families
METRICS = {"fact_rr@factual": ("fact_rr", "factual"), "contained_rr@factual": ("contained_rr", "factual"),
           "fact_set_rr@multi_hop": ("fact_set_rr", "multi_hop"), "fact_rr@all": ("fact_rr", None),
           "fact_hit@all": ("fact_hit", None)}
FAMILIES = ("fact_rr@factual", "contained_rr@factual", "fact_set_rr@multi_hop")
CONFIRM_SEGMENTERS, CONFIRM_SELECTORS = {"oracle", "s0", "s2"}, {"lexical", "laya"}
# Family -> comparisons tested for non-inferiority (H0: difference <= -delta, one-sided) instead of two-sided zero + TOST.
# Where C's score is at the ceiling (fact_rr on the template factual questions is always 1.0) B - C cannot be positive,
# so "B above" is unreachable and the question is whether B is not worse than C by more than delta. Add a family
# (e.g. "contained_rr@factual") or a comparison here to extend it; Holm still runs over every cell of the family.
NONINFERIORITY = {"fact_rr@factual": ("B-C",)}
CURVE_SEGMENTERS = {"s0", "s2"}
CURVE_METRIC = "fact_rr@factual"
ALIASES = {"satellite": "laya", "satelite": "laya"}
EXPECTED_FAMILY = 12
DEFAULT_TOP_K = 5


# ------------------------------------------------------------------------------------------------- loading

def pilot_grid(root: Path) -> dict:
    """A results directory of `record_comparisons.py` as a grid: one cell per (segmenter, selector) it holds."""
    def runs(b: Path, c: Path, f: Path) -> list[dict] | None:
        return [{"name": n, "report": str(p)} for n, p in (("B", b), ("C", c), ("F", f))] if all(
            p.is_file() for p in (b, c, f)) else None

    cells = []
    layout = [("oracle", "lexical", root / "e1" / "B.json", root / "e1" / "C.json", root / "e1" / "F.json")]
    layout += [(s, "lexical", root / "e2_budget" / f"B_{s}.json", root / "e2_budget" / f"C_{s}.json",
                root / "e2_budget" / f"F_{s}.json") for s in ("s0", "s1", "s2")]
    layout += [("oracle", "laya", root / "e1_laya" / "B.json", root / "e1_laya" / "C.json", root / "e1_laya" / "F.json")]
    for seg, sel, b, c, f in layout:
        r = runs(b, c, f)
        if r:
            ok = seg in CONFIRM_SEGMENTERS and sel in CONFIRM_SELECTORS
            cells.append({"id": f"{seg}-{sel}", "block": "pilot", "segmenter": seg, "selector": sel, "threshold": None,
                          "top_k": None, "status": "confirmatory" if ok else "exploratory", "runs": r})
    return {"cells": cells, "pilot": True}


def load_input(spec: str) -> list[tuple[str, dict, Path]]:
    """One or more corpora from one input: a schema-2 grid.json holds all its corpora (`corpus_name` on each cell, the
    cell ids prefixed with it); an older grid or a pilot directory holds one."""
    name, _, path = spec.rpartition("=") if "=" in spec and not Path(spec).exists() else ("", "", spec)
    path = Path(path)
    if path.is_dir():
        name = name or path.name
        if (path / "grid.json").is_file():
            path = path / "grid.json"
        elif (path / "e2_budget").is_dir():
            return [(name, pilot_grid(path), path)]
        else:
            raise FileNotFoundError(f"{path}: no grid.json and no e2_budget/ (a pilot results directory)")
    elif not name:
        name = path.parent.name
    grid = json.loads(path.read_text(encoding="utf-8"))
    if not any("corpus_name" in c for c in grid["cells"]):
        return [(name, grid, path.parent)]
    out = []
    for cn in dict.fromkeys(c["corpus_name"] for c in grid["cells"]):
        cells = []
        for c in grid["cells"]:
            if c["corpus_name"] == cn:
                c = dict(c)
                c["id"] = c["id"].removeprefix(f"{cn}__")
                cells.append(c)
        out.append((cn, {"cells": cells, "catalogue": cells[0].get("catalogue", 40)}, path.parent))
    return out


_REPORTS: dict[Path, dict] = {}
# Section 4: C and F at 98% to 100% of B's mean sent_tokens, no question above B, a clean code_commit
BUDGET_LOW, BUDGET_HIGH = 0.98, 1.0
# Section 2: a non-inferiority reading of fact_rr and a two-sided reading of contained_rr that are not different verdicts
COMPATIBLE = {frozenset(p) for p in (("B não inferior", "B acima"), ("B não inferior", "equivalente"),
                                     ("inferioridade não descartada", "B abaixo"),
                                     ("inferioridade não descartada", "inconclusiva"))}


def report_of(path: Path) -> dict:
    if path not in _REPORTS:
        _REPORTS[path] = json.loads(path.read_text(encoding="utf-8"))
    return _REPORTS[path]


def rows_of(path: Path) -> list[dict]:
    return report_of(path)["rows"]


def readings_compatible(a: str, b: str) -> bool:
    return a == b or frozenset((a, b)) in COMPATIBLE


def _resolve(report: str, base: Path) -> Path:
    p = Path(report)
    return p if p.is_absolute() or p.exists() else base / p


def _cell_meta(cell: dict) -> dict:
    sel = str(cell.get("selector"))
    block = cell.get("block")
    if block == "selector":
        x, axis = cell.get("top_k"), "top_k"
    elif cell.get("r") is not None:
        x, axis = cell.get("r"), "r"
    else:
        x, axis = cell.get("threshold"), "threshold"
    also = list(cell.get("also") or [])
    top_k = DEFAULT_TOP_K if (block != "selector" and "exploratory" in also and cell.get("top_k") is None) else (
        cell.get("top_k") if block == "selector" else None)
    return {"id": cell["id"], "segmenter": str(cell.get("segmenter")), "selector": ALIASES.get(sel, sel),
            "block": block, "x": None if x is None else float(x), "axis": axis, "point": cell.get("point", "?"),
            "top_k_x": top_k, "also": also, "status_raw": cell.get("status"),
            "run_status": {r["name"]: r["status"] for r in cell.get("runs", []) if r.get("status")},
            "catalogue": cell.get("catalogue")}


def _value(row: dict, col: str):
    v = row.get(col if col != "fact_hit" else "fact_rr")
    if v is None:
        return None
    return (1.0 if float(v) > 0 else 0.0) if col == "fact_hit" else float(v)


def is_noninferiority(key: tuple) -> bool:
    """Whether the estimand (cell, rule, comparison, metric) is tested for non-inferiority (see NONINFERIORITY)."""
    return key[2] in NONINFERIORITY.get(key[3], ())


def _sign(x: float) -> int:
    return (x > 0) - (x < 0)


# ------------------------------------------------------------------------------------------ building the data

class Data:
    """Per corpus, the documents and, per estimand, the per-document sums and counts of the differences."""

    def __init__(self, inputs: list[tuple[str, dict, Path]], rules: tuple[str, ...], allow_missing: bool):
        self.names = [n for n, _, _ in inputs]
        if len(set(self.names)) != len(self.names):
            raise ValueError(f"two corpora with the same name: {self.names}")
        self.rules, self.missing = rules, []
        self.meta: dict[str, dict] = {}
        self.cells = []                                         # per corpus: [(meta, {run name: Path})]
        for _, grid, base in inputs:
            per = []
            for cell in grid["cells"]:
                m = _cell_meta(cell)
                runs = {r["name"]: _resolve(r["report"], base) for r in cell.get("runs", [])}
                per.append((m, runs))
                prev = self.meta.setdefault(m["id"], m)
                if (prev["segmenter"], prev["selector"], prev["x"]) != (m["segmenter"], m["selector"], m["x"]):
                    raise ValueError(f"cell {m['id']} is not the same cell in every corpus")
                if prev["status_raw"] != m["status_raw"]:
                    prev["status_raw"] = _lowest(prev["status_raw"], m["status_raw"])
            self.cells.append(per)
        self.docs = []                                          # per corpus: {document: index}
        for per in self.cells:
            docs = set()
            for m, runs in per:
                for name, p in runs.items():
                    if p.is_file() and (name == "B" or name in sum(RULES.values(), ())):
                        docs |= {document_of(r["item_id"]) for r in rows_of(p)}
            self.docs.append({d: i for i, d in enumerate(sorted(docs))})
        self.sizes = [len(d) for d in self.docs]
        self.offsets = [sum(self.sizes[:i]) for i in range(len(self.sizes))]
        total = sum(self.sizes)
        self.est: dict[tuple, dict] = {}
        self.discord: dict[tuple, dict] = {}
        self.manip: dict[tuple, list[dict]] = {}                # (cell, rule, comparison) -> per corpus check
        self._total = total
        for ci, per in enumerate(self.cells):
            for m, runs in per:
                for rule in rules:
                    self._cell(ci, m, runs, rule, allow_missing)
        if self.missing and not allow_missing:
            raise FileNotFoundError(f"{len(self.missing)} report(s) missing: {self.missing[:3]}")

    def _cell(self, ci: int, m: dict, runs: dict, rule: str, allow_missing: bool) -> None:
        names = {"B": "B", "B-C": RULES[rule][0], "B-F": RULES[rule][1]}
        if any(n not in runs for n in names.values()):
            return                                              # this cell has no such budget rule
        absent = [str(runs[n]) for n in names.values() if not runs[n].is_file()]
        if absent:
            self.missing += absent
            return
        for comp in COMPARISONS:
            b, o = rows_of(runs["B"]), rows_of(runs[names[comp]])
            if [r["item_id"] for r in b] != [r["item_id"] for r in o]:
                raise ValueError(f"{m['id']}: B and {names[comp]} do not score the same items in the same order")
            for mk, (col, subset) in METRICS.items():
                key = (m["id"], rule, comp, mk)
                S, N = None, None
                for rb, ro in zip(b, o):
                    if subset is not None and rb.get("kind") != subset:
                        continue
                    vb, vo = _value(rb, col), _value(ro, col)
                    if vb is None or vo is None:
                        continue
                    if S is None:
                        e = self.est.setdefault(key, {"S": np.zeros(self._total), "N": np.zeros(self._total),
                                                      "corpora": []})
                        S, N = e["S"], e["N"]
                        e["corpora"].append(ci)
                    j = self.offsets[ci] + self.docs[ci][document_of(rb["item_id"])]
                    S[j] += vb - vo
                    N[j] += 1
            self._discordances((m["id"], rule, comp), b, o, comp[-1])
            self._manipulation(ci, (m["id"], rule, comp), runs["B"], runs[names[comp]], rule)

    def _manipulation(self, ci: int, key: tuple, path_b: Path, path_o: Path, rule: str) -> None:
        """The manipulation check of section 4 for one arm of one cell in one corpus."""
        b, o = rows_of(path_b), rows_of(path_o)
        tb, to = [r.get("sent_tokens") for r in b], [r.get("sent_tokens") for r in o]
        reasons = []
        if None in tb or None in to or not tb:
            ratio, above = None, None
            reasons.append("sent_tokens ausente")
        else:
            mean_b = sum(tb) / len(tb)
            ratio = (sum(to) / len(to)) / mean_b if mean_b > 0 else None
            above = sum(1 for x, y in zip(tb, to) if y > x)
            if rule != "standard" and (ratio is None or not BUDGET_LOW <= ratio <= BUDGET_HIGH):
                shown = "?" if ratio is None else f"{100 * ratio:.2f}"
                reasons.append(f"média de sent_tokens {shown}% da de B, fora de [{100 * BUDGET_LOW:g}%, {100 * BUDGET_HIGH:g}%]")
            if above:
                reasons.append(f"{above} pergunta(s) acima de B")
        commits = {"B": report_of(path_b).get("code_commit"), key[2][-1]: report_of(path_o).get("code_commit")}
        for arm, commit in commits.items():
            if not commit:
                reasons.append(f"code_commit ausente em {arm}")
            elif "+dirty" in str(commit):
                reasons.append(f"code_commit +dirty em {arm}")
        self.manip.setdefault(key, []).append({"corpus": self.names[ci], "ratio": ratio, "questions_above_b": above,
                                               "code_commit": commits, "reasons": reasons})

    def _discordances(self, key: tuple, b: list[dict], o: list[dict], other: str) -> None:
        """Section 2: per arm (B and the other one) and factual question, whether fact_rr and contained_rr credit
        different positions, by cause: (a) fact_rr above contained_rr, the fact found outside the expected page (in
        another document or another page); (b) contained_rr above fact_rr, a text of the expected page without the
        sentence of the fact. With only the two positions in the report the two causes cover every disagreement."""
        rec = self.discord.setdefault(key, {arm: {"questions": 0, "discordant": 0, "a": 0, "b": 0} for arm in ("B", other)})
        for arm, rows in (("B", b), (other, o)):
            for r in rows:
                if r.get("kind") != "factual":
                    continue
                f, c = r.get("fact_rr"), r.get("contained_rr")
                if f is None or c is None:
                    continue
                a = rec[arm]
                a["questions"] += 1
                if f != c:
                    a["discordant"] += 1
                    a["a" if f > c else "b"] += 1


def _lowest(a, b):
    order = {None: 3, "exploratory": 3, "ablation": 2, "descriptive": 1, "confirmatory": 0}
    return a if order.get(a, 3) >= order.get(b, 3) else b


def resolve_status(meta: dict, rule: str, confirmatory_rule: str, warnings: set) -> str:
    """The status of one cell's runs under one rule. In a schema-2 grid it is the run's own (`runs[].status`); an older
    grid or a pilot has the cell's, taken for `confirmatory_rule` only (the other rules: standard is descriptive, the
    rest ablation). A confirmatory label is the family's when the cell is oracle or the checkpoint's own point of the
    granularity block, one of {oracle, s0, s2} x {lexical, laya}; any other confirmatory cell is a point of a curve."""
    run = meta["run_status"].get(RULES[rule][0])
    if run is not None:
        status = run
    elif rule != confirmatory_rule:
        return "descriptive" if rule == "standard" else "ablation"
    else:
        status = meta["status_raw"] or "exploratory"
    if status not in STATUSES:
        raise ValueError(f"cell {meta['id']}: status {status!r} is not one of {STATUSES}")
    if status == "confirmatory":
        slot = meta["segmenter"] in CONFIRM_SEGMENTERS and meta["selector"] in CONFIRM_SELECTORS
        if not slot:
            warnings.add(f"cell {meta['id']} is labelled confirmatory but is not one of {{oracle, s0, s2}} x "
                         "{lexical, laya}: read as exploratory")
            return "exploratory"
        if meta["point"] not in ("?", "own", None) or (meta["point"] is None and meta["segmenter"] != "oracle"):
            return "curve_point"
        if meta["block"] not in (None, "granularity", "pilot"):
            return "exploratory"
    return status


# -------------------------------------------------------------------------------------------------- the analysis

def analyse(inputs: list[tuple[str, dict, Path]], *, confirmatory_rule: str = "truncate", n_confirm: int = st.N_CONFIRMATORY,
            n_other: int = st.N_OTHER, seed: int = st.SEED, delta: float = st.DELTA, allow_missing: bool = False) -> dict:
    rules = tuple(RULES)
    data = Data(inputs, rules, allow_missing)
    warnings: set[str] = set()
    k_corpora = len(data.names)
    if not any(m["status_raw"] or m["run_status"] for m in data.meta.values()):
        warnings.add("no cell carries a status: everything is exploratory and nothing is tested")
    result = {"meta": {"corpora": data.names, "documents": dict(zip(data.names, data.sizes)),
                       "confirmatory_rule": confirmatory_rule, "seed": seed, "n_boot_confirmatory": n_confirm,
                       "n_boot_other": n_other, "delta": delta, "expected_family_size": EXPECTED_FAMILY}}

    # status of every estimand
    status: dict[tuple, str] = {}
    for key in data.est:
        cell, rule, comp, mk = key
        s = resolve_status(data.meta[cell], rule, confirmatory_rule, warnings)
        s = s if (s != "confirmatory" or mk in FAMILIES) else "descriptive"
        if s in ("confirmatory", "curve_point") and any(c["reasons"] for c in data.manip.get(key[:3], [])):
            s = "instrument_failure"                            # section 4: reported as such, not read
        status[key] = s
    failures = sorted({k[:3] for k, s in status.items() if s == "instrument_failure"})
    result["instrument_failures"] = [
        {"cell": c, "rule": r, "comparison": cp,
         "status_without_failure": resolve_status(data.meta[c], r, confirmatory_rule, set()),
         "by_corpus": [x for x in data.manip[(c, r, cp)] if x["reasons"]]} for c, r, cp in failures]
    if failures:
        warnings.add(f"{len(failures)} cell(s) failed the manipulation check of section 4 (instrument failure): they "
                     "leave their families, Holm is over the cells that remain, and they are listed apart")
    keys = sorted(data.est, key=lambda k: (data.meta[k[0]]["segmenter"], data.meta[k[0]]["selector"],
                                           data.meta[k[0]]["x"] if data.meta[k[0]]["x"] is not None else -1, k))
    confirm_keys = [k for k in keys if status[k] == "confirmatory"]
    other_keys = [k for k in keys if status[k] != "confirmatory"]
    stack = lambda ks, f: np.stack([data.est[k][f] for k in ks], axis=1) if ks else np.zeros((data._total, 0))  # noqa: E731

    rows: dict[tuple, dict] = {}
    for ks, n_boot in ((confirm_keys, n_confirm), (other_keys, n_other)):
        for k, s in zip(ks, st.summaries(stack(ks, "S"), stack(ks, "N"), data.sizes, n_boot=n_boot, seed=seed, delta=delta)):
            rows[k] = s
    for k in keys:
        e, row = data.est[k], rows[k]
        sl = [slice(data.offsets[c], data.offsets[c] + data.sizes[c]) for c in range(k_corpora)]
        per = []
        for c in e["corpora"]:
            lv = st.linearised_variance(e["S"][sl[c]], e["N"][sl[c]])
            n_c = float(e["N"][sl[c]].sum())
            theta = float(e["S"][sl[c]].sum() / n_c) if n_c else None
            per.append({"corpus": data.names[c], "mean": theta, "questions": int(n_c),
                        "documents": int((e["N"][sl[c]] > 0).sum()), "variance": lv[1] if lv else None})
        row.update({"cell": k[0], "rule": k[1], "comparison": k[2], "metric": k[3], "status": status[k],
                    "segmenter": data.meta[k[0]]["segmenter"], "selector": data.meta[k[0]]["selector"],
                    "questions": int(e["N"].sum()), "documents": int((e["N"] > 0).sum()), "by_corpus": per})
        if status[k] != "confirmatory":
            row.pop("p", None), row.pop("p_tost", None), row.pop("p_ni", None)   # no test outside the confirmatory cells

    # families: Holm, readings, stability, sensitivities
    families = {}
    for fam in FAMILIES:
        fk = [k for k in confirm_keys if k[3] == fam]
        if not fk:
            warnings.add(f"family {fam} has no confirmatory cell: nothing is tested in it")
            continue
        ni = [is_noninferiority(k) for k in fk]
        # one Holm over the family, mixing the one-sided p of the non-inferiority cells (p_ni) with the two-sided p of the rest
        adj = st.holm([rows[k]["p_ni"] if f else rows[k]["p"] for k, f in zip(fk, ni)])
        # TOST's Holm runs over the two-sided cells only: equivalence does not apply to the non-inferiority ones, so in
        # fact_rr it is over the 6 cells of B - F (pre-registration, section 7)
        two_sided = [k for k, f in zip(fk, ni) if not f]
        tost = dict(zip(two_sided, st.holm([rows[k]["p_tost"] for k in two_sided])))
        adj_t = [tost.get(k) for k in fk]
        worst_tost = 0.05 / max(len(two_sided), 1)
        if len(fk) != EXPECTED_FAMILY:
            warnings.add(f"family {fam} has {len(fk)} confirmatory cells, not {EXPECTED_FAMILY}: Holm is over {len(fk)}")
        two = st.summaries(stack(fk, "S"), stack(fk, "N"), data.sizes, n_boot=n_other, seed=seed, scheme="two_stage",
                           delta=delta)
        for k, pa, pt, ts, is_ni in zip(fk, adj, adj_t, two, ni):
            row = rows[k]
            row["p_holm"], row["p_tost_holm"] = pa, pt
            row["test"] = "noninferiority" if is_ni else "two_sided"
            if is_ni:
                row["reading"] = "B não inferior" if pa < 0.05 else "inferioridade não descartada"
                row["below_zero"] = bool(row["high"] < 0)       # descriptive: the 95% interval lies wholly below zero
                row["p_tost_holm"], row["also_equivalent"] = None, False
            else:
                row["reading"] = ("B acima" if row["point"] > 0 else "B abaixo") if pa < 0.05 else \
                    "equivalente" if pt < 0.05 else "inconclusiva"
                row["also_equivalent"] = bool(pa < 0.05 and pt < 0.05)
            need = math.ceil(0.8 * len(row["by_corpus"]) - 1e-9)
            if len(row["by_corpus"]) < k_corpora:
                warnings.add(f"{k[0]} {k[2]} {fam} ({k[1]}): the sign is counted over the {len(row['by_corpus'])} of "
                             f"{k_corpora} corpora that have the metric, needing ceil(0.8 k) = {need}")
            if is_ni:
                # Q22 (pre-registration, 2026-11-28): non-inferiority is stable when Holm rejects and the corpus mean of
                # B - C stays above -delta in at least 4 of 5 corpora (3 of 3), the same consistency rule as the sign.
                agree = sum(1 for c in row["by_corpus"] if c["mean"] is not None and c["mean"] > -delta)
            else:
                agree = sum(1 for c in row["by_corpus"] if c["mean"] is not None and _sign(c["mean"]) == _sign(row["point"]) != 0)
            row["sign_agreement"] = {"corpora_agreeing": agree, "corpora": len(row["by_corpus"]), "needed": need}
            row["stable_sign"] = bool(pa < 0.05 and len(row["by_corpus"]) >= 2 and agree >= need)
            row["mde"] = st.minimum_detectable(row["sd"])
            row["mde_holm_worst_case"] = st.minimum_detectable(row["sd"], alpha=0.05 / max(len(fk), 1))
            worst = 0.05 / max(len(fk), 1)
            if is_ni:                                           # equivalence does not apply to these cells
                row["equivalence_margin_needed"] = row["equivalence_margin_needed_holm_worst_case"] = None
                row["no_power_for_equivalence"] = row["no_power_for_equivalence_holm_worst_case"] = False
                row["noninferiority_margin_needed"] = st.noninferiority_margin_needed(row["sd"])
                row["noninferiority_margin_needed_holm_worst_case"] = st.noninferiority_margin_needed(row["sd"], alpha=worst)
                row["no_power_for_noninferiority"] = bool(row["noninferiority_margin_needed"] > delta)
                row["no_power_for_noninferiority_holm_worst_case"] = bool(
                    row["noninferiority_margin_needed_holm_worst_case"] > delta)
            else:
                row["equivalence_margin_needed"] = st.equivalence_margin_needed(row["sd"])
                row["equivalence_margin_needed_holm_worst_case"] = st.equivalence_margin_needed(row["sd"], alpha=worst_tost)
                row["no_power_for_equivalence"] = bool(row["equivalence_margin_needed"] > delta)
                row["no_power_for_equivalence_holm_worst_case"] = bool(
                    row["equivalence_margin_needed_holm_worst_case"] > delta)
            row["two_stage"] = {x: ts.get(x) for x in ("low", "high", "p", "n_boot")}
            has = [c for c in row["by_corpus"] if c["variance"] is not None and c["mean"] is not None]
            re_ = st.random_effects([c["mean"] for c in has], [c["variance"] for c in has])
            row["random_effects"] = re_
            # pre-registration section 7 (Q11): a Holm-significant cell that fails the per-corpus count is catalogue
            # dependent; the random-effects interval is a sensitivity analysis and is flagged apart, without a reading
            row["catalogue_dependent"] = bool(pa < 0.05 and not row["stable_sign"])
            row["meta_analysis_includes_zero"] = bool(re_ is not None and re_["low"] <= 0 <= re_["high"])
        families[fam] = {"cells": len(fk), "family_size": len(fk), "tost_family_size": len(two_sided),
                         "instrument_failures": sum(1 for c in failures if (*c, fam) in data.est)}
    result["families"] = families

    # curves
    series: dict[tuple, dict] = {}              # (segmenter, selector, axis kind) -> {cell id: (x, axis name)}
    for cell, m in data.meta.items():
        if m["block"] != "selector" and m["axis"] in ("r", "threshold") and m["x"] is not None:
            series.setdefault((m["segmenter"], m["selector"], "granularity"), {})[cell] = (m["x"], m["axis"])
        if m["top_k_x"] is not None:             # a selector x top_k cell, or a grid cell that serves as its top_k 5
            series.setdefault((m["segmenter"], m["selector"], "selector"), {})[cell] = (float(m["top_k_x"]), "top_k")
    curves = []
    for (seg, sel, block), cells in sorted(series.items(), key=lambda kv: tuple(map(str, kv[0]))):
        for rule in rules:
            for comp in COMPARISONS:
                for mk in METRICS:
                    ks = [(c, rule, comp, mk) for c in cells if (c, rule, comp, mk) in data.est]
                    if len(ks) < 2:
                        continue
                    ks.sort(key=lambda k: cells[k[0]][0])
                    slot = (mk == CURVE_METRIC and rule == confirmatory_rule and seg in CURVE_SEGMENTERS
                            and sel in CONFIRM_SELECTORS and block == "granularity")
                    failed = slot and any(status[k] == "instrument_failure" for k in ks)
                    qualifies = slot and all(status[k] in ("confirmatory", "curve_point") for k in ks)
                    curves.append({"segmenter": seg, "selector": sel, "block": block, "rule": rule, "comparison": comp,
                                   "metric": mk, "status": "instrument_failure" if failed else "confirmatory" if qualifies else
                                   "descriptive" if rule == "standard" else "ablation" if rule == "fill" else "exploratory",
                                   "axis": cells[ks[0][0]][1], "_keys": ks, "_x": [cells[k[0]][0] for k in ks]})
    for cv in curves:
        ks = cv.pop("_keys")
        n_boot = n_confirm if cv["status"] == "confirmatory" else n_other
        dist = st.boot_distribution(stack(ks, "S"), stack(ks, "N"), data.sizes, n_boot=n_boot, seed=seed)
        xs = cv.pop("_x")
        band = st.curve_band(dist, st.point_estimates(stack(ks, "S"), stack(ks, "N")), xs)
        band["x_scale"] = band.pop("axis")
        for pnt, k in zip(band["band"], ks):
            pnt.update({"cell": k[0], "point": rows[k]["point"]})
        cv.update(band)
    confirm_curves = [c for c in curves if c["status"] == "confirmatory"]
    if confirm_curves:
        if len(confirm_curves) != 8:
            warnings.add(f"{len(confirm_curves)} confirmatory curves, not 8: Holm is over {len(confirm_curves)}")
        for c, pa in zip(confirm_curves, st.holm([c["p"] for c in confirm_curves])):
            c["p_holm"] = pa
            c["crosses_holm"] = bool(pa < 0.05)
    for c in curves:
        if c["status"] != "confirmatory":
            c.pop("p"), c.pop("p_pos"), c.pop("p_neg")
    result["curves"] = curves

    # readings that disagree between fact_rr and contained_rr
    disc = []
    for (cell, rule, comp), rec in sorted(data.discord.items()):
        f, c = rows.get((cell, rule, comp, "fact_rr@factual")), rows.get((cell, rule, comp, "contained_rr@factual"))
        if f is None or c is None:
            continue
        lab = lambda r: "não lida" if r["status"] == "instrument_failure" else r.get("reading") or (  # noqa: E731
            "IC exclui 0, B acima" if r["low"] > 0 else "IC exclui 0, B abaixo" if r["high"] < 0 else "IC inclui 0")
        unread = f["status"] == "instrument_failure" or c["status"] == "instrument_failure"
        # a cell that failed the manipulation check is not read: it never "differs"
        sign_differs = not unread and _sign(f["point"]) != _sign(c["point"])
        # section 2: a non-inferiority reading is not a different verdict from a compatible two-sided one
        reading_differs = not unread and not readings_compatible(lab(f), lab(c))
        disc.append({"cell": cell, "rule": rule, "comparison": comp, "status": f["status"],
                     "fact_rr": f["point"], "contained_rr": c["point"], "fact_rr_reading": lab(f),
                     "contained_rr_reading": lab(c), "sign_differs": sign_differs, "reading_differs": reading_differs,
                     "flagged": bool(sign_differs or reading_differs), "read": not unread,
                     "by_arm": {arm: {"questions": a["questions"], "discordant_questions": a["discordant"],
                                      "cause_a_fact_outside_expected_page": a["a"], "cause_b_page_without_fact": a["b"]}
                                for arm, a in rec.items()}})
    result["discordances"] = disc
    result["rows"] = [rows[k] for k in keys]
    result["underpowered_for_equivalence"] = [
        {"cell": r["cell"], "rule": r["rule"], "comparison": r["comparison"], "metric": r["metric"],
         "margin_needed": r["equivalence_margin_needed"],
         "margin_needed_holm_worst_case": r["equivalence_margin_needed_holm_worst_case"]}
        for r in result["rows"] if r.get("no_power_for_equivalence") or r.get("no_power_for_equivalence_holm_worst_case")]
    result["underpowered_for_noninferiority"] = [
        {"cell": r["cell"], "rule": r["rule"], "comparison": r["comparison"], "metric": r["metric"],
         "margin_needed": r["noninferiority_margin_needed"],
         "margin_needed_holm_worst_case": r["noninferiority_margin_needed_holm_worst_case"]}
        for r in result["rows"] if r.get("no_power_for_noninferiority") or r.get("no_power_for_noninferiority_holm_worst_case")]
    result["warnings"] = sorted(warnings)
    return result


# ------------------------------------------------------------------------------------------------------- output

def _clean(x):
    if isinstance(x, dict):
        return {k: _clean(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [_clean(v) for v in x]
    if isinstance(x, (np.floating, float)):
        return None if (math.isnan(x) or math.isinf(x)) else float(x)
    if isinstance(x, (np.integer,)):
        return int(x)
    if isinstance(x, (np.bool_,)):
        return bool(x)
    return x


def _f(x, d=3, sign=True):
    return "-" if x is None else f"{x:+.{d}f}" if sign else f"{x:.{d}f}"


def _p(x):
    return "-" if x is None else "<0,0001" if x < 1e-4 else f"{x:.4f}".replace(".", ",")


def _end(x: dict, side: str, word: str) -> str:
    return word if x[side + "_open"] else f"{x[side]:.3g}"


def _factor(m: int, z_power: float) -> str:
    z = st.NormalDist().inv_cdf
    return f"{z(1 - 0.05 / max(m, 1)) + z_power:.2f}".replace(".", ",")


def _tost_factors(res: dict) -> str:
    """The Holm worst-case factor of equivalence per family, from the number of cells its TOST Holm ran over."""
    z9 = st.NormalDist().inv_cdf(0.9)
    return "; ".join(f"`{f}` m = {v['tost_family_size']}, {_factor(v['tost_family_size'], z9)}·SE"
                     for f, v in res["families"].items() if v.get("tost_family_size"))


def _ni_factors(res: dict) -> str:
    z8 = st.NormalDist().inv_cdf(0.8)
    return "; ".join(f"`{f}` m = {v['family_size']}, {_factor(v['family_size'], z8)}·SE"
                     for f, v in res["families"].items() if v.get("family_size") and v.get("tost_family_size", 0) < v["family_size"])


def render(res: dict) -> str:
    m = res["meta"]
    out = [f"# Análise confirmatória da fase 2a", "",
           f"Corpora: {', '.join(f'{n} ({d} documentos)' for n, d in m['documents'].items())}. Regra confirmatória: "
           f"`{m['confirmatory_rule']}`. Semente {m['seed']}; {m['n_boot_confirmatory']} reamostras nas células "
           f"confirmatórias, {m['n_boot_other']} no resto. Bootstrap por documento estratificado por corpus. "
           f"δ = {m['delta']}.", ""]
    for w in res["warnings"]:
        out.append(f"- Aviso: {w}")
    if res["warnings"]:
        out.append("")
    rows = res["rows"]
    for fam in FAMILIES:
        fr = [r for r in rows if r["metric"] == fam and r["status"] == "confirmatory"]
        if not fr:
            continue
        out += [f"## Família `{fam}` (Holm sobre {len(fr)} células)", "",
                "| célula | regra | B − | Δ | IC 95% | p | p Holm | IC 90% | p TOST Holm | leitura | sinal estável | meta-análise (HK) | τ | I² | dois estágios |",
                "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
        for r in fr:
            re_ = r["random_effects"]
            ni = r["test"] == "noninferiority"
            out.append(f"| {r['cell']} | {r['rule']} | {r['comparison'][-1]} | {_f(r['point'])} | [{_f(r['low'])}, {_f(r['high'])}] | "
                       f"{_p(r['p_ni'] if ni else r['p'])}{' (unilateral, H0 Δ ≤ −δ)' if ni else ''} | {_p(r['p_holm'])} | "
                       + ("- | - | " if ni else f"[{_f(r['low90'])}, {_f(r['high90'])}] | {_p(r['p_tost_holm'])} | ")
                       + f"{r['reading']}{' (e equivalente)' if r['also_equivalent'] else ''}"
                       f"{' (IC 95% todo abaixo de zero)' if r.get('below_zero') else ''}"
                       f"{' (dependente do catálogo)' if r.get('catalogue_dependent') else ''} | "
                       f"{'sim' if r['stable_sign'] else 'não'} ({r['sign_agreement']['corpora_agreeing']}/{r['sign_agreement']['corpora']}) | "
                       + (f"{_f(re_['mu'])} [{_f(re_['low'])}, {_f(re_['high'])}]{' (inclui zero)' if r['meta_analysis_includes_zero'] else ''}"
                          f" | {re_['tau']:.3f} | {re_['i2']:.2f}" if re_ else "- | - | -")
                       + f" | [{_f(r['two_stage']['low'])}, {_f(r['two_stage']['high'])}] |")
        out.append("")
    if res["underpowered_for_equivalence"]:
        out += ["## Células sem poder para equivalência (margem que o TOST pediria acima de δ)", "",
                "Margem com 80% de poder sob diferença nula: 2,93·SE sem ajuste; entre colchetes, (z₁₋₀,₀₅/m + z₀,₉)·SE no pior "
                "caso do Holm de TOST, com m as células bilaterais da família: " + _tost_factors(res) + ".", ""]
        out += [f"- {u['metric']} {u['cell']} {u['comparison']} ({u['rule']}): {u['margin_needed']:.3f} "
                f"[{u['margin_needed_holm_worst_case']:.3f}]" for u in res["underpowered_for_equivalence"]]
        out.append("")
    if res["underpowered_for_noninferiority"]:
        out += ["## Células sem poder para não inferioridade (margem que o teste pediria acima de δ)", "",
                "Margem com 80% de poder sob diferença nula: 2,49·SE sem ajuste ((z₀,₉₅ + z₀,₈)·SE); entre colchetes, no pior caso de Holm "
                "((z₁₋₀,₀₅/ₘ + z₀,₈)·SE, m as células da família: " + _ni_factors(res) + ").", ""]
        out += [f"- {u['metric']} {u['cell']} {u['comparison']} ({u['rule']}): {u['margin_needed']:.3f} "
                f"[{u['margin_needed_holm_worst_case']:.3f}]" for u in res["underpowered_for_noninferiority"]]
        out.append("")
    if res.get("instrument_failures"):
        out += [f"## Falhas de instrumento (seção 4; fora das famílias, sem leitura): {len(res['instrument_failures'])}", "",
                "| célula | regra | B − | corpus | tokens / B | perguntas acima de B | motivos |", "|---|---|---|---|---|---|---|"]
        out += [f"| {x['cell']} | {x['rule']} | {x['comparison'][-1]} | {c['corpus']} | "
                f"{'-' if c['ratio'] is None else format(c['ratio'], '.2%')} | "
                f"{'-' if c['questions_above_b'] is None else c['questions_above_b']} | {'; '.join(c['reasons'])} |"
                for x in res["instrument_failures"] for c in x["by_corpus"]]
        out.append("")
    flagged = [d for d in res["discordances"] if d["flagged"]]
    out += [f"## Discordâncias entre `fact_rr` e `contained_rr` ({len(flagged)} de {len(res['discordances'])} células com sinal ou leitura diferentes)", "",
            "Por braço, perguntas factuais em que as duas métricas creditam posições diferentes: (a) `fact_rr` > `contained_rr`, fato "
            "achado fora da página esperada; (b) `contained_rr` > `fact_rr`, página esperada sem a frase.", ""]
    shown = [d for d in res["discordances"] if d["status"] in ("confirmatory", "instrument_failure")]
    if shown:
        out += ["| célula | regra | B − | fact_rr | contained_rr | leitura fact_rr | leitura contained_rr | difere | braço | discordantes | (a) | (b) |",
                "|---|---|---|---|---|---|---|---|---|---|---|---|"]
        out += [f"| {d['cell']} | {d['rule']} | {d['comparison'][-1]} | {_f(d['fact_rr'])} | {_f(d['contained_rr'])} | "
                f"{d['fact_rr_reading']} | {d['contained_rr_reading']} | {'não lida' if not d['read'] else 'sim' if d['flagged'] else 'não'} | {arm} | "
                f"{a['discordant_questions']}/{a['questions']} | {a['cause_a_fact_outside_expected_page']} | "
                f"{a['cause_b_page_without_fact']} |"
                for d in shown for arm, a in d["by_arm"].items()]
    out.append("")
    cc = [c for c in res["curves"] if c["status"] == "confirmatory"]
    out += [f"## Curvas confirmatórias ({len(cc)}; Holm sobre elas)", ""]
    if cc:
        out += ["| segmentador | seletor | B − | p da curva | p Holm | banda cruza 0 | cruzamento (posição, IC 95%) | sem cruzamento |", "|---|---|---|---|---|---|---|---|"]
        for c in cc:
            cr = "; ".join(f"{x['position']:.3g} [{_end(x, 'low', 'abaixo da grade')}, "
                           f"{_end(x, 'high', 'acima da grade')}] ({x['direction']})"
                           for x in c["crossings"]) or "nenhum"
            out.append(f"| {c['segmenter']} | {c['selector']} | {c['comparison'][-1]} | {_p(c['p'])} | {_p(c['p_holm'])} | "
                       f"{'sim' if c['crosses'] else 'não'} | {cr} | {c['share_without_crossing']:.1%} |")
    out.append("")
    rest = [r for r in rows if r["status"] != "confirmatory" and r["metric"] in FAMILIES[:1] + FAMILIES[2:]]
    out += [f"## Descritivas, ablação e exploratórias (intervalo, sem teste; `fact_rr` factuais e `fact_set_rr`; {len(rest)} de {len(rows)} linhas)", "",
            "| célula | regra | B − | métrica | estatuto | Δ | IC 95% | perguntas |", "|---|---|---|---|---|---|---|---|"]
    out += [f"| {r['cell']} | {r['rule']} | {r['comparison'][-1]} | {r['metric']} | {r['status']} | {_f(r['point'])} | "
            f"[{_f(r['low'])}, {_f(r['high'])}] | {r['questions']} |" for r in rest]
    return "\n".join(out) + "\n"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("inputs", nargs="+", help="one per corpus: [NAME=]grid.json, its directory, or a pilot results directory")
    ap.add_argument("--out-dir", type=Path, default=Path("confirm_2a_out"))
    ap.add_argument("--confirmatory-rule", choices=tuple(RULES), default=None)
    ap.add_argument("--n-boot-confirmatory", type=int, default=st.N_CONFIRMATORY)
    ap.add_argument("--n-boot-other", type=int, default=st.N_OTHER)
    ap.add_argument("--seed", type=int, default=st.SEED)
    ap.add_argument("--delta", type=float, default=st.DELTA)
    ap.add_argument("--allow-missing", action="store_true", help="drop a cell whose reports are not all there")
    a = ap.parse_args(argv)
    inputs = [c for spec in a.inputs for c in load_input(spec)]
    rule = a.confirmatory_rule or ("standard" if all(g.get("pilot") for _, g, _ in inputs) else "truncate")
    # the 200-document catalogue is an ablation of its own: analysed apart, never pooled with the 40-document ones
    groups = {"": [i for i in inputs if i[1].get("catalogue", 40) != 200], "_catalogue200": [i for i in inputs if i[1].get("catalogue", 40) == 200]}
    a.out_dir.mkdir(parents=True, exist_ok=True)
    for suffix, group in groups.items():
        if not group:
            continue
        res = _clean(analyse(group, confirmatory_rule=rule, n_confirm=a.n_boot_confirmatory, n_other=a.n_boot_other,
                             seed=a.seed, delta=a.delta, allow_missing=a.allow_missing))
        (a.out_dir / f"confirm_2a{suffix}.json").write_text(json.dumps(res, indent=1) + "\n", encoding="utf-8")
        (a.out_dir / f"confirm_2a{suffix}.md").write_text(render(res), encoding="utf-8")
        print(f"{len(res['rows'])} estimands, {len(res['curves'])} curves -> {a.out_dir / ('confirm_2a' + suffix)}.json")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
