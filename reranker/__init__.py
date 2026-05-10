"""
Reranker implementations for mem0 search functionality.
"""

from .base import BaseReranker

__all__ = ["BaseReranker", "CohereReranker", "SentenceTransformerReranker"]


def __getattr__(name):
	if name == "CohereReranker":
		from .cohere_reranker import CohereReranker

		return CohereReranker
	if name == "SentenceTransformerReranker":
		from .sentence_transformer_reranker import SentenceTransformerReranker

		return SentenceTransformerReranker
	raise AttributeError(f"module {__name__!r} has no attribute {name!r}")