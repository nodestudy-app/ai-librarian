# AI-Librarian

**What training signal does a sub-billion-parameter model need to segment text by topic for retrieval, and how far does what it learns travel?**

Henrique Borges Carvalho, Kauan Kevem S Farias · Fundação Getulio Vargas (FGV)

Code, synthetic data and analysis for the AI-Librarian study. The phase 1 report is [`paper/relatorio.tex`](paper/relatorio.tex) (in Portuguese, as are the design notes in [`docs/`](docs/)); the code, this README and the test suite are in English.

## Overview

RAG systems cut every document into fixed-size chunks before anyone asks a question. The usual fixes (sentence windows, auto-merging, reranking) act at query time and leave the retrieval unit unchanged. The systems question is how much retrieval quality survives, at an equal token budget, when the unit is instead produced offline by a small model that segments by topic. The learning question, which this study is about, is **which training signal** that model needs to learn the topic-boundary decision, and whether what it learns on synthetic text, where the label is exact and free, **transfers** to human text without structural markup, where no label exists at all.

Six arms, same generator, same prompt. B, C and F get the same token budget by construction; A, A+ and D retrieve `top_k = 5` passages, and the tokens they send are reported, not controlled.

| arm | what it is |
|---|---|
| **A** | fixed-size chunking with hybrid dense and lexical search |
| **A+** | A plus sibling auto-merge, sentence window and cross-encoder reranking |
| **B** | AI-Librarian: the satellite model segments documents offline into topic micro-documents; at query time a lexical catalogue proposes candidates and the satellite selects |
| **C** | budget control: fixed-size chunking with `top_k` matched to B's tokens |
| **D** | contextual embeddings: each chunk gets a generated context line at ingestion |
| **F** | unit control: fixed-size chunking with B's first stage, B's selector and B's budget, so B against F isolates the retrieval unit |

Arms A, A+, C and D reproduce the retrieval path of a production RAG tutoring system (NodeStudy, founded by one of the authors). The algorithm and its parameters are reimplemented in `ai_librarian/retrieval/`, and `tests/test_retrieval_parity.py` requires this code to reproduce, chunk for chunk and ranked list for ranked list, the outputs that system's own code recorded in `tests/golden/`. No production code, prompt or user data is in this repository.

Four training signals, all on the same satellite, [`laya-multilingual`](ai_librarian/segmenter/laya.py) (322M parameters, open weights): **S0** the model without tuning (the floor); **S1** exact supervision from the synthetic skeleton, whose ideal segmentation is known by construction; **S2** distillation from a teacher (in phase 1, self-distillation from S0); and **S3** human structural supervision, the boundaries authors already wrote as first-level section headings, as in Koshorek et al. (2018). One model under four signals measures the signal and not the model. Two references sit beside them: the closed Jev model, zero-shot and only on synthetic and public text, and plain mmBERT-base, the backbone without Laya's decision pre-training.

The null hypothesis has two parts: (a) at an equal budget the satellite does not beat C or D; (b) synthetic training buys nothing over free human structural supervision: on human text S1 does not beat S3, and on unmarked text neither beats S0. Significance is a 95% paired bootstrap that resamples documents, with seeds and sizes fixed in advance (`ai_librarian.eval.analysis`, seed `20260915`).

## Phase 1 results

All retrieval numbers are on the deterministic template corpus (three corpora of 40 documents, two seeds); the report gives every interval and table.

- At an equal token budget, topic micro-documents put the fact earlier than fixed chunks under every selector and every segmenter: +0.05 to +0.38 in `fact_rr` across the three corpora.
- Against fixed chunks with hybrid search, the unit loses on position when the selector is the lexical floor and wins when it is the untuned satellite (+0.04 to +0.10).
- Measured by delivery alone (`fact_hit`, whether the fact reached the reader at all), the unit ties or beats fixed chunks in 14 of 15 comparisons. This reading was chosen after seeing the results and describes rather than tests.
- S1 saturates on the template corpus, so the learning question cannot be answered there. On human text, S3 overtakes synthetic S1 only with enough articles, and the open model stays at 0.48 to 0.66 AUROC, well below the closed Jev reference.

What phase 1 does not show: retrieval on prose written by a language model, retrieval on human text, and factuality of the generated answers. These are the next steps the report lists.

## Phase 2 results

Phase 2 ran those steps and changes two conclusions. The full write-up (in Portuguese) is [`docs/resultados/2026-11-27-fase-2.md`](docs/resultados/2026-11-27-fase-2.md); the reports and commands are in [`experiment/results/2026-11-27-fase-2/`](experiment/results/2026-11-27-fase-2/README.md).

