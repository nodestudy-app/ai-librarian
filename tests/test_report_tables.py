"""The report's tables are the recorded results, printed: nothing in `paper/tabelas/` is typed by hand."""

import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
_SPEC = importlib.util.spec_from_file_location("report_tables", ROOT / "scripts" / "report_tables.py")
report_tables = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(report_tables)

RESULTS = report_tables.DEFAULT_RESULTS


def test_every_tracked_table_is_what_the_recorded_results_print(tmp_path):
    report_tables.write(tmp_path, RESULTS)
    written = sorted(p.name for p in tmp_path.glob("*.tex"))
    assert written == sorted(p.name for p in report_tables.DEFAULT_OUT.glob("*.tex")), "a table is tracked or missing"
    for name in written:
        tracked = (report_tables.DEFAULT_OUT / name).read_text(encoding="utf-8")
        assert tracked == (tmp_path / name).read_text(encoding="utf-8"), (
            f"paper/tabelas/{name} differs from the results: run `python scripts/report_tables.py`")


def test_the_signal_table_carries_the_auroc_of_each_signal_and_the_paired_differences():
    tables = report_tables.build(RESULTS)["e2_sinais"]
    for signal in ("s0", "s1", "s2"):
        report = json.loads((report_tables.DEFAULT_SEGMENTATION / "e2" / f"{signal}_eval.json").read_text(encoding="utf-8"))
        line = next(row for row in tables.splitlines() if row.startswith(f"{signal.upper()} & "))
        assert report_tables.num(report["auroc"]) in line
        # the pooled Pk, as E3 prints it, with never splitting beside it
        assert f"& {report_tables.num(report['pk_pooled'])} & {report_tables.num(report['never_split']['pk_pooled'])} &" in line
    assert r"\textbf{+0,2977}" in tables and r"\textbf{+0,0699}" in tables      # S1 and S2 over S0, interval off zero


def test_a_difference_is_bold_only_when_its_interval_leaves_zero_out():
    inside = {"point": -0.0003, "low": -0.0362, "high": 0.0354, "excludes_zero": False}
    outside = {"point": 0.0258, "low": 0.0088, "high": 0.0423, "excludes_zero": True}
    assert report_tables._cell(inside) == "$-$0,0003 [$-$0,0362; +0,0354]"
    assert report_tables._cell(outside) == r"\textbf{+0,0258} [+0,0088; +0,0423]"


def test_the_rule_table_sets_the_two_corpora_side_by_side_and_the_first_column_is_the_main_table():
    tables = report_tables.build(RESULTS)
    by_arm = {line.split(" & ")[0]: line.split(" & ") for line in tables["e1_regra"].splitlines() if " & " in line}
    main = {line.split(" & ")[0]: line.split(" & ")[1] for line in tables["e1_bracos"].splitlines() if " & " in line}
    assert [a for a in by_arm if a != "braço"] == ["B", "F", "A", "A+", "C", "D"]
    for arm in ("B", "F", "A", "A+", "C", "D"):
        assert by_arm[arm][1] == main[arm]                              # the first corpus, all items: Table e1_bracos
    head = tables["e1_regra"]
    assert "todos (285)" in head and "multi-hop (58)" in head and "todos (252)" in head and "factuais (227)" in head and "multi-hop (25)" in head


def test_the_corrected_corpus_has_the_same_documents_and_factual_questions_and_no_competing_page():
    first = report_tables._load(RESULTS / "e1" / "B.json")
    second = report_tables._load(report_tables.DEFAULT_RULE_RESULTS / "e1" / "B.json")
    assert first["workload"]["bank_sha256"] == second["workload"]["bank_sha256"] and first["workload"]["seed"] == second["workload"]["seed"]
    factual = lambda rep: [(r["item_id"], r["contained_rr"]) for r in rep["rows"] if r["kind"] == "factual"]
    assert factual(first) == factual(second)                            # the same 227 questions, scored the same
    audit = json.loads((report_tables.DEFAULT_RULE_RESULTS / "multi_hop_labels.json").read_text(encoding="utf-8"))
    assert (audit["multi_hop"], audit["with_competing_page"], audit["factual"]) == (25, 0, 227)
    manifest = json.loads((report_tables.DEFAULT_RULE_RESULTS / "corpus_c2_manifest.json").read_text(encoding="utf-8"))
    assert manifest["multi_hop_rule"] == "unique-topics"


