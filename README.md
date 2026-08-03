# LangChain Demo

This project is a simple Python starter for working with LangChain and Google Gemini.

## What is included
- A basic Gemini chat example in [ChatModels/chatmodel.py](ChatModels/chatmodel.py)
- A simple LangChain version check in [test.py](test.py)
- Dependency list in [requirements.txt](requirements.txt)

## Setup
1. Create and activate a virtual environment:
   - Windows PowerShell:
     ```powershell
     python -m venv venv
     .\venv\Scripts\Activate.ps1
     ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Create a `.env` file from `.env.example` and add your Google API key:
   ```env
   GOOGLE_GEMINI_API_KEY=your_api_key_here
   ```
4. Run the sample:
   ```bash
   python ChatModels/chatmodel.py
   ```

## Notes
- Keep your API key in `.env` and do not commit it to Git.
- If you hit quota limits from Google, you may need to wait or use a new key with available quota.