- **Phase 1's retrieval gain came from the fact bank.** The six-topic bank repeats pages across documents. With a 44-topic bank (352 independently checked facts), B − C with the satellite selector flips from +0.04 to +0.10 to −0.09 in `fact_rr`.
- **At an equal budget, topic units lose to fixed chunks with hybrid search** on template text (−0.09 to −0.18), on LLM-written prose (−0.18 to −0.27), on MultiHop-RAG and on QASPER (−0.074). Answer factuality on prose: 0.67 to 0.81 for B against 0.98 for A+.
- **The backbone matters more than the training signal.** Untrained mmBERT reaches 0.73 (WIKI-50) and 0.88 (Choi) AUROC against 0.54 and 0.59 for Laya; mmBERT with S3 on 64 articles reaches 0.81 and 0.75 (QASPER), above the closed Jev reference.
- **Synthetic labels transfer when the synthetic text is realistic.** S1 trained on LLM-written prose beats S1 trained on template text for both encoders (mmBERT: +0.244 on Choi, +0.054 on QASPER), yet free human headings (S3) still win on real document structure (WIKI-50 −0.110, QASPER −0.047).
- **Human headings teach from about 32 articles and keep improving to 128** (mean 0.81 on WIKI-50 over three seeds); seed variance is large mid-curve and small at 128.

## Installation

```bash
python -m pip install -e ".[dev,satellite]"   # without the satellite extra the model tests are skipped
python -m pytest                              # no model call and no download; the satellite tests use a tiny random encoder
```

The package itself depends only on the Python standard library (3.11+). The `satellite` extra adds torch and transformers; `open` adds sentence-transformers for open-weight embedders and rerankers.

## Quick start

```bash
python -m ai_librarian corpus --out runs/c1 --n 40 --seed 20260915 --density mixed --pages 4
python -m ai_librarian arm --arm B --corpus runs/c1 --report runs/c1/B.json        # oracle segmentation + lexical catalogue
python -m ai_librarian analyze --report runs/c1/B.json --metric fact_rr
python -m ai_librarian analyze --report runs/c1/B.json --metric set_rr            # multi-hop items only
python -m ai_librarian instrument                                                 # the 26-item pt-BR instrument and its recorded baseline
python -m ai_librarian anchors                                                    # the public datasets: which are present and where they come from
```

`corpus` with the template writer (one sentence per fact, no model) is deterministic: same seed, same fact bank, same writer version, same bytes. `--writer llm` has a model write the prose from the skeleton and runs the questions through a factual consistency filter; every call is cached, so the cache reproduces the corpus without the provider.

### The satellite

The satellite needs torch, a GPU with about 4 GB, and the `laya-multilingual` weights at the revision pinned in `ai_librarian/segmenter/laya.py` (`--laya-dir` or `AI_LIBRARIAN_LAYA_DIR`; nothing is downloaded without `--download-laya`, about 680 MB). Everything that chooses (the question, the epoch, the temperature, the threshold) chooses on the `--dev` corpus; everything reported is measured on another.

```bash
python -m ai_librarian corpus --out runs/train --n 200 --seed 101
python -m ai_librarian corpus --out runs/dev   --n 40  --seed 202
python -m ai_librarian satellite fit  --signal s0 --dev runs/dev --out runs/sat/s0
python -m ai_librarian satellite fit  --signal s1 --dev runs/dev --train runs/train --like runs/sat/s0 --out runs/sat/s1
python -m ai_librarian satellite label --model runs/sat/s0 --corpus runs/train --out runs/sat/labels.json
python -m ai_librarian satellite fit  --signal s2 --dev runs/dev --train runs/train --labels runs/sat/labels.json --like runs/sat/s0 --out runs/sat/s2
python -m ai_librarian satellite fit  --signal s3 --dev runs/dev --anchor wiki727k --anchor-limit 2000 --like runs/sat/s0 --out runs/sat/s3
python -m ai_librarian satellite eval --model runs/sat/s1 --corpus runs/c1 --report runs/sat/s1_eval.json      # Pk, WindowDiff, F1, AUROC, ECE
python -m ai_librarian satellite eval --model runs/sat/s3 --anchor wiki50 --report runs/sat/s3_wiki50.json
python -m ai_librarian satellite curve --like runs/sat/s0 --train runs/train --dev runs/dev --eval runs/c1 --out runs/sat/curve --report runs/sat/curve.json
python -m ai_librarian arm --arm B --corpus runs/c1 --segmenter s1 --checkpoint runs/sat/s1 --report runs/c1/B_s1.json
python -m ai_librarian arm --arm F --corpus runs/c1 --report runs/c1/F.json      # after B, with the same --selector
```

