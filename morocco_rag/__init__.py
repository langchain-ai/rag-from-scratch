# morocco_rag package
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .loader import MoroccoDocumentLoader
    from .chunking import MultiRepresentationChunker
    from .embeddings import get_embeddings
    from .hybrid_retriever import HybridRetriever
    from .reranker import CorrectiveReRanker
    from .pipeline import MoroccoRAGPipeline
    from .translator import DocumentTranslator, detect_language, create_translation_tool
    from .generator import QwenGenerator

__all__ = [
    "MoroccoDocumentLoader",
    "MultiRepresentationChunker",
    "get_embeddings",
    "HybridRetriever",
    "CorrectiveReRanker",
    "MoroccoRAGPipeline",
    "DocumentTranslator",
    "detect_language",
    "create_translation_tool",
    "QwenGenerator",
]

_SUBMODULE_MAP = {
    "MoroccoDocumentLoader": ".loader",
    "MultiRepresentationChunker": ".chunking",
    "get_embeddings": ".embeddings",
    "HybridRetriever": ".hybrid_retriever",
    "CorrectiveReRanker": ".reranker",
    "MoroccoRAGPipeline": ".pipeline",
    "DocumentTranslator": ".translator",
    "detect_language": ".translator",
    "create_translation_tool": ".translator",
    "QwenGenerator": ".generator",
}

def __getattr__(name: str):
    if name in _SUBMODULE_MAP:
        import importlib
        module = importlib.import_module(_SUBMODULE_MAP[name], __package__)
        val = getattr(module, name)
        globals()[name] = val
        return val
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
