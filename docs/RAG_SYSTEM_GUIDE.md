# RAG System Guide

- Load and chunk PDFs and texts.
- Embed chunks with OpenAI or SentenceTransformers.
- Persist vector store in vector_store/faiss_index.
- Query vector store for top-k context chunks.
- Provide context chunks to LLM for answer generation.
- Update vector store when data changes.