def test_the_rule_comparisons_are_the_corrected_corpus_and_say_so():
    table = report_tables.build(RESULTS)["e1_regra_comparacoes"]
    rows = [line for line in table.splitlines() if line.startswith("B $-$")]
    assert rows and all(" & 252 (40) & " in line or " & 25 (9) & " in line for line in rows)


def test_the_first_corpus_audit_is_recorded_beside_the_reports_and_the_text_cites_its_counts():
    audit = json.loads((RESULTS / "multi_hop_labels.json").read_text(encoding="utf-8"))
    assert (audit["multi_hop"], audit["with_competing_page"], audit["factual"]) == (58, 33, 227)
    tex = (ROOT / "paper" / "relatorio.tex").read_text(encoding="utf-8")
    assert f"{audit['with_competing_page']} das {audit['multi_hop']}" in tex


def test_the_eleven_contrasts_keep_their_sign_and_all_but_one_their_detectability_on_the_other_corpora():
    """On `fact_rr` 32 of the 33 cells leave zero out; the one that does not is B against C under S2 in the first corpus."""
    first = report_tables.contrasts(RESULTS)
    sign = lambda cell: "-" if "$-$" in cell.split(" [")[0] else "+"
    detectable = [r"\textbf" in cell for _, cell in first]
    exceptions = []
    for other in (report_tables.DEFAULT_RULE_RESULTS, report_tables.DEFAULT_SEED2_RESULTS):
        second = report_tables.contrasts(other)
        assert len(first) == len(second) == 11 and [n for n, _ in first] == [n for n, _ in second]
        detectable += [r"\textbf" in cell for _, cell in second]
        for (name, a), (_, b) in zip(first, second):
            assert sign(a) == sign(b) or not (r"\textbf" in a and r"\textbf" in b), (other.name, name)   # a detectable difference does not change side
            if (r"\textbf" in a) != (r"\textbf" in b):
                exceptions.append((other.name, name))
    assert sum(detectable) == 32 and len(detectable) == 33
    assert {name for _, name in exceptions} == {"B $-$ C, S2"}


def test_the_delivered_reading_is_a_table_of_the_same_eleven_contrasts():
    tables = report_tables.build(RESULTS)
    rows = [line for line in tables["e2_regra_entregue"].splitlines() if line.startswith(("B $-$", "B (satélite)"))]
    assert len(rows) == 11 and all(line.count(" & ") == 3 for line in rows)
    assert r"\texttt{fact\_hit}" in tables["e2_regra_entregue"]
    oracle = {name: cell for name, cell in report_tables.contrasts(RESULTS, report_tables.DELIVERED)}
    assert oracle["B $-$ C, oracle"].startswith(r"\textbf{+0,0491}")          # B delivers the fact more often than C, a little


def test_the_second_seed_is_the_same_instrument_on_other_documents():
    one = report_tables._load(report_tables.DEFAULT_RULE_RESULTS / "e1" / "B.json")
    two = report_tables._load(report_tables.DEFAULT_SEED2_RESULTS / "e1" / "B.json")
    assert one["workload"]["bank_sha256"] == two["workload"]["bank_sha256"] and one["workload"]["writer"] == two["workload"]["writer"]
    assert one["workload"]["seed"] != two["workload"]["seed"] and one["workload"]["n"] == two["workload"]["n"] == 40
    assert not {r["item_id"] for r in one["rows"]} & {r["item_id"] for r in two["rows"]}       # other documents, other items
    audit = json.loads((report_tables.DEFAULT_SEED2_RESULTS / "multi_hop_labels.json").read_text(encoding="utf-8"))
    assert (audit["multi_hop"], audit["with_competing_page"], audit["factual"]) == (28, 0, 233)
    manifest = json.loads((report_tables.DEFAULT_SEED2_RESULTS / "corpus_c3_manifest.json").read_text(encoding="utf-8"))
    assert manifest["multi_hop_rule"] == "unique-topics" and manifest["seed"] == two["workload"]["seed"]


