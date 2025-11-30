import os
from langchain_community.vectorstores import Chroma

try:
    from langchain_huggingface import HuggingFaceEmbeddings
except ImportError:
    # Fallback to langchain_community if langchain_huggingface is not available
    from langchain_community.embeddings import HuggingFaceEmbeddings

def _get_embeddings():
    """Get HuggingFace embeddings (local, no API calls needed)."""
    # Using a fast and efficient model that works well for retrieval
    return HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2",
        model_kwargs={'device': 'cpu'},  # Use 'cuda' if you have GPU
        encode_kwargs={'normalize_embeddings': True}
    )

def create_vector_store(text_chunks, persist_directory=".chromadb"):
    embeddings = _get_embeddings()
    vectordb = Chroma.from_texts(
        texts=text_chunks, 
        embedding=embeddings, 
        persist_directory=persist_directory
    )
    # Persist is automatic in Chroma 0.4.x+, but keeping for compatibility
    if hasattr(vectordb, 'persist'):
        vectordb.persist()
    return vectordb

def load_vector_store(persist_directory=".chromadb"):
    embeddings = _get_embeddings()
    return Chroma(
        persist_directory=persist_directory, 
        embedding_function=embeddings
    )
