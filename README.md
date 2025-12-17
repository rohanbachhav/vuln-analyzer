# 🛡️ Mini AI-Based Vulnerability Analysis System

## Project Overview

This project is a **mini AI-based vulnerability analysis system** that detects and reports security issues in code, scan outputs, or dependency lists. It leverages:

- **Vector embeddings** for semantic search of vulnerability data
- **Pinecone** as the vector database
- **Local Meta LLaMA GGUF model** for reasoning and generating structured vulnerability reports

The system produces JSON reports including:
- Identified vulnerability
- Severity
- Description and impact
- Recommended remediation steps

## Architecture

```
User Input (code / scan / dependencies)
        ↓
Embedding Model
        ↓
Pinecone Vector Database
        ↓
Retrieve Relevant Vulnerability Context
        ↓
Local LLaMA GGUF Model
        ↓
Structured Vulnerability Report (JSON)
```

## Features

- Detects SQL Injection, XSS, Command Injection, Insecure Dependencies, and Open Ports / Misconfigurations
- Generates structured JSON reports
- Fully local inference using LLaMA GGUF
- Semantic vector search using Pinecone

Example JSON output:
```json
{
  "vulnerability": "SQL Injection",
  "severity": "High",
  "description": "User input is concatenated directly into an SQL query.",
  "impact": "Attackers can manipulate database queries.",
  "remediation": [
    "Use prepared statements",
    "Validate input",
    "Apply least privilege"
  ]
}
```

## Setup Instructions (Windows)

### 1️⃣ Clone or Download Project

Place all files in a folder, e.g., `D:\vuln-analyzer`:
```
app.py
create_index.py
embed_data.py
requirements.txt
models\llama-2-7b-chat.Q4_K_M.gguf
data\
.env
```

### 2️⃣ Set Up Virtual Environment

```powershell
python -m venv venv
venv\Scripts\Activate.ps1
```
If blocked:
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
venv\Scripts\Activate.ps1
```

### 3️⃣ Install Dependencies

```powershell
pip install -r requirements.txt
```

### 4️⃣ Configure Pinecone API Key

Create `.env` in project root:
```
PINECONE_API_KEY=your_real_key_here
```
Ensure `app.py` loads it:
```python
from dotenv import load_dotenv
load_dotenv()
```

### 5️⃣ Create Pinecone Index (Once)

```powershell
python create_index.py
```
Expected output: `✅ Pinecone index created successfully`
Wait ~30 seconds for initialization.

### 6️⃣ Upload Vulnerability Data

```powershell
python embed_data.py
```
Expected output: `✅ Vulnerability data indexed`

### 7️⃣ Run the Main Application

```powershell
python app.py
```
Provide input when prompted (e.g., vulnerable code snippet). The system will return a structured JSON vulnerability report.

## Notes / Tips

- **Hardware:** AMD Ryzen 5 3500 + 8 GB RAM (CPU only)
- Use `llama-2-7b-chat.Q4_K_M.gguf` for stability
- First inference may take 30–60 seconds on CPU
- Adjust `max_tokens` (100–200) and `n_ctx` (512–768) for faster execution

## Project Structure

```
vuln-analyzer/
├── README.md
├── requirements.txt
├── app.py
├── create_index.py
├── embed_data.py
├── data/                # vulnerability documents (OWASP, CVEs)
├── models/              # local LLaMA GGUF model
│   └── llama-2-7b-chat.Q4_K_M.gguf
└── .env                 # Pinecone API key
```

## Optional Features

- FastAPI or CLI interface
- Severity scoring
- Markdown/HTML report generation
- Cached embeddings for faster queries

## References

- [Pinecone Documentation](https://docs.pinecone.io)
- [Meta LLaMA GGUF Models](https://huggingface.co/TheBloke)
- [llama-cpp-python](https://github.com/abetlen/llama-cpp-python)
- [OWASP Top 10](https://owasp.org/Top10/)

