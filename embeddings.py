from utils.doc_loader import load_policies
from utils.vector_store import create_vector_store
from langchain_text_splitters import RecursiveCharacterTextSplitter

def main():
    print("Loading policies...")
    docs = load_policies()
    
    if not docs:
        print("No policy documents found in /policies folder!")
        return
    
    print(f"Loaded {len(docs)} documents")
    
    splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
    chunks = []
    for doc in docs:
        chunks.extend(splitter.split_text(doc))
    
    print(f"Total text chunks created: {len(chunks)}")

    vectordb = create_vector_store(chunks)
    print("✓ Vector store created and persisted to disk.")

if __name__ == "__main__":
    main()
