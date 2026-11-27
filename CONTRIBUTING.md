# Contributing

Issues and pull requests are welcome. Every change keeps the test suite green (`python -m pytest`, with the `satellite` extra installed so the model tests are not skipped) and makes no model call or download inside a test.

Every experiment is a reproducible command (`python -m ai_librarian ...`), and every report records the seed, the corpus size, the bootstrap draws, the writer version, the fact bank hash and, for the pipeline arms, the configuration, the providers and the code commit. A change to the fact bank, the writer, an arm's configuration or a provider changes the instrument: say so in the pull request and rerun the baseline before comparing. A change to the design (a new arm, a new metric, anything about human data) comes with a note in `docs/decisions/`.

The retrieval pipeline in `ai_librarian/retrieval/` must reproduce the recorded outputs in `tests/golden/` (`tests/test_retrieval_parity.py`); never edit the golden file by hand.

Style: Python 3.11+, `ruff check ai_librarian scripts tests` clean (configuration in `pyproject.toml`), standard library wherever possible, type hints on signatures, docstrings that say why.
