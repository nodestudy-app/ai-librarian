"""Draw the paper's data figures and write its appendix tables from the small result files in paper/dados/.

    uv run --no-project --with matplotlib python scripts/paper_assets.py

Writes vector PDFs to paper/figuras/ and LaTeX tables to paper/gerado/. Every number comes from a tracked file; nothing is typed here.
Two categorical colours (checked for colour-vision deficiency), the rest in neutral ink.
"""

from __future__ import annotations

import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.ticker import FuncFormatter

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "paper" / "dados"
OUT = ROOT / "paper" / "figuras"
GEN = ROOT / "paper" / "gerado"

BLUE, ORANGE = "#2a78d6", "#eb6834"
INK, INK2, MUTED, GRID = "#0b0b0b", "#52514e", "#898781", "#e1e0d9"
WIDTH = 5.5                       # the text width of the style, in inches

plt.rcParams.update({
    "font.family": "serif", "font.serif": ["Times New Roman", "Times", "STIXGeneral"],
    "mathtext.fontset": "stix", "font.size": 8, "axes.titlesize": 8.5, "axes.labelsize": 8,
    "xtick.labelsize": 7.5, "ytick.labelsize": 7.5, "legend.fontsize": 7.5,
    "axes.edgecolor": MUTED, "axes.linewidth": 0.6, "axes.labelcolor": INK2,
    "xtick.color": MUTED, "ytick.color": MUTED, "xtick.labelcolor": INK2, "ytick.labelcolor": INK2,
    "xtick.major.width": 0.6, "ytick.major.width": 0.6, "xtick.major.size": 2.5, "ytick.major.size": 2.5,
    "axes.spines.top": False, "axes.spines.right": False, "text.color": INK,
    "pdf.fonttype": 42, "savefig.bbox": "tight", "savefig.pad_inches": 0.02,
})


def comma(digits: int, sign: bool = False):
    def fmt(value, _pos=None):
        text = f"{value:+.{digits}f}" if sign else f"{value:.{digits}f}"
        if sign and abs(value) < 10 ** -(digits + 1):
            text = f"{0:.{digits}f}"
        return text.replace(".", ",").replace("-", "−")
    return fmt


def load(name: str):
    return json.loads((DATA / name).read_text())


# ---------------------------------------------------------------------------------------------------------------
# Figure: retrieval, topic units against fixed chunks, with 6 and with 44 topics in the fact bank
# ---------------------------------------------------------------------------------------------------------------

