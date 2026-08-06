from dotenv import load_dotenv
import os

print("1. Program Started")

from langchain_nvidia_ai_endpoints import NVIDIAEmbeddings

print("2. Library Imported")

load_dotenv()

print("3. .env Loaded")

print("API Key Loaded:", os.getenv("NVIDIA_API_KEY") is not None)

print("4. Creating Embedding Model...")

embeddings = NVIDIAEmbeddings(
    model="nvidia/nv-embedqa-e5-v5",
    api_key=os.getenv("NVIDIA_API_KEY"),
)

print("5. Embedding Model Created")

print("6. Generating Embedding...")

vector = embeddings.embed_query("What is LangChain?")

print("7. Embedding Generated")

print("Vector Length:", len(vector))
print(vector[:10])