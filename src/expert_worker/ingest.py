import os
import glob
from pathlib import Path
from langchain_community.document_loaders import DirectoryLoader, TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_chroma import Chroma
from langchain_openai import OpenAIEmbeddings
import frontmatter


from dotenv import load_dotenv

load_dotenv(override=True)

MODEL = "gpt-6-luna"

BASE_DIR = Path(__file__).resolve().parent

KNOWLEDGE_BASE_PATH = str(BASE_DIR / "knowledge-base")

DB_NAME = str(BASE_DIR.parent.parent / "vectordb")

#embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
embeddings = OpenAIEmbeddings(model="text-embedding-3-large")

def fetch_documents():
    """Fetch documents from the knowledge base directory."""
    loader = DirectoryLoader(KNOWLEDGE_BASE_PATH, glob="**/*.md", loader_cls=TextLoader, loader_kwargs={"encoding": "utf-8"})
    documents = loader.load()
    for doc in documents:
        parsed = frontmatter.loads(doc.page_content)

        file_path = doc.metadata["source"]

        doc.page_content = parsed.content

        doc.metadata.update(parsed.metadata)

        doc.metadata["file_path"] = file_path
        doc.metadata["filename"] = Path(file_path).name
        doc.metadata["doc_type"] = parsed.metadata.get(
            "category", "unknown"
        )
    return documents

def create_chunks(documents):
    """Create chunks of documents for processing."""
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000,
                                                   chunk_overlap=200)
    chunks = text_splitter.split_documents(documents)
    return chunks

def create_embeddings(chunks):
    """Create embeddings for the document chunks."""

    # Check if the vector store already exists, if it does, delete it and if not, create it
    if os.path.exists(DB_NAME):
        Chroma(persist_directory=DB_NAME, embedding_function=embeddings).delete_collection()

    vectorstore = Chroma.from_documents(chunks, embeddings, persist_directory=DB_NAME)
    collection = vectorstore._collection
    count = collection.count()

    sample_embedding = collection.get(limit=1, include=["embeddings"])["embeddings"][0]
    embedding_dim = len(sample_embedding)

    print(f"Created {count} vectors with dimension {embedding_dim} in the vector store.")
    return vectorstore

if __name__ == "__main__":
    documents = fetch_documents()
    chunks = create_chunks(documents)
    create_embeddings(chunks)
    print("Ingestion completed successfully.")