def retrieval() -> None:
    six = {(c["segmenter"], c["selector"], c["kind"], c["contrast"]): c
           for c in load("confirm_2a_resumo.json")["cells"]}
    wide = {(c["segmenter"], c["selector"], c["kind"], c["contrast"]): c
            for c in load("ablacao_44.json") if c["metric"] in ("fact_rr", "fact_set_rr")}
    rows = [("oracle", "lexical"), ("s0", "lexical"), ("s2", "lexical"),
            ("oracle", "laya"), ("s0", "laya"), ("s2", "laya")]
    seg_name = {"oracle": "oráculo", "s0": "S0", "s2": "S2"}
    sel_name = {"lexical": "lexical", "laya": "segmentador"}
    panels = [("factual", "B-C", "Factuais: B − C"), ("multi_hop", "B-C", "Multi-hop: B − C"),
              ("factual", "B-F", "Factuais: B − F"), ("multi_hop", "B-F", "Multi-hop: B − F")]
    limits = {"factual": (-0.46, 0.46), "multi_hop": (-0.13, 0.20)}

    fig, axes = plt.subplots(2, 2, figsize=(WIDTH, 3.5), sharey=True)
    for ax, (kind, contrast, title) in zip(axes.flat, panels):
        ax.axvline(0, color=INK2, lw=0.7, zorder=1)
        ax.axhline(2.5, color=GRID, lw=0.6, zorder=0)
        if (kind, contrast) == ("factual", "B-C"):
            ax.axvline(-0.05, color=MUTED, lw=0.6, ls=(0, (2, 2)), zorder=1)
            ax.text(-0.058, -0.62, "−δ", color=INK2, fontsize=7, ha="right", va="center")
        for i, (seg, sel) in enumerate(rows):
            for data, colour, marker, dy in ((six, BLUE, "o", -0.17), (wide, ORANGE, "s", 0.17)):
                c = data[(seg, sel, kind, contrast)]
                y = i + dy
                ax.plot([c["low"], c["high"]], [y, y], color=colour, lw=1.3, solid_capstyle="butt", zorder=2)
                ax.plot(c["diff"], y, marker=marker, ms=3.6, color=colour, mec="white", mew=0.5, zorder=3)
        ax.set_xlim(*limits[kind])
        ax.set_ylim(5.6, -0.95)
        ax.set_title(title, loc="left", color=INK, pad=3)
        ax.xaxis.set_major_formatter(FuncFormatter(comma(1, sign=True)))
        ax.grid(axis="x", color=GRID, lw=0.5, zorder=0)
        ax.set_axisbelow(True)
        ax.tick_params(axis="y", length=0)
        ax.spines["left"].set_visible(False)
    for ax in axes[:, 0]:
        ax.set_yticks(range(len(rows)))
        ax.set_yticklabels([f"{seg_name[s]} · {sel_name[l]}" for s, l in rows])
    for ax in axes[1]:
        ax.set_xlabel("diferença de MRR (IC de 95%)")
    handles = [Line2D([], [], color=BLUE, marker="o", ms=3.6, lw=1.3, mec="white", mew=0.5,
                      label="banco de 6 tópicos"),
               Line2D([], [], color=ORANGE, marker="s", ms=3.6, lw=1.3, mec="white", mew=0.5,
                      label="banco de 44 tópicos")]
    fig.legend(handles=handles, loc="upper center", ncol=2, frameon=False, bbox_to_anchor=(0.56, 1.03),
               handlelength=2.2, columnspacing=2.0)
    fig.text(0.005, 0.5, "fronteiras · seletor", rotation=90, va="center", ha="left", color=INK2, fontsize=8)
    fig.subplots_adjust(left=0.25, right=0.99, top=0.9, bottom=0.12, hspace=0.42, wspace=0.08)
    fig.savefig(OUT / "recuperacao.pdf")
    plt.close(fig)


# ---------------------------------------------------------------------------------------------------------------
# Figure: answer factuality against the words each arm sends
# ---------------------------------------------------------------------------------------------------------------

def factuality() -> None:
    cells = load("factualidade.json")["cells"]
    panels = [("Texto template", ("lexical/tplv2_L1", "lexical/tplv2_L2")),
              ("Prosa", ("lexical/llm_L1", "lexical/llm_L2"))]
    offsets = {"Texto template": {"A": (0, -9), "D": (0, 6), "B": (5, -8), "C": (-4, 6), "F": (-6, -9), "A+": (0, 6)},
               "Prosa": {"A": (-7, -3), "D": (7, 4), "B": (8, 0), "C": (-8, 2), "F": (-8, 0), "A+": (0, 6)}}
    fig, axes = plt.subplots(1, 2, figsize=(WIDTH, 2.25), sharey=True)
    for ax, (title, names) in zip(axes, panels):
        for arm in ("A", "A+", "D", "C", "F", "B"):
            xs = [cells[n][arm]["words"] for n in names]
            ys = [cells[n][arm]["factuality"] for n in names]
            x, y = sum(xs) / 2, sum(ys) / 2
            colour = BLUE if arm == "B" else ORANGE if arm == "C" else INK2
            ax.plot([x, x], [min(ys), max(ys)], color=colour, lw=1.1, zorder=2)
            ax.plot(x, y, marker="o", ms=4.2, color=colour, mec="white", mew=0.6, zorder=3)
            dx, dy = offsets[title][arm]
            ax.annotate(arm, (x, y), xytext=(dx, dy), textcoords="offset points", ha="center", va="center",
                        fontsize=8, color=INK, fontweight="bold" if arm in "BC" else "normal")
        ax.set_title(title, loc="left", color=INK, pad=3)
        ax.set_xlabel("palavras entregues ao gerador por pergunta")
        ax.grid(color=GRID, lw=0.5)
        ax.set_axisbelow(True)
        ax.yaxis.set_major_formatter(FuncFormatter(comma(1)))
        ax.xaxis.set_major_formatter(FuncFormatter(lambda v, _p: f"{v:,.0f}".replace(",", ".")))
        lo, hi = ax.get_xlim()
        ax.set_xlim(lo - 0.08 * (hi - lo), hi + 0.08 * (hi - lo))
    axes[0].set_ylabel("respostas aceitas pelo juiz")
    axes[0].set_ylim(0.6, 1.02)
    handles = [Line2D([], [], color=BLUE, marker="o", ms=4.2, lw=0, mec="white", label="B: blocos por tópico"),
               Line2D([], [], color=ORANGE, marker="o", ms=4.2, lw=0, mec="white", label="C: corte fixo, mesmo orçamento"),
               Line2D([], [], color=INK2, marker="o", ms=4.2, lw=0, mec="white", label="demais braços")]
    fig.legend(handles=handles, loc="upper center", ncol=3, frameon=False, bbox_to_anchor=(0.54, 1.06),
               handletextpad=0.2, columnspacing=1.6)
    fig.subplots_adjust(left=0.1, right=0.99, top=0.86, bottom=0.2, wspace=0.08)
    fig.savefig(OUT / "factualidade.pdf")
    plt.close(fig)


