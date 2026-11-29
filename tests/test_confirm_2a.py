"""The confirmatory analysis of phase 2a on small synthetic data: stratified bootstrap, p, Holm, readings, the
disagreement table, meta-analysis, curves and the schema-2 grid."""

import importlib.util
import json
from pathlib import Path

import pytest

np = pytest.importorskip("numpy")

from ai_librarian.analysis import stats2a as st  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
_SPEC = importlib.util.spec_from_file_location("confirm_2a", ROOT / "scripts" / "confirm_2a.py")
cf = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(cf)

SEED = 7


def _panel(rng, n_docs, qs, mean):
    S = np.array([rng.normal(mean, 0.3, qs).sum() for _ in range(n_docs)])[:, None]
    return S, np.full((n_docs, 1), float(qs))


def test_the_stratified_bootstrap_keeps_corpus_sizes_and_the_first_resamples_of_a_longer_run():
    rng = np.random.default_rng(1)
    S, N = _panel(rng, 20, 3, 0.0)
    a = st.boot_distribution(S, N, [10, 10], n_boot=5000, seed=SEED)
    b = st.boot_distribution(S, N, [10, 10], n_boot=10000, seed=SEED)
    assert np.array_equal(a, b[:5000]) and a.shape == (5000, 1)
    # one corpus with a big effect and one with none: stratifying keeps both in every resample
    S2 = np.concatenate([np.full(5, 10.0), np.zeros(5)])[:, None]
    N2 = np.full((10, 1), 1.0)
    d = st.boot_distribution(S2, N2, [5, 5], n_boot=2000, seed=SEED)
    assert d.min() > 0 and d.max() < 10          # never all-hot nor all-cold, as a plain resample of 10 sometimes is
    t = st.boot_distribution(S2, N2, [5, 5], n_boot=2000, seed=SEED, scheme="two_stage")
    assert t.min() == 0.0 or t.max() == 10.0     # two-stage can draw one corpus twice


def test_null_effect_gives_roughly_uniform_p_and_a_big_effect_is_far_above():
    rng = np.random.default_rng(2)
    ps = []
    for _ in range(300):
        S, N = _panel(rng, 60, 3, 0.0)
        ps.append(st.summarise(st.boot_distribution(S, N, [30, 30], n_boot=400, seed=SEED)[:, 0],
                               float(S.sum() / N.sum()))["p"])
    ps = np.array(ps)
    assert 0.4 < ps.mean() < 0.6 and (ps < 0.05).mean() < 0.1 and (ps < 0.5).mean() == pytest.approx(0.5, abs=0.1)
    S, N = _panel(rng, 60, 3, 0.5)
    big = st.summarise(st.boot_distribution(S, N, [30, 30], n_boot=2000, seed=SEED)[:, 0], float(S.sum() / N.sum()))
    assert big["p"] == pytest.approx(1 / 2000) and big["low"] > 0.3          # floor 1/n_boot


def test_holm_t_quantiles_and_random_effects_against_known_values():
    assert st.holm([0.01, 0.04, 0.03]) == pytest.approx([0.03, 0.06, 0.06])
    assert st.t_ppf(0.975, 4) == pytest.approx(2.7764, abs=1e-3) and st.t_ppf(0.975, 1) == pytest.approx(12.706, abs=1e-2)
    same = st.random_effects([0.1, 0.1, 0.1, 0.1, 0.1], [0.001] * 5)
    assert same["tau"] == 0 and same["i2"] == 0 and same["mu"] == pytest.approx(0.1)
    het = st.random_effects([-0.2, 0.0, 0.2], [0.0001] * 3)
    assert het["tau"] > 0.1 and het["i2"] > 0.9 and het["low"] < 0 < het["high"] and het["df"] == 2


def test_the_curve_crossing_band_and_the_curve_that_never_crosses():
    rng = np.random.default_rng(3)
    xs, D = [0.25, 1.0, 4.0], 40
    S = np.stack([rng.normal(m, 0.2, D) for m in (0.4, 0.0, -0.4)], axis=1)
    N = np.ones((D, 3))
    dist = st.boot_distribution(S, N, [D], n_boot=3000, seed=SEED)
    band = st.curve_band(dist, st.point_estimates(S, N), xs)
    assert band["crosses"] and band["p"] < 0.01 and band["axis"] == "log2"
    c = band["crossings"][0]
    assert c["direction"] == "positive_to_negative" and 0.25 < c["position"] < 4 and 0.25 <= c["low"] <= c["high"] <= 4
    flat = np.stack([rng.normal(0.3, 0.2, D) for _ in range(3)], axis=1)
    b2 = st.curve_band(st.boot_distribution(flat, N, [D], n_boot=2000, seed=SEED), st.point_estimates(flat, N), xs)
    assert not b2["crosses"] and b2["crossings"] == [] and b2["p_neg"] == 1.0


# ---------------------------------------------------------------------------------------- the script on reports

def _report(path: Path, rows: list[dict], commit: str = "0123abc"):
    path.parent.mkdir(parents=True, exist_ok=True)
    rows = [{"sent_tokens": 100, **r} for r in rows]       # B, C and F at the same budget unless a test says otherwise
    path.write_text(json.dumps({"code_commit": commit, "rows": rows}), encoding="utf-8")


