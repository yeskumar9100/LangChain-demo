from dotenv import load_dotenv
import os

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_nvidia_ai_endpoints import NVIDIAEmbeddings

load_dotenv()

print("Loading PDF...")

loader = PyPDFLoader("Documents/Yes_Kumar_SDE_Resume.pdf")
documents = loader.load()

print("Splitting PDF...")

splitter = RecursiveCharacterTextSplitter(
    chunk_size=300,
    chunk_overlap=50
)

chunks = splitter.split_documents(documents)

print("Total Chunks:", len(chunks))

print("\nLoading Embedding Model...")

embedding_model = NVIDIAEmbeddings(
    model="nvidia/nv-embedqa-e5-v5",
    api_key=os.getenv("NVIDIA_API_KEY")
)

print("Creating embeddings...")

vectors = embedding_model.embed_documents(
    [chunk.page_content for chunk in chunks]
)

print("\nTotal Embeddings:", len(vectors))

print("Dimension:", len(vectors[0]))

print("\nFirst 10 values of First Vector")

print(vectors[0][:10])