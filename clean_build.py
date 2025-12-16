import os
import shutil
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_core.documents import Document
import pandas as pd

# CONFIG
DB_FOLDER = "./shl_vector_db"
DATA_FILE = "shl_data.csv"

def clean_and_rebuild():
    # 1. DELETE OLD BRAIN
    if os.path.exists(DB_FOLDER):
        print(f"🧹 Deleting old database at {DB_FOLDER}...")
        shutil.rmtree(DB_FOLDER) # This forces the deletion of the corrupt/old DB
    else:
        print("No old database found (Clean start).")

    # 2. VERIFY DATA
    if not os.path.exists(DATA_FILE):
        print(f"❌ Error: {DATA_FILE} not found! Run fix_data.py first.")
        return

    df = pd.read_csv(DATA_FILE)
    print(f"✅ Loaded {len(df)} rows from {DATA_FILE}")
    
    # Check for bad links
    bad_count = df['url'].str.contains("/solutions/talent-acquisition/").sum()
    if bad_count > 0:
        print(f"⚠️ WARNING: Found {bad_count} generic links in your data. Results might be poor.")
    else:
        print("✨ Data looks clean (Specific URLs detected).")

    # 3. REBUILD BRAIN
    print("🧠 Building new Vector Index...")
    embedding_fn = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
    
    docs = []
    for _, row in df.iterrows():
        content = f"Title: {row['name']}\nCategory: {row['category']}\nDescription: {row['description']}"
        meta = {
            "url": row['url'],
            "name": row['name'],
            "duration": row['duration'],
            "test_type": str(row['test_type']),
            "adaptive_support": str(row.get('adaptive_support', 'Yes')),
            "remote_support": str(row.get('remote_support', 'Yes'))
        }
        docs.append(Document(page_content=content, metadata=meta))

    Chroma.from_documents(docs, embedding_fn, persist_directory=DB_FOLDER)
    print("✅ Success! New database built.")

if __name__ == "__main__":
    clean_and_rebuild()