def test_the_pooled_tables_join_the_two_corrected_corpora_item_by_item():
    tables = report_tables.build(RESULTS)
    head = tables["e1_agrupado"]
    assert "todos (513)" in head and "factuais (460)" in head and "multi-hop (53)" in head
    rows = [line for line in tables["e1_agrupado_comparacoes"].splitlines() if line.startswith("B $-$")]
    assert rows and all(" & 513 (80) & " in line or " & 53 (19) & " in line for line in rows)


def test_the_unit_table_has_one_row_per_segmenter_and_the_oracle_reads_e1():
    table = report_tables.build(RESULTS)["e2_unidade"]
    rows = [line for line in table.splitlines() if line.split(" & ")[0] in ("oracle", "S0", "S1", "S2")]
    assert len(rows) == 4
    assert rows[0].startswith("oracle & 100 & 366,7 & 0,6971")
    assert r"$-$0,1726" in rows[0] and "+0,1799" in rows[0]                       # E1's B against C and F, on fact_rr


def test_the_human_text_table_prints_every_model_with_the_floors_beside_pk():
    tables = report_tables.build(RESULTS)
    text = tables["e3_ancoras"]
    for _key, name, _unit in report_tables.ANCHORS:
        assert name in text
    rows = [line for line in text.splitlines() if " & Jev zero-shot & " in line]
    assert len(rows) == 3
    wiki = json.loads((report_tables.DEFAULT_ANCHORS / "jev_wiki50.json").read_text(encoding="utf-8"))
    assert report_tables.num(wiki["never_split"]["pk_pooled"]) in rows[0] and report_tables.num(wiki["pk_pooled"]) in rows[0]


def test_the_human_text_comparisons_mark_only_the_intervals_that_leave_zero_out():
    text = report_tables.build(RESULTS)["e3_comparacoes"]
    lines = {tuple(part.strip() for part in line.split(" & ")[:2]): line for line in text.splitlines() if " & " in line}
    assert r"\textbf{$-$0,0494}" in lines[("Choi", r"S3 $-$ S1")]                 # S3 below S1 on Choi, interval off zero
    assert r"\textbf" not in lines[("QASPER", r"S3 $-$ S1")]                         # no detectable difference there
    assert r"\textbf" not in lines[("WIKI-50", r"S3 $-$ S1")]


def test_jevs_per_window_answers_are_not_in_any_tracked_report():
    """The provider's terms restrict redistributing its output: only aggregates and comparisons are published."""
    reports = [path for path in report_tables.DEFAULT_ANCHORS.glob("jev_*.json") if "manifest" not in path.name]
    for path in reports + [report_tables.DEFAULT_SEGMENTATION / "e2" / "jev_eval.json"]:
        report = json.loads(path.read_text(encoding="utf-8"))
        assert "scores" not in report and report.get("scores_omitted"), path.name


def test_the_curve_table_has_a_row_per_anchor_and_size_and_marks_the_sizes_where_s3_beats_s1():
    tables = report_tables.build(RESULTS)
    diffs = tables["e3_curva_dif"]
    rows = [line for line in diffs.splitlines() if line.strip().endswith(r"\\") and " & " in line and "artigos" not in line]
    assert len(rows) == 12                                                       # three anchors, four sizes
    at_64 = [line for line in rows if line.split(" & ")[1].strip() == "64"]
    assert len(at_64) == 3 and all(r"\textbf{+0" in line.split(" & ")[2] for line in at_64)       # S3 over S1, interval off zero
    at_8_choi = next(line for line in rows if line.startswith("Choi & 8 &"))
    assert r"\textbf{$-$0,0977}" in at_8_choi                                    # S3 below S1 on Choi with 8 articles
    assert "0,6550" in tables["e3_curva"] and "0,5241" in tables["e3_curva"]