def _rows(corpus, n_docs, delta_fact, delta_cont, rng):
    """B and its control: per document 4 factual questions and one multi-hop."""
    b, o = [], []
    for d in range(n_docs):
        doc = f"{corpus}_{d:03d}"
        for q in range(4):
            ident = f"{doc}:s0{q}:f0:q"
            b.append({"item_id": ident, "kind": "factual", "fact_rr": 0.4 + delta_fact + float(rng.normal(0, 0.1)),
                      "contained_rr": 0.4 + delta_cont})
            o.append({"item_id": ident, "kind": "factual", "fact_rr": 0.4, "contained_rr": 0.4})
        ident = f"{doc}:s00+{doc}:s01:q"
        b.append({"item_id": ident, "kind": "multi_hop", "fact_rr": 0.5, "contained_rr": 0.0, "fact_set_rr": 0.3 + delta_fact})
        o.append({"item_id": ident, "kind": "multi_hop", "fact_rr": 0.5, "contained_rr": 0.0, "fact_set_rr": 0.3})
    return b, o


def _grid(tmp_path, corpus, deltas, schema2=True, rng=None, n_docs=12):
    """Cells {(segmenter, selector, point, r): (fact_rr difference, contained_rr difference)} of one corpus."""
    cells = []
    for (seg, sel, point, r), (df, dc) in deltas.items():
        base = tmp_path / corpus / f"{seg}-{sel}-{point}"
        b, c = _rows(corpus, n_docs, df, dc, rng)
        runs = []
        for name, rows, status in (("B", b, "confirmatory"), ("C_truncate", c, "confirmatory"),
                                   ("F_truncate", c, "confirmatory"), ("C", c, "ablation"), ("F", c, "ablation")):
            if name != "B":
                rows = _rows(corpus, n_docs, 0, 0, np.random.default_rng(0))[1]
            _report(base / f"{name}.json", rows)
            runs.append({"name": name, "report": str(base / f"{name}.json"), **({"status": status} if schema2 else {})})
        cell = {"id": f"{corpus}__g-{seg}-{point or ''}-{sel}".replace("--", "-") if schema2 else f"g-{seg}-{point or ''}-{sel}".replace("--", "-"), "block": "granularity",
                "segmenter": seg, "selector": sel, "threshold": None if seg == "oracle" else 0.5,
                "point": None if seg == "oracle" else point, "r": r, "top_k": None, "runs": runs, "status": "confirmatory"}
        if schema2:
            cell.update({"corpus_name": corpus, "also": [], "catalogue": 40})
        cells.append(cell)
    return {"schema": 2, "cells": cells}


def test_schema_2_grid_cells_get_readings_stability_and_the_disagreement_table(tmp_path):
    rng = np.random.default_rng(5)
    deltas = {("oracle", "lexical", None, None): (0.3, 0.3),      # B above in both metrics
              ("s0", "lexical", "own", 1.0): (-0.3, 0.3),          # fact_rr below, contained_rr above: discordant
              ("s2", "lexical", "own", 1.0): (0.0, 0.0)}           # nothing
    cells = sum((_grid(tmp_path, c, deltas, rng=rng)["cells"] for c in ("c1", "c2", "c3")), [])
    (tmp_path / "grid.json").write_text(json.dumps({"schema": 2, "corpora": ["c1", "c2", "c3"], "cells": cells}),
                                        encoding="utf-8")
    inputs = cf.load_input(str(tmp_path / "grid.json"))
    assert [n for n, _, _ in inputs] == ["c1", "c2", "c3"] and inputs[0][1]["cells"][0]["id"] == "g-oracle-lexical"
    res = cf.analyse(inputs, n_confirm=2000, n_other=500)
    rows = {(r["cell"], r["comparison"], r["metric"], r["rule"]): r for r in res["rows"]}
    top = rows[("g-oracle-lexical", "B-C", "fact_rr@factual", "truncate")]
    # B - C on fact_rr@factual is tested for non-inferiority; B - F keeps the two-sided reading
    assert top["status"] == "confirmatory" and top["reading"] == "B não inferior" and top["test"] == "noninferiority"
    assert top["questions"] == 3 * 12 * 4 and top["point"] == pytest.approx(0.3, abs=0.05) and top["p_holm"] < 0.05
    # Q22: with several corpora, non-inferiority is stable when Holm rejects and every corpus mean is above -delta
    assert top["stable_sign"] and top["sign_agreement"]["corpora_agreeing"] >= top["sign_agreement"]["needed"]
    topf = rows[("g-oracle-lexical", "B-F", "fact_rr@factual", "truncate")]
    assert topf["reading"] == "B acima" and topf["stable_sign"] and topf["test"] == "two_sided"
    assert rows[("g-s2-own-lexical", "B-F", "fact_rr@factual", "truncate")]["reading"] in ("equivalente", "inconclusiva")
    down = rows[("g-s0-own-lexical", "B-C", "fact_rr@factual", "truncate")]
    assert down["reading"] == "inferioridade não descartada" and down["below_zero"]
    assert rows[("g-s0-own-lexical", "B-F", "fact_rr@factual", "truncate")]["reading"] == "B abaixo"
    assert rows[("g-s0-own-lexical", "B-C", "contained_rr@factual", "truncate")]["reading"] == "B acima"
    standard = rows[("g-s0-own-lexical", "B-C", "fact_rr@factual", "standard")]
    assert standard["status"] == "ablation" and "p" not in standard            # another rule: an interval, no test
    assert top["random_effects"]["k"] == 3 and top["two_stage"]["low"] is not None
    flagged = [d for d in res["discordances"] if d["flagged"] and d["rule"] == "truncate"]
    assert "g-s0-own-lexical" in {d["cell"] for d in flagged} and "g-oracle-lexical" not in {d["cell"] for d in flagged}
    # section 2, per arm: in B contained_rr (0.7) is above fact_rr (about 0.1) on every factual question, cause (b); in
    # C the two metrics credit the same position
    s0 = [d for d in flagged if d["cell"] == "g-s0-own-lexical"][0]
    assert s0["by_arm"]["B"] == {"questions": 3 * 12 * 4, "discordant_questions": 3 * 12 * 4,
                                 "cause_a_fact_outside_expected_page": 0, "cause_b_page_without_fact": 3 * 12 * 4}
    assert s0["by_arm"]["C"]["discordant_questions"] == 0 and s0["by_arm"]["C"]["questions"] == 3 * 12 * 4
    assert res["instrument_failures"] == []
    assert res["families"]["fact_rr@factual"]["family_size"] == 6                 # 3 cells x 2 comparisons
    assert any("not 12" in w for w in res["warnings"])
    assert all(u["margin_needed_holm_worst_case"] > 0.05 for u in res["underpowered_for_equivalence"])