# ---------------------------------------------------------------------------------------------------------------
# Figure: boundary AUROC by encoder and training signal
# ---------------------------------------------------------------------------------------------------------------

ANCHORS = [("wiki50", "WIKI-50"), ("choi", "Choi"), ("qasper", "QASPER")]


def signals() -> None:
    models = load("segmentacao_auroc.json")["models"]
    table = {(m["encoder"], m["signal"]): m["scores"] for m in models}
    rows = ["S0", "S1 template", "S1 prosa", "S3 (64)"]
    labels = ["S0, sem ajuste", "S1, texto template", "S1, prosa", "S3, 64 artigos"]
    fig, axes = plt.subplots(1, 3, figsize=(WIDTH, 1.85), sharey=True)
    for ax, (key, title) in zip(axes, ANCHORS):
        ax.axvline(0.5, color=MUTED, lw=0.6, ls=(0, (1, 2)), zorder=1)
        jev = table[("Jev", "S0")][key]["auroc"]
        ax.axvline(jev, color=INK2, lw=0.8, ls=(0, (4, 2)), zorder=1)
        ax.text(jev, -0.72, "Jev", ha="center", va="bottom", fontsize=7, color=INK2)
        ax.text(0.5, -0.72, "acaso", ha="center", va="bottom", fontsize=7, color=INK2)
        for i, row in enumerate(rows):
            laya, mm = table[("Laya", row)][key], table[("mmBERT", row)][key]
            ax.plot([laya["auroc"], mm["auroc"]], [i, i], color=GRID, lw=1.6, zorder=1, solid_capstyle="round")
            if "auroc_min" in laya:
                ax.plot([laya["auroc_min"], laya["auroc_max"]], [i, i], color=BLUE, lw=1.1, zorder=2)
            ax.plot(laya["auroc"], i, marker="o", ms=4.4, color=BLUE, mec="white", mew=0.6, zorder=3)
            ax.plot(mm["auroc"], i, marker="s", ms=4.2, color=ORANGE, mec="white", mew=0.6, zorder=3)
        ax.set_xlim(0.44, 1.0)
        ax.set_ylim(3.5, -0.75)
        ax.set_title(title, loc="left", color=INK, pad=11)
        ax.set_xticks([0.5, 0.6, 0.7, 0.8, 0.9, 1.0])
        ax.xaxis.set_major_formatter(FuncFormatter(comma(1)))
        ax.grid(axis="x", color=GRID, lw=0.5)
        ax.set_axisbelow(True)
        ax.tick_params(axis="y", length=0)
        ax.spines["left"].set_visible(False)
        ax.set_xlabel("AUROC da fronteira")
    axes[0].set_yticks(range(len(rows)))
    axes[0].set_yticklabels(labels)
    handles = [Line2D([], [], color=BLUE, marker="o", ms=4.4, lw=0, mec="white", label="Laya"),
               Line2D([], [], color=ORANGE, marker="s", ms=4.2, lw=0, mec="white", label="mmBERT")]
    fig.legend(handles=handles, loc="upper center", ncol=2, frameon=False, bbox_to_anchor=(0.58, 1.1),
               handletextpad=0.2, columnspacing=1.8)
    fig.subplots_adjust(left=0.2, right=0.99, top=0.8, bottom=0.22, wspace=0.1)
    fig.savefig(OUT / "sinais_auroc.pdf")
    plt.close(fig)


