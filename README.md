# 🚀 LangChain Demo

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white)](https://www.python.org/)
[![LangChain](https://img.shields.io/badge/LangChain-🦜🔗-1C3C3C)](https://www.langchain.com/)
[![NVIDIA NIM](https://img.shields.io/badge/NVIDIA-NIM-76B900?logo=nvidia&logoColor=white)](https://build.nvidia.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Status](https://img.shields.io/badge/status-in%20progress-orange)]()

A hands-on learning repository documenting the journey from **LangChain fundamentals** to building production-ready **Retrieval-Augmented Generation (RAG)** applications and **AI Agents**, using **NVIDIA NIM**, **LangChain**, and **Python**.

Every concept lives in its own small, self-contained script — no giant framework, no black-box templates — so each piece is easy to read, run, and learn from independently.

---

## 📑 Table of Contents

- [Learning Roadmap](#-learning-roadmap)
- [Project Structure](#-project-structure)
- [Technologies Used](#-technologies-used)
- [Getting Started](#-getting-started)
- [Environment Variables](#-environment-variables)
- [Running the Examples](#-running-the-examples)
- [Learning Progress](#-learning-progress)
- [Goal](#-goal)
- [Contributing](#-contributing)
- [Author](#-author)

---

## 🗺 Learning Roadmap

### ✅ Completed
- Chat Models
- NVIDIA LLM Integration
- Environment Setup
- PDF Document Loading
- Embedding Models
- Recursive Text Splitting
- Document Chunking

### 🚧 In Progress
- Vector Stores (FAISS)
- Similarity Search
- Retrievers
- RAG Pipeline

### 🔜 Upcoming
- Prompt Templates
- Chains
- Output Parsers
- Memory
- Tools & Agents
- Multi-Agent Systems
- LangGraph
- Conversational RAG
- Production AI Applications

---

## 📂 Project Structure

```text
LangChain-demo/
│
├── ChatModels/
│   ├── chatmodel.py            # Basic chat model example
│   └── chatmodel_nvidia.py     # Chat model via NVIDIA NIM
│
├── Embeddings/
│   ├── embedding_demo.py       # Generating embeddings
│   ├── pdf_loader_demo.py      # Loading PDF documents
│   ├── text_splitter_demo.py   # Recursive text splitting
│   └── chunk_embedding_demo.py # Embedding document chunks
│
├── Documents/
│   └── sample.pdf              # Sample PDF used across demos
│
├── llm.demo.py                 # Standalone LLM demo script
├── test.py                     # LangChain / environment sanity check
├── requirements.txt            # Project dependencies
├── .env.example                # Template for environment variables
├── .gitignore
├── LICENSE
└── README.md
```

---

## 🛠 Technologies Used

| Category        | Tools |
|------------------|-------|
| Language         | Python |
| Framework        | LangChain, LangChain Core |
| LLM Provider     | NVIDIA NIM |
| Vector Store     | FAISS |
| Document Loading | PyPDF |
| Data Handling    | NumPy, Scikit-Learn |
| Editor           | VS Code |

---

## ⚙ Getting Started

### 1. Clone the repository
```bash
git clone https://github.com/yeskumar9100/LangChain-demo.git
cd LangChain-demo
```

### 2. Create a virtual environment

**Windows**
```bash
python -m venv venv
venv\Scripts\activate
```

**Linux / macOS**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Copy `.env.example` to `.env` in the project root and fill in your API key:

```env
NVIDIA_API_KEY=your_nvidia_api_key
```

> ⚠️ Never commit your `.env` file. It's already excluded via `.gitignore`.

---

## ▶ Running the Examples

| Example | Command |
|---|---|
| Chat Model (NVIDIA NIM) | `python ChatModels/chatmodel_nvidia.py` |
| Generate Embeddings | `python Embeddings/embedding_demo.py` |
| Load a PDF | `python Embeddings/pdf_loader_demo.py` |
| Split PDF into Chunks | `python Embeddings/text_splitter_demo.py` |
| Embed Document Chunks | `python Embeddings/chunk_embedding_demo.py` |

---

## 📖 Learning Progress

| Module            | Status |
|-------------------|:------:|
| Chat Models        | ✅ |
| Embeddings         | ✅ |
| PDF Loader         | ✅ |
| Text Splitter      | ✅ |
| Chunk Embeddings   | ✅ |
| FAISS Vector Store | 🚧 |
| Retrievers         | ⏳ |
| RAG Pipeline       | ⏳ |
| Agents             | ⏳ |
| LangGraph          | ⏳ |

---

## 🎯 Goal

The objective of this repository is to learn LangChain from first principles by building each component step by step, rather than relying on large frameworks or boilerplate templates.

By the end, it will cover:

- 🔍 Retrieval-Augmented Generation (RAG)
- 🤖 AI Agents
- 🧩 Multi-Agent Systems
- 🕸 LangGraph Workflows
- 🚀 Production-ready AI Applications

---

## 🤝 Contributing

Suggestions and improvements are welcome. Feel free to fork the repository and open a pull request.

---

## 👨‍💻 Author

**P Yes Kumar**

[![GitHub](https://img.shields.io/badge/GitHub-yeskumar9100-181717?logo=github&logoColor=white)](https://github.com/yeskumar9100)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-P%20Yes%20Kumar-0A66C2?logo=linkedin&logoColor=white)](https://linkedin.com/in/p-yes-kumar-a335312a2)

---

⭐ If you find this repository useful, consider giving it a star — it helps others discover it too.