def test_causes_a_and_b_are_counted_from_the_two_metrics(tmp_path):
    rows_b = [{"item_id": f"d{i}:s0:f0:q", "kind": "factual", "fact_rr": f, "contained_rr": c}
              for i, (f, c) in enumerate([(1.0, 0.0), (0.0, 1.0), (0.5, 0.5), (0.0, 0.0)])]
    rows_o = [{"item_id": r["item_id"], "kind": "factual", "fact_rr": 0.5 if i == 3 else 0.0, "contained_rr": 0.0}
              for i, r in enumerate(rows_b)]
    for name, rows in (("B", rows_b), ("C", rows_o), ("F", rows_o)):
        _report(tmp_path / f"{name}.json", rows)
    grid = {"cells": [{"id": "x", "segmenter": "s0", "selector": "lexical", "block": "pilot",
                       "runs": [{"name": n, "report": str(tmp_path / f"{n}.json")} for n in ("B", "C", "F")]}]}
    res = cf.analyse([("one", grid, tmp_path)], confirmatory_rule="standard", n_confirm=200, n_other=200)
    d = [x for x in res["discordances"] if x["comparison"] == "B-C"][0]
    # per arm and question (section 2): (a) fact_rr above contained_rr, (b) contained_rr above fact_rr
    # B: item 0 (1, 0) is (a), item 1 (0, 1) is (b), items 2 (0.5, 0.5) and 3 (0, 0) agree
    # C: item 3 (0.5, 0) is (a), the others (0, 0) agree
    b, c = d["by_arm"]["B"], d["by_arm"]["C"]
    assert (b["discordant_questions"], b["cause_a_fact_outside_expected_page"], b["cause_b_page_without_fact"]) == (2, 1, 1)
    assert (c["discordant_questions"], c["cause_a_fact_outside_expected_page"], c["cause_b_page_without_fact"]) == (1, 1, 0)
    assert b["questions"] == c["questions"] == 4


def test_the_old_schema_and_a_grid_without_status_are_tolerated(tmp_path):
    rng = np.random.default_rng(6)
    g = _grid(tmp_path, "c1", {("s0", "lexical", "own", 1.0): (0.2, 0.2)}, schema2=False, rng=rng)
    res = cf.analyse([("c1", g, tmp_path)], n_confirm=300, n_other=300)       # old schema: the cell's label, rule truncate
    r = [x for x in res["rows"] if x["metric"] == "fact_rr@factual" and x["rule"] == "truncate" and x["comparison"] == "B-C"][0]
    assert r["status"] == "confirmatory"
    for c in g["cells"]:
        c.pop("status")
    res = cf.analyse([("c1", g, tmp_path)], n_confirm=300, n_other=300)
    assert all(x["status"] != "confirmatory" for x in res["rows"]) and any("no cell carries a status" in w for w in res["warnings"])


