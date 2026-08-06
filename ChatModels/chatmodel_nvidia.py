from dotenv import load_dotenv
import os

from langchain_nvidia_ai_endpoints import ChatNVIDIA
from langchain_core.messages import HumanMessage

load_dotenv()

print("API Key Loaded:", os.getenv("NVIDIA_API_KEY") is not None)

llm = ChatNVIDIA(
    model="meta/llama-3.1-8b-instruct",
    api_key=os.getenv("NVIDIA_API_KEY"),
)

print("Sending request...")

response = llm.invoke([
    HumanMessage(content="what is langchain")
])

print("Response:")
print(response.content)