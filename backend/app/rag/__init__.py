"""
RAG (Retrieval-Augmented Generation) 模块

这个模块包含了增强AI分析的知识库系统。
"""

from .fursuit_knowledge import FursuitKnowledgeBase
from .embedding_rag import ChromaRAG

__all__ = ['FursuitKnowledgeBase', 'ChromaRAG']