def test_confirmatory_curves_use_r_and_get_holm_and_the_200_catalogue_stays_apart(tmp_path):
    rng = np.random.default_rng(8)
    pts = [("s0", "lexical", "own" if r == 1.0 else f"r{r}", r) for r in (0.25, 1.0, 4.0)]
    deltas = {p: (d, d) for p, d in zip(pts, (0.3, 0.0, -0.3))}
    cells = []
    for corpus in ("c1", "c2"):
        cells += _grid(tmp_path, corpus, deltas, rng=rng)["cells"]
    big = _grid(tmp_path, "c200", deltas, rng=rng)["cells"]
    for c in big:
        c["catalogue"], c["status"] = 200, "ablation"
        for r in c["runs"]:
            r["status"] = "ablation"
    (tmp_path / "grid.json").write_text(json.dumps({"schema": 2, "cells": cells + big}), encoding="utf-8")
    inputs = cf.load_input(str(tmp_path / "grid.json"))
    main = [i for i in inputs if i[1]["catalogue"] != 200]
    assert [n for n, _, _ in main] == ["c1", "c2"]
    res = cf.analyse(main, n_confirm=1500, n_other=500)
    cur = [c for c in res["curves"] if c["status"] == "confirmatory"]
    assert len(cur) == 2 and {c["comparison"] for c in cur} == {"B-C", "B-F"} and cur[0]["axis"] == "r"
    assert cur[0]["crosses"] and cur[0]["crosses_holm"] and cur[0]["crossings"][0]["direction"] == "positive_to_negative"
    assert cur[0]["crossings"][0]["position"] == pytest.approx(1.0, rel=0.3)
    assert any("not 8" in w for w in res["warnings"])
    # the points that are not the checkpoint's own are curve points, not cells of the family
    assert {r["status"] for r in res["rows"] if r["cell"].endswith("r0.25-lexical")} == {"curve_point", "ablation"}
    assert cf.main([str(tmp_path / "grid.json"), "--out-dir", str(tmp_path / "out"), "--n-boot-confirmatory", "300",
                    "--n-boot-other", "200"]) == 0
    assert (tmp_path / "out" / "confirm_2a.json").is_file() and (tmp_path / "out" / "confirm_2a_catalogue200.md").is_file()
    done = json.loads((tmp_path / "out" / "confirm_2a_catalogue200.json").read_text(encoding="utf-8"))
    assert done["meta"]["corpora"] == ["c200"] and not any(r["status"] == "confirmatory" for r in done["rows"])


def test_misaligned_reports_and_missing_reports_are_refused(tmp_path):
    rng = np.random.default_rng(9)
    g = _grid(tmp_path, "c1", {("s0", "lexical", "own", 1.0): (0.2, 0.2)}, rng=rng)
    p = Path(g["cells"][0]["runs"][1]["report"])
    rep = json.loads(p.read_text())
    rep["rows"].reverse()
    p.write_text(json.dumps(rep))
    with pytest.raises(ValueError, match="same items in the same order"):
        cf.analyse([("c1", {"cells": g["cells"]}, tmp_path)], n_confirm=100, n_other=100)
    Path(g["cells"][0]["runs"][2]["report"]).unlink()
    with pytest.raises(FileNotFoundError):
        cf.analyse([("c1", {"cells": g["cells"]}, tmp_path)], n_confirm=100, n_other=100)


# ----------------------------------------------------------------------------------- non-inferiority of B - C

def _ni_rows(tmp_path, deltas, seed=11):
    rng = np.random.default_rng(seed)
    g = _grid(tmp_path, "c1", deltas, schema2=False, rng=rng, n_docs=30)
    res = cf.analyse([("c1", {"cells": g["cells"]}, tmp_path)], n_confirm=3000, n_other=500)
    return res, {(r["cell"], r["comparison"], r["metric"], r["rule"]): r for r in res["rows"]}


def test_noninferiority_reads_a_zero_difference_as_not_inferior_and_a_minus_point_one_as_not_excluded(tmp_path):
    res, rows = _ni_rows(tmp_path, {("oracle", "lexical", None, None): (0.0, 0.0), ("s0", "lexical", "own", 1.0): (-0.1, 0.0)})
    zero = rows[("g-oracle-lexical", "B-C", "fact_rr@factual", "truncate")]
    assert zero["test"] == "noninferiority" and zero["reading"] == "B não inferior" and not zero["below_zero"]
    assert zero["p_ni"] < 0.01 and zero["equivalence_margin_needed"] is None and not zero["no_power_for_equivalence"]
    assert zero["noninferiority_margin_needed"] == pytest.approx(
        (st.NormalDist().inv_cdf(0.95) + st.NormalDist().inv_cdf(0.8)) * zero["sd"])
    # Q22: the consistency count for non-inferiority is "corpus mean above -delta"; stability also needs two or more
    # corpora, and this fixture has one, so it counts the agreement but does not call the cell stable
    agreement = zero["sign_agreement"]
    assert agreement["corpora_agreeing"] == agreement["corpora"] == 1 and not zero["stable_sign"]
    worse = rows[("g-s0-own-lexical", "B-C", "fact_rr@factual", "truncate")]
    assert worse["reading"] == "inferioridade não descartada" and worse["below_zero"] and worse["p_ni"] > 0.5
    assert not worse["stable_sign"] and worse["sign_agreement"]["corpora_agreeing"] == 0
    # the other families do not change: contained_rr keeps the two-sided reading and equivalence
    cont = rows[("g-oracle-lexical", "B-C", "contained_rr@factual", "truncate")]
    assert cont["test"] == "two_sided" and cont["equivalence_margin_needed"] is not None and "noninferiority_margin_needed" not in cont


