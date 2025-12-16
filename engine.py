import pandas as pd
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_core.documents import Document
import ast

# 1. Initialize Embeddings (Runs locally, no API key needed)
embedding_fn = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
PERSIST_DIR = "./shl_vector_db"

def build_index():
    print("Building Vector Index...")
    df = pd.read_csv("shl_data.csv")
    
    docs = []
    for _, row in df.iterrows():
        # Create a rich text representation for the AI to understand
        content = f"Title: {row['name']}\nCategory: {row['category']}\nDescription: {row['description']}"
        
        # Store metadata for the API response
        meta = {
            "url": row['url'],
            "name": row['name'],
            "duration": row['duration'],
            "adaptive_support": row['adaptive_support'],
            "remote_support": row['remote_support'],
            "test_type": str(row['test_type']) # Chroma requires strings/ints in metadata
        }
        docs.append(Document(page_content=content, metadata=meta))
    
    # Create DB
    Chroma.from_documents(docs, embedding_fn, persist_directory=PERSIST_DIR)
    print("Index Built!")

def get_recommendations(query, k=10):
    # Load DB
    db = Chroma(persist_directory=PERSIST_DIR, embedding_function=embedding_fn)
    
    # "Balance" Strategy: Naive implementation
    # Ideally, you use an LLM here to split the query. 
    # For now, we search the full query.
    results = db.similarity_search(query, k=k)
    return results

if __name__ == "__main__":
    build_index() # Run this once to create the DB