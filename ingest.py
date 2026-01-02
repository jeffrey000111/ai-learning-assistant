import os
import shutil
from git import Repo
from langchain_community.document_loaders import DirectoryLoader, TextLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import Chroma

# Configuration
REPO_URL = "https://github.com/mikeroyal/Machine-Learning-Guide.git"
DATA_DIR = "./data/guide_repo"
DB_DIR = "./chroma_db"

def ingest_data():
    print("🚀 Starting Ingestion Process...")

    # 1. Clone Repo
    if os.path.exists(DATA_DIR):
        print(f"Removing existing data at {DATA_DIR}...")
        shutil.rmtree(DATA_DIR)
    
    print(f"📥 Cloning {REPO_URL}...")
    Repo.clone_from(REPO_URL, DATA_DIR)

    # 2. Load Documents
    print("📂 Loading Markdown files...")
    # We use TextLoader to avoid complex dependencies, treating markdown as plain text
    loader = DirectoryLoader(DATA_DIR, glob="**/*.md", loader_cls=TextLoader, show_progress=True)
    docs = loader.load()
    print(f"✅ Loaded {len(docs)} documents.")

    # 3. Split Text
    print("✂️ Splitting text into chunks...")
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
        length_function=len,
    )
    chunks = text_splitter.split_documents(docs)
    print(f"✅ Created {len(chunks)} chunks.")

    # 4. Create Vector Store
    print("💾 Creating Vector Store...")
    if "OPENAI_API_KEY" not in os.environ:
        print("❌ ERROR: OPENAI_API_KEY not found in environment variables.")
        print("Please set it using: export OPENAI_API_KEY='sk-...'")
        return

    try:
        embeddings = OpenAIEmbeddings()
        # Chroma automatically persists by default in recent versions if persist_directory is set
        vectorstore = Chroma.from_documents(
            documents=chunks, 
            embedding=embeddings, 
            persist_directory=DB_DIR
        )
        print(f"🎉 Success! Vector store created at {DB_DIR}")
    except Exception as e:
        print(f"❌ Error creating vector store: {e}")

if __name__ == "__main__":
    ingest_data()