def test_a_family_mixes_one_sided_and_two_sided_p_in_one_holm_and_the_mapping_is_configurable(tmp_path, monkeypatch):
    deltas = {("oracle", "lexical", None, None): (0.0, 0.0), ("s0", "lexical", "own", 1.0): (-0.1, 0.0),
              ("s2", "lexical", "own", 1.0): (0.0, 0.0)}
    res, rows = _ni_rows(tmp_path, deltas)
    fam = [r for r in res["rows"] if r["metric"] == "fact_rr@factual" and r["status"] == "confirmatory" and r["rule"] == "truncate"]
    assert len(fam) == 6 and sorted(r["test"] for r in fam) == ["noninferiority"] * 3 + ["two_sided"] * 3
    raw = [r["p_ni"] if r["test"] == "noninferiority" else r["p"] for r in fam]
    assert [r["p_holm"] for r in fam] == pytest.approx(st.holm(raw))
    assert all(r["comparison"] == "B-C" for r in fam if r["test"] == "noninferiority")
    assert all("below_zero" not in r for r in fam if r["test"] == "two_sided")
    md = cf.render(res)
    assert "não inferior" in md and "(unilateral" in md
    # off by mapping: everything is two-sided and equivalence applies again
    monkeypatch.setattr(cf, "NONINFERIORITY", {})
    _, rows2 = _ni_rows(tmp_path, deltas)
    r = rows2[("g-s0-own-lexical", "B-C", "fact_rr@factual", "truncate")]
    assert r["test"] == "two_sided" and r["reading"] == "B abaixo" and r["equivalence_margin_needed"] is not None


def test_tost_holm_runs_over_the_two_sided_cells_only_and_its_worst_case_uses_their_number(tmp_path):
    deltas = {("oracle", "lexical", None, None): (0.0, 0.0), ("s0", "lexical", "own", 1.0): (-0.1, 0.0),
              ("s2", "lexical", "own", 1.0): (0.0, 0.0)}
    res, rows = _ni_rows(tmp_path, deltas)
    fam = [r for r in res["rows"] if r["metric"] == "fact_rr@factual" and r["status"] == "confirmatory" and r["rule"] == "truncate"]
    two = [r for r in fam if r["test"] == "two_sided"]
    assert len(two) == 3 and res["families"]["fact_rr@factual"]["tost_family_size"] == 3
    assert [r["p_tost_holm"] for r in two] == pytest.approx(st.holm([r["p_tost"] for r in two]))
    assert all(r["p_tost_holm"] is None for r in fam if r["test"] == "noninferiority")
    z = st.NormalDist().inv_cdf
    for r in two:
        assert r["equivalence_margin_needed_holm_worst_case"] == pytest.approx((z(1 - 0.05 / 3) + z(0.9)) * r["sd"])
    # contained_rr has no non-inferiority cell: TOST's Holm is over the whole family
    assert res["families"]["contained_rr@factual"]["tost_family_size"] == 6


def test_compatible_readings_of_the_disagreement_table():
    ok = cf.readings_compatible
    assert ok("B não inferior", "B acima") and ok("B não inferior", "equivalente") and ok("B acima", "B não inferior")
    assert ok("inferioridade não descartada", "B abaixo") and ok("inferioridade não descartada", "inconclusiva")
    assert not ok("B não inferior", "B abaixo") and not ok("B não inferior", "inconclusiva")
    assert not ok("inferioridade não descartada", "B acima") and not ok("B acima", "B abaixo")


# ------------------------------------------------------------------------- manipulation check (section 4)

def _rewrite(path: Path, fn=None, commit=None):
    rep = json.loads(path.read_text(encoding="utf-8"))
    if fn is not None:
        rep["rows"] = [fn(i, r) for i, r in enumerate(rep["rows"])]
    if commit is not None:
        rep["code_commit"] = commit
    path.write_text(json.dumps(rep), encoding="utf-8")


