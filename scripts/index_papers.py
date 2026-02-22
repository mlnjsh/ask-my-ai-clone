"""Index PDF papers into ChromaDB vector store."""
import os
import sys
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from langchain_community.document_loaders import PyMuPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import Chroma
from dotenv import load_dotenv

load_dotenv()

# Config
PAPERS_DIR = "papers"
CHROMA_DIR = "data/chroma_db"
CHUNK_SIZE = 1000
CHUNK_OVERLAP = 200

def index_papers():
    """Load PDFs, chunk them, embed, and store in ChromaDB."""

    print("=" * 60)
    print("  ASK MY AI CLONE — Paper Indexing Pipeline")
    print("=" * 60)

    # 1. Find all PDFs
    pdf_files = [f for f in os.listdir(PAPERS_DIR) if f.endswith(".pdf")]
    if not pdf_files:
        print(f"\n⚠️  No PDF files found in '{PAPERS_DIR}/'")
        print("   Please add your research paper PDFs to this directory.")
        print("   Supported formats: .pdf")
        return

    print(f"\n📄 Found {len(pdf_files)} papers:")
    for f in pdf_files:
        print(f"   • {f}")

    # 2. Load all PDFs
    print("\n📖 Loading papers...")
    all_documents = []
    for pdf_file in pdf_files:
        filepath = os.path.join(PAPERS_DIR, pdf_file)
        try:
            loader = PyMuPDFLoader(filepath)
            docs = loader.load()
            for doc in docs:
                doc.metadata["source"] = pdf_file
            all_documents.extend(docs)
            print(f"   ✅ {pdf_file} — {len(docs)} pages")
        except Exception as e:
            print(f"   ❌ {pdf_file} — Error: {e}")

    print(f"\n   Total pages loaded: {len(all_documents)}")

    # 3. Split into chunks
    print("\n✂️  Chunking documents...")
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP,
        separators=["\n\n", "\n", ". ", " ", ""],
        length_function=len,
    )
    chunks = text_splitter.split_documents(all_documents)
    print(f"   Created {len(chunks)} chunks (size={CHUNK_SIZE}, overlap={CHUNK_OVERLAP})")

    # 4. Create embeddings and store
    print("\n🧠 Generating embeddings...")
    embeddings = OpenAIEmbeddings(model="text-embedding-3-small")

    # Clear existing store
    if os.path.exists(CHROMA_DIR):
        import shutil
        shutil.rmtree(CHROMA_DIR)
        print("   Cleared existing vector store")

    vectorstore = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory=CHROMA_DIR,
    )

    print(f"   ✅ Stored {len(chunks)} vectors in ChromaDB")

    # 5. Test query
    print("\n🧪 Testing with sample query...")
    test_query = "What is persistent homology?"
    results = vectorstore.similarity_search(test_query, k=3)
    print(f"   Query: '{test_query}'")
    for i, doc in enumerate(results):
        print(f"   Result {i+1}: [{doc.metadata['source']}] {doc.page_content[:100]}...")

    print("\n" + "=" * 60)
    print("  ✅ INDEXING COMPLETE!")
    print(f"  Papers: {len(pdf_files)} | Pages: {len(all_documents)} | Chunks: {len(chunks)}")
    print(f"  Vector store: {CHROMA_DIR}")
    print("=" * 60)
    print("\n🚀 Run the chatbot: streamlit run app/main.py\n")


if __name__ == "__main__":
    index_papers()
