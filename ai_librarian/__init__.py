"""AI-Librarian research code: synthetic corpus, oracle segmentation, segmentation and retrieval
metrics, bootstrap analysis, and the retrieval path of a production RAG system that arms A, A+, C and D run on,
reimplemented here and held to that system's recorded outputs by a golden test (decision 0009).

Layout (the tutor's tree, one importable package):
  ai_librarian.experiment   skeleton -> synthetic document -> oracle micro-documents -> questions
  ai_librarian.librarian    arm B: catalogue of micro-documents and query-time selection
  ai_librarian.eval         metrics (hit rate, MRR, page MRR; Pk, WindowDiff, boundary F1), bootstrap
  ai_librarian.retrieval    the pipeline arms A / A+ / C / D run on, their configurations, the
                            providers and their cache
"""

__version__ = "0.1.0"