def test_a_cell_that_fails_the_manipulation_check_leaves_the_family_and_is_listed(tmp_path):
    rng = np.random.default_rng(12)
    deltas = {("oracle", "lexical", None, None): (0.0, 0.0), ("s0", "lexical", "own", 1.0): (0.0, 0.0),
              ("s2", "lexical", "own", 1.0): (0.0, 0.0)}
    g = _grid(tmp_path, "c1", deltas, schema2=False, rng=rng, n_docs=20)
    runs = {c["id"]: {r["name"]: Path(r["report"]) for r in c["runs"]} for c in g["cells"]}
    # oracle: C truncate sends 95% of B's tokens (below 98%); s0: F truncate sends one question above B;
    # s2: the F report is +dirty
    _rewrite(runs["g-oracle-lexical"]["C_truncate"], lambda i, r: {**r, "sent_tokens": 95})
    _rewrite(runs["g-s0-own-lexical"]["F_truncate"], lambda i, r: {**r, "sent_tokens": 101 if i == 0 else 99})
    _rewrite(runs["g-s2-own-lexical"]["F_truncate"], commit="0123abc+dirty")
    res = cf.analyse([("c1", {"cells": g["cells"]}, tmp_path)], n_confirm=500, n_other=300)
    failed = {(x["cell"], x["comparison"]) for x in res["instrument_failures"]}
    assert failed == {("g-oracle-lexical", "B-C"), ("g-s0-own-lexical", "B-F"), ("g-s2-own-lexical", "B-F")}
    reasons = {(x["cell"], x["comparison"]): x["by_corpus"][0]["reasons"] for x in res["instrument_failures"]}
    assert "fora de [98%, 100%]" in reasons[("g-oracle-lexical", "B-C")][0]
    assert reasons[("g-s0-own-lexical", "B-F")] == ["1 pergunta(s) acima de B"]
    assert reasons[("g-s2-own-lexical", "B-F")] == ["code_commit +dirty em F"]
    rows = [r for r in res["rows"] if r["rule"] == "truncate" and r["metric"] == "fact_rr@factual"]
    gone = [r for r in rows if (r["cell"], r["comparison"]) in failed]
    assert len(gone) == 3 and all(r["status"] == "instrument_failure" and "reading" not in r and "p" not in r for r in gone)
    kept = [r for r in rows if r["status"] == "confirmatory"]
    assert len(kept) == 3 and res["families"]["fact_rr@factual"]["family_size"] == 3
    raw = [r["p_ni"] if r["test"] == "noninferiority" else r["p"] for r in kept]
    assert [r["p_holm"] for r in kept] == pytest.approx(st.holm(raw))          # Holm over the cells that remain
    assert any("manipulation check" in w for w in res["warnings"])
    assert "Falhas de instrumento" in cf.render(res)
    # the standard rule (an ablation) is not held to the 98% bound
    assert all(x["rule"] == "truncate" for x in res["instrument_failures"])


def test_the_sign_count_warns_when_a_corpus_has_no_question_for_the_metric(tmp_path):
    rng = np.random.default_rng(13)
    deltas = {("s0", "lexical", "own", 1.0): (0.2, 0.2)}
    cells = []
    for corpus in ("c1", "c2"):
        cells += _grid(tmp_path, corpus, deltas, rng=rng)["cells"]
    for c in cells:
        if c["corpus_name"] == "c2":
            for r in c["runs"]:
                _rewrite(Path(r["report"]), lambda i, row: {**row, "fact_set_rr": None})
    (tmp_path / "grid.json").write_text(json.dumps({"schema": 2, "cells": cells}), encoding="utf-8")
    res = cf.analyse(cf.load_input(str(tmp_path / "grid.json")), n_confirm=300, n_other=200)
    r = [x for x in res["rows"] if x["metric"] == "fact_set_rr@multi_hop" and x["rule"] == "truncate" and x["comparison"] == "B-C"][0]
    assert r["sign_agreement"] == {"corpora_agreeing": 1, "corpora": 1, "needed": 1}
    assert any("1 of 2 corpora that have the metric" in w for w in res["warnings"])
    f = [x for x in res["rows"] if x["metric"] == "fact_rr@factual" and x["rule"] == "truncate" and x["comparison"] == "B-F"][0]
    assert f["sign_agreement"]["needed"] == 2                      # ceil(0.8 * 2)


# --------------------------------------------------------------------- deterministic checks of stats2a

def test_the_band_constant_is_the_95_percent_quantile_of_m_and_crosses_agrees_with_the_p():
    rng = np.random.default_rng(14)
    xs, D, n = [0.25, 0.5, 1.0, 2.0], 30, 2001                    # 0.95 * (n - 1) = 1900, an exact index
    seen = set()
    for scale in (0.0, 0.05, 0.1, 0.15, 0.2, 0.3, 0.5):
        S = np.stack([rng.normal(m * scale, 0.5, D) for m in (1, 0.3, -0.3, -1)], axis=1)
        N = np.ones((D, 4))
        dist = st.boot_distribution(S, N, [D], n_boot=n, seed=SEED)
        point = st.point_estimates(S, N)
        band = st.curve_band(dist, point, xs)
        sd = dist.std(axis=0, ddof=1)
        M = (np.abs(dist - point) / sd).max(axis=1)
        assert band["c"] == pytest.approx(float(np.quantile(M, 0.95)), rel=1e-12)
        assert band["c"] < float(np.quantile(M, 0.975))
        assert band["crosses"] == (band["p"] < 0.05)                # intersection-union p and the band agree
        seen.add(band["crosses"])
    assert seen == {True, False}


def test_two_crossings_of_opposite_directions_are_paired_by_direction_not_by_proximity():
    xs = [1.0, 2.0, 4.0, 8.0]                                      # log2: 0, 1, 2, 3
    point = np.array([1.0, -1.0, 1.0, 1.0])                        # + to - at 0.5, - to + at 1.5
    dist = np.tile([-1.0, 1.0, -1.0, 1.0], (200, 1))               # - to + at 0.5 and 2.5, + to - at 1.5
    band = st.curve_band(dist, point, xs)
    by = {c["direction"]: c for c in band["crossings"]}
    assert by["positive_to_negative"]["position"] == pytest.approx(2 ** 0.5)
    assert by["negative_to_positive"]["position"] == pytest.approx(2 ** 1.5)
    # each takes the resample's crossing of its own direction, though the other one sits exactly where it is
    assert by["positive_to_negative"]["low"] == pytest.approx(2 ** 1.5) == by["positive_to_negative"]["high"]
    assert by["negative_to_positive"]["low"] == pytest.approx(2 ** 0.5) == by["negative_to_positive"]["high"]
    assert by["positive_to_negative"]["share_found"] == by["negative_to_positive"]["share_found"] == 1.0