# ---------------------------------------------------------------------------------------------------------------
# Figure: the S3 data curve, one panel per evaluation set
# ---------------------------------------------------------------------------------------------------------------

def curve() -> None:
    data = load("curve_s3.json")["anchors"]
    jev = {m["encoder"]: m["scores"] for m in load("segmentacao_auroc.json")["models"]}["Jev"]
    panels = [("wiki50", "WIKI-50"), ("choi", "Choi"), ("qasper", "QASPER"), ("wiki727k", "Wiki-727K (teste)")]
    fig, axes = plt.subplots(1, 4, figsize=(WIDTH, 1.9), sharey=True)
    for ax, (key, title) in zip(axes, panels):
        points = sorted(data[key], key=lambda p: p["n"])
        ns = [p["n"] for p in points]
        mean = [p["mean"]["auroc"] for p in points]
        low = [min(s["auroc"] for s in p["per_seed"].values()) for p in points]
        high = [max(s["auroc"] for s in p["per_seed"].values()) for p in points]
        s0, s1 = points[0]["s0"]["point"]["auroc"], points[0]["s1"]["point"]["auroc"]
        ax.axhline(0.5, color=MUTED, lw=0.6, zorder=1)
        ax.axhline(s1, color=ORANGE, lw=0.9, ls=(0, (4, 2)), zorder=1)
        ax.axhline(s0, color=INK2, lw=0.7, ls=(0, (1, 1.5)), zorder=1)
        if key in jev:
            ax.axhline(jev[key]["auroc"], color=INK, lw=0.7, ls=(0, (6, 2, 1, 2)), zorder=1)
        ax.fill_between(ns, low, high, color=BLUE, alpha=0.16, lw=0, zorder=2)
        for seed in points[0]["per_seed"]:
            ax.plot(ns, [p["per_seed"][seed]["auroc"] for p in points], color=BLUE, lw=0.4, alpha=0.45, zorder=2)
        ax.plot(ns, mean, color=BLUE, lw=1.5, marker="o", ms=3.4, mec="white", mew=0.5, zorder=3)
        ax.set_xscale("log", base=2)
        ax.set_xticks(ns)
        ax.set_xticklabels([str(n) for n in ns])
        ax.minorticks_off()
        ax.set_ylim(0.42, 0.97)
        ax.set_yticks([0.5, 0.6, 0.7, 0.8, 0.9])
        ax.set_title(title, loc="left", color=INK, pad=3)
        ax.grid(axis="y", color=GRID, lw=0.5)
        ax.set_axisbelow(True)
        ax.yaxis.set_major_formatter(FuncFormatter(comma(1)))
    axes[0].set_ylabel("AUROC da fronteira")
    fig.text(0.54, 0.015, "artigos de treino com títulos de seção (Wiki-727K)", ha="center", color=INK2, fontsize=8)
    handles = [Line2D([], [], color=BLUE, marker="o", ms=3.4, lw=1.5, mec="white", label="S3, média de 5 sementes (faixa: mín.–máx.)"),
               Line2D([], [], color=ORANGE, lw=0.9, ls=(0, (4, 2)), label="S1, texto template"),
               Line2D([], [], color=INK2, lw=0.7, ls=(0, (1, 1.5)), label="S0, sem ajuste"),
               Line2D([], [], color=INK, lw=0.7, ls=(0, (6, 2, 1, 2)), label="Jev")]
    axes[0].text(250, 0.492, "acaso", ha="right", va="top", fontsize=7, color=INK2)
    fig.legend(handles=handles, loc="upper center", ncol=4, frameon=False, bbox_to_anchor=(0.54, 1.09),
               handlelength=2.4, columnspacing=1.2)
    fig.subplots_adjust(left=0.085, right=0.995, top=0.84, bottom=0.2, wspace=0.1)
    fig.savefig(OUT / "curva_s3.pdf")
    plt.close(fig)


# ---------------------------------------------------------------------------------------------------------------
# Appendix tables
# ---------------------------------------------------------------------------------------------------------------

def num(value: float, digits: int = 3, sign: bool = False) -> str:
    text = f"{value:+.{digits}f}" if sign else f"{value:.{digits}f}"
    if sign and round(value, digits) == 0:
        text = f"{0:.{digits}f}"
    return "$" + text.replace(".", "{,}") + "$"