Each checkpoint is a directory with a `manifest.json` (checkpoint id and revision, question, seed, data size, compute, temperature, threshold, calibration before and after) and, except for S0, `trained.safetensors` holding only what was tuned (LoRA on the encoder plus the decision head).

### The pipeline arms

```bash
python -m ai_librarian arm --arm A  --corpus runs/c1 --report runs/c1/A.json      # hosted embedder: OPENAI_API_KEY
python -m ai_librarian arm --arm C  --corpus runs/c1 --report runs/c1/C.json      # reads runs/c1/budget_B.json
python -m ai_librarian arm --arm A+ --corpus runs/c1 --report runs/c1/A+.json     # hosted reranker: COHERE_API_KEY
python -m ai_librarian arm --arm D  --corpus runs/c1 --report runs/c1/D.json --context-model <model>
python -m ai_librarian analyze --report runs/c1/B.json --against runs/c1/A.json --metric fact_rr
```

`--embedder st:<id>@<revision>` and `--reranker ce:<id>@<revision>` swap the hosted providers for open-weight models, and `--context-base-url` points D at any OpenAI-compatible endpoint, a local server included. `--embedder hashing --reranker overlap --context-model section` runs the whole pipeline with no model at all: a smoke test, never a result.

### Reproducing the report

Every table and figure in the report is generated by `scripts/report_tables.py` from the recorded reports in `experiment/results/`, and `tests/test_report_tables.py` fails if a tracked table differs from them. Each dated folder there has a `README.md` listing, in order, the commands that regenerate its reports. Corpora and satellite checkpoints stay out of git and regenerate from their seeds.

## Metrics

On the template corpus the headline metric is `fact_rr`: the reciprocal rank of the first passage that carries the sentence of a fact the question declares, from whichever document it comes. Multi-hop items, which declare two facts, add `fact_set_rr` and `fact_set_coverage`. Page metrics sit beside them: `contained_rr` (reads every page a passage spans), `page_rr` (first page only, as the reference system's own harness scores it), and `coverage` and `set_rr` for multi-hop sets. `fact_hit` is the delivery reading and `vendi` the effective number of distinct passages sent. For segmentation, Pk, WindowDiff, boundary F1, AUROC and ECE, always with the window unit, the heading level and the random floor beside them; the Pk of a dataset is pooled over windows, as in Koshorek et al.

## Repository layout

```
ai_librarian/
  experiment/      synthetic skeletons, the template and LLM writers, the consistency filter, oracle segmentation, budget matching
  librarian/       arm B: micro-document catalogue and selection
  segmenter/       the satellite: windows, questions, the shared model and training for S0 to S3, evaluation, the Jev reference
  eval/            retrieval metrics, segmentation metrics, paired bootstrap, calibration, the 26-item instrument, public dataset loaders
  retrieval/       the pipeline of arms A, A+, C and D: configuration, chunking, BM25, fusion, reranking, providers, cache
experiment/arms/   one TOML per arm
experiment/results the recorded reports the report's tables are generated from
eval/instrument/   four original documents and 26 items with a recorded baseline
eval/anchors/      empty by design: each public dataset is downloaded by whoever runs, under its licence
paper/             the phase 1 report, its generated tables and figures
docs/              design notes (decisions/) and reading notes
scripts/           report tables, comparisons, factuality, review packets
tests/             what a reviewer needs to trust a number; golden/ holds the reference system's recorded outputs
```

## Data

The synthetic corpus is the main instrument, because it is the only place where conceptual density is a controlled variable and questions derive from declared facts. Human text enters only through existing public datasets, registered with licence, provenance and loader in [`eval/anchors/`](eval/anchors/README.md): MultiHop-RAG and QASPER for retrieval, QASPER, Wiki-727K, WIKI-50 and Choi for segmentation. None is redistributed here.

## Reproducibility

Every report records `seed`, `n`, `n_boot`, the writer version and the fact bank hash, and for arms A, A+, C and D the full pipeline configuration, the providers and the code commit (commit ids in recorded reports refer to the development history, which is not part of this release). The commands record all of this themselves; a number without these fields does not enter the report.

## Citation

```bibtex
@techreport{carvalho2026ailibrarian,
  title       = {{AI-Librarian}: que sinal de treino um modelo pequeno precisa para segmentar texto por t{\'o}pico em {RAG}. Relat{\'o}rio da fase 1},
  author      = {Carvalho, Henrique Borges and Farias, Kauan Kevem S},
  institution = {Funda{\c{c}}{\~a}o Getulio Vargas},
  year        = {2026},
  month       = nov
}
```

## Licence

Code: [Apache License 2.0](LICENSE). Synthetic corpus, recorded results, tables and figures: [CC BY 4.0](LICENSE-DATA.md). The public datasets keep their own licences and are not redistributed.