def test_a_resample_without_the_pair_goes_to_minus_or_plus_infinity_by_its_first_point():
    xs = [1.0, 4.0]
    point = np.array([1.0, -1.0])                                  # + to - at log2 = 1, x = 2
    rows = [[-1.0, -1.0]] * 10 + [[0.0, -1.0]] * 2 + [[1.0, -1.0]] * 78 + [[1.0, 1.0]] * 10
    band = st.curve_band(np.array(rows), point, xs)
    c = band["crossings"][0]
    assert c["position"] == pytest.approx(2.0)
    assert c["share_found"] == pytest.approx(0.78) and c["share_beyond_low"] == pytest.approx(0.12)
    assert c["share_beyond_high"] == pytest.approx(0.10)
    assert c["low_open"] and c["low"] is None and c["high_open"] and c["high"] is None   # 12% below, 10% above the grid
    only_above = st.curve_band(np.array([[1.0, -1.0]] * 98 + [[1.0, 1.0]] * 2), point, xs)["crossings"][0]
    assert not only_above["low_open"] and only_above["low"] == pytest.approx(2.0) and not only_above["high_open"]
    mostly_above = st.curve_band(np.array([[1.0, -1.0]] * 90 + [[1.0, 1.0]] * 10), point, xs)["crossings"][0]
    assert mostly_above["high_open"] and not mostly_above["low_open"]
    # - to +: a resample that starts at zero or above and has no such crossing is below the grid
    up = st.curve_band(np.array([[0.0, 1.0]] * 50 + [[-1.0, -1.0]] * 50), np.array([-1.0, 1.0]), xs)["crossings"][0]
    assert up["share_beyond_low"] == pytest.approx(0.5) and up["share_beyond_high"] == pytest.approx(0.5)


def test_plus_zero_minus_is_not_a_crossing():
    assert st.crossings([0.0, 1.0, 2.0], np.array([1.0, 0.0, -1.0])) == []
    assert st.crossings([0.0, 1.0, 2.0], np.array([1.0, 0.5, -1.0])) == [(1, pytest.approx(1 + 0.5 / 1.5))]
    band = st.curve_band(np.tile([1.0, 0.0, -1.0], (50, 1)), np.array([1.0, 0.0, -1.0]), [1.0, 2.0, 4.0])
    assert band["crossings"] == [] and band["share_without_crossing"] == 1.0


# The BCG vaccine trials (Colditz et al. 1994, JAMA 271:698-702; `dat.bcg` of the R package metafor), log risk ratios
# as escalc(measure="RR", ai=tpos, bi=tneg, ci=cpos, di=cneg). Published output, metafor's rma.uni reference page
# (Viechtbauer 2010, J Stat Softw 36(3); https://wviechtb.github.io/metafor/reference/rma.uni.html, Examples):
#   fixed effect: estimate -0.4303 (se 0.0405), Q(df = 12) = 152.2330;
#   REML: tau^2 = 0.3132, estimate -0.7145, se 0.1798, 95% CI [-1.0669, -0.3622].
# The test feeds the published REML tau^2 to the weighting step and checks it against that fit. The DerSimonian-Laird
# values (tau^2 0.3088, I^2 92.12%, estimate -0.7141, se 0.1787, the usual ones for method="DL") and the Hartung-Knapp
# ones (se 0.1807, 95% CI [-1.1078, -0.3204] with DL's tau^2; se 0.1808, [-1.1084, -0.3206] with REML's) are not
# printed on that page: they were derived here from the formulas and are pinned as such, not as published numbers.
BCG = [(4, 119, 11, 128), (6, 300, 29, 274), (3, 228, 11, 209), (62, 13536, 248, 12619), (33, 5036, 47, 5761),
       (180, 1361, 372, 1079), (8, 2537, 10, 619), (505, 87886, 499, 87892), (29, 7470, 45, 7232),
       (17, 1699, 65, 1600), (186, 50448, 141, 27197), (5, 2493, 3, 2338), (27, 16886, 29, 17825)]


def _bcg():
    import math
    y = [math.log((a / (a + b)) / (c / (c + d))) for a, b, c, d in BCG]
    v = [1 / a - 1 / (a + b) + 1 / c - 1 / (c + d) for a, b, c, d in BCG]
    return y, v