def interval(cell: dict) -> str:
    low, high = num(cell["low"], 3, True)[1:-1], num(cell["high"], 3, True)[1:-1]
    return f"{num(cell['diff'], 3, True)} {{\\scriptsize$[{low};\\,{high}]$}}"


def retrieval_table() -> None:
    six = {(c["segmenter"], c["selector"], c["kind"], c["contrast"]): c
           for c in load("confirm_2a_resumo.json")["cells"]}
    wide = {(c["segmenter"], c["selector"], c["kind"], c["contrast"]): c
            for c in load("ablacao_44.json") if c["metric"] in ("fact_rr", "fact_set_rr")}
    rows = [("oracle", "lexical"), ("s0", "lexical"), ("s2", "lexical"),
            ("oracle", "laya"), ("s0", "laya"), ("s2", "laya")]
    seg = {"oracle": "oráculo", "s0": "S0", "s2": "S2"}
    sel = {"lexical": "lexical", "laya": "segmentador"}
    lines = []
    for kind, label in (("factual", "Perguntas factuais"), ("multi_hop", "Perguntas \\emph{multi-hop}")):
        lines.append(f"    \\multicolumn{{6}}{{l}}{{\\emph{{{label}}}}} \\\\")
        for s, l in rows:
            cells = [interval(d[(s, l, kind, c)]) for c in ("B-C", "B-F") for d in (six, wide)]
            lines.append(f"    {seg[s]} & {sel[l]} & " + " & ".join(cells) + " \\\\")
        if kind == "factual":
            lines.append("    \\midrule")
    head = [r"\begin{tabular}{llrrrr}", r"    \toprule",
            r"    & & \multicolumn{2}{c}{B $-$ C} & \multicolumn{2}{c}{B $-$ F} \\",
            r"    \cmidrule(lr){3-4}\cmidrule(lr){5-6}",
            r"    fronteiras & seletor & 6 tópicos & 44 tópicos & 6 tópicos & 44 tópicos \\", r"    \midrule"]
    (GEN / "recuperacao.tex").write_text("\n".join(head + lines + [r"    \bottomrule", r"\end{tabular}"]) + "\n")


def curve_table() -> None:
    data = load("curve_s3.json")["anchors"]
    order = ["wiki50", "choi", "qasper", "wiki727k"]
    jev = {m["encoder"]: m["scores"] for m in load("segmentacao_auroc.json")["models"]}["Jev"]

    def triple(score: dict | None) -> str:
        if score is None:
            return "-- & -- & --"
        return " & ".join(num(score[k]) for k in ("auroc", "f1", "pk_pooled"))

    lines = []
    for label, key in (("S0, sem ajuste", "s0"), ("S1, texto template", "s1")):
        lines.append(f"    {label} & " + " & ".join(triple(data[a][0][key]["point"]) for a in order) + " \\\\")
    lines.append("    Jev, sem ajuste & " + " & ".join(triple(jev.get(a)) for a in order) + " \\\\")
    lines.append("    \\midrule")
    for i, n in enumerate(p["n"] for p in sorted(data["choi"], key=lambda p: p["n"])):
        lines.append(f"    S3, {n} artigos & " + " & ".join(
            triple(sorted(data[a], key=lambda p: p["n"])[i]["mean"]) for a in order) + " \\\\")
    groups = ["WIKI-50", "Choi", "QASPER", "Wiki-727K (teste)"]
    head = [r"\begin{tabular}{l" + "r" * 12 + "}", r"    \toprule",
            "    & " + " & ".join(rf"\multicolumn{{3}}{{c}}{{{g}}}" for g in groups) + r" \\",
            "    " + "".join(rf"\cmidrule(lr){{{2 + 3 * i}-{4 + 3 * i}}}" for i in range(4)),
            "    modelo" + r" & AUROC & F1 & $P_k$" * 4 + r" \\", r"    \midrule"]
    (GEN / "curva_s3.tex").write_text("\n".join(head + lines + [r"    \bottomrule", r"\end{tabular}"]) + "\n")


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    retrieval()
    factuality()
    signals()
    curve()
    GEN.mkdir(parents=True, exist_ok=True)
    retrieval_table()
    curve_table()
    print("wrote", ", ".join(sorted(p.name for p in [*OUT.glob("*.pdf"), *GEN.glob("*.tex")])))
