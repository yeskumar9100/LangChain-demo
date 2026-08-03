from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
import os
from pathlib import Path

project_root = Path(__file__).resolve().parents[1]
dotenv_path = project_root / ".env"
load_dotenv(dotenv_path=dotenv_path)

api_key = os.getenv("GOOGLE_GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY")
if not api_key:
    raise ValueError("Please set GOOGLE_GEMINI_API_KEY or GOOGLE_API_KEY in your environment or .env file.")

chat_model = ChatGoogleGenerativeAI(
    model="gemini-2.0-flash",
    google_api_key=api_key,
)

try:
    response = chat_model.invoke("Hello, how are you?")
    print(response.content)
except Exception as e:
    print(f"Gemini request failed: {e}")