def test_dersimonian_laird_and_hartung_knapp_on_the_bcg_trials():
    y, v = _bcg()
    dl = st.random_effects(y, v)
    assert dl["fixed"] == pytest.approx(-0.4303, abs=5e-5) and dl["q"] == pytest.approx(152.2330, abs=5e-5)
    assert dl["tau2"] == pytest.approx(0.3088, abs=5e-5) and dl["i2"] == pytest.approx(0.9212, abs=5e-5)
    assert dl["mu"] == pytest.approx(-0.7141, abs=5e-5) and dl["se"] == pytest.approx(0.1787, abs=5e-5)
    assert dl["df"] == 12 and dl["se_hk"] == pytest.approx(0.1807, abs=5e-5)
    assert (dl["low"], dl["high"]) == (pytest.approx(-1.1078, abs=5e-5), pytest.approx(-0.3204, abs=5e-5))
    assert dl["p"] == pytest.approx(0.0019, abs=5e-5)
    reml = st.random_effects(y, v, tau2=0.3132)                    # the published REML fit, weighting step
    assert reml["mu"] == pytest.approx(-0.7145, abs=5e-5) and reml["se"] == pytest.approx(0.1798, abs=5e-5)
    z = st.NormalDist().inv_cdf(0.975)
    assert reml["mu"] - z * reml["se"] == pytest.approx(-1.0669, abs=5e-5)
    assert reml["mu"] + z * reml["se"] == pytest.approx(-0.3622, abs=5e-5)
    assert (reml["low"], reml["high"]) == (pytest.approx(-1.1084, abs=5e-5), pytest.approx(-0.3206, abs=5e-5))


def _edge_curve(rank: int):
    """Two points, n = 10 000: the standardised estimate of the positive point equals the M_b of rank `rank`, so
    n - rank resamples have M_b at or above it; the negative point is far below zero."""
    n = 10_000
    rng = np.random.default_rng(15)
    m = (np.arange(n) + 1) / 8.0                                  # distinct, exact in binary
    P, Q = m[rank], 1000.0
    col0 = P + rng.choice([-1.0, 1.0], n) * m
    col1 = -Q + np.where(np.arange(n) % 2 == 0, 0.5, -0.5)
    return np.stack([col0, col1], axis=1), np.array([P, -Q])


def test_at_the_edge_with_10000_resamples_crosses_is_false_when_p_is_exactly_005():
    dist, point = _edge_curve(9500)                               # 500 of 10 000 resamples at or above: p = 0.05
    band = st.curve_band(dist, point, [1.0, 2.0])
    sd = dist.std(axis=0, ddof=1)
    M = (np.abs(dist - point) / sd).max(axis=1)
    assert band["p_pos"] == 0.05 and band["p"] == 0.05 and band["p_neg"] == 1 / 10_000
    assert band["c"] == float(np.sort(M)[9500])                   # n - ceil(0.05 n), not int(0.95 (n - 1)) = 9499
    assert not band["crosses"]
    dist, point = _edge_curve(9501)                               # 499 at or above: p = 0.0499
    band = st.curve_band(dist, point, [1.0, 2.0])
    assert band["p"] == pytest.approx(0.0499) and band["crosses"]


def test_a_family_without_cells_is_warned_and_the_factor_text_follows_the_family_sizes(tmp_path):
    rng = np.random.default_rng(16)
    deltas = {("oracle", "lexical", None, None): (0.0, 0.0), ("s0", "lexical", "own", 1.0): (-0.1, 0.0),
              ("s2", "lexical", "own", 1.0): (0.0, 0.0)}
    g = _grid(tmp_path, "c1", deltas, schema2=False, rng=rng, n_docs=20)
    for c in g["cells"]:
        for r in c["runs"]:
            _rewrite(Path(r["report"]), lambda i, row: {**row, "fact_set_rr": None})
    res = cf.analyse([("c1", {"cells": g["cells"]}, tmp_path)], n_confirm=300, n_other=200)
    assert any("family fact_set_rr@multi_hop has no confirmatory cell" in w for w in res["warnings"])
    assert "fact_set_rr@multi_hop" not in res["families"]
    tost, ni = cf._tost_factors(res), cf._ni_factors(res)
    assert "`fact_rr@factual` m = 3, 3,41·SE" in tost and "`contained_rr@factual` m = 6, 3,68·SE" in tost
    assert ni == "`fact_rr@factual` m = 6, 3,24·SE"


def test_a_cell_with_an_instrument_failure_is_not_read_in_the_disagreement_table(tmp_path):
    rng = np.random.default_rng(17)
    deltas = {("oracle", "lexical", None, None): (-0.3, 0.3)}     # the two metrics would disagree
    g = _grid(tmp_path, "c1", deltas, schema2=False, rng=rng, n_docs=20)
    runs = {r["name"]: Path(r["report"]) for r in g["cells"][0]["runs"]}
    _rewrite(runs["C_truncate"], lambda i, r: {**r, "sent_tokens": 90})
    res = cf.analyse([("c1", {"cells": g["cells"]}, tmp_path)], n_confirm=300, n_other=200)
    d = [x for x in res["discordances"] if x["rule"] == "truncate" and x["comparison"] == "B-C"][0]
    assert d["status"] == "instrument_failure" and not d["read"] and not d["flagged"]
    assert d["fact_rr_reading"] == d["contained_rr_reading"] == "não lida"
    f = [x for x in res["discordances"] if x["rule"] == "truncate" and x["comparison"] == "B-F"][0]
    assert f["read"] and f["flagged"]                              # the B - F cell passed and is read
    md = cf.render(res)
    assert "| não lida | não lida | não lida | B |" in md
