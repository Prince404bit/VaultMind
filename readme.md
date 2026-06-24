<div align="center">

# 🧠 VaultMind

### Private AI Assistant — 100% Offline, Zero Cloud, Your Data Stays Yours

[![Python](https://img.shields.io/badge/Python-3.12-3776AB?style=flat-square&logo=python&logoColor=white)](https://python.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.111-009688?style=flat-square&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com)
[![Ollama](https://img.shields.io/badge/Ollama-LLaMA3-black?style=flat-square&logo=ollama&logoColor=white)](https://ollama.com)
[![ChromaDB](https://img.shields.io/badge/ChromaDB-Vector_DB-FF6B35?style=flat-square)](https://trychroma.com)
[![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)](LICENSE)
[![Offline](https://img.shields.io/badge/Internet-Not_Required-success?style=flat-square)]()

<br/>

> Upload your documents. Ask questions. Get answers grounded in your files.
> No API keys. No subscriptions. No data leaving your machine. Ever.

<br/>

![VaultMind Banner](https://img.shields.io/badge/VaultMind-Private_AI_%7C_Your_Documents_%7C_Your_Control-6366f1?style=for-the-badge)

</div>

---

## ✨ What is VaultMind?

VaultMind is a **fully offline RAG (Retrieval Augmented Generation)** system that lets you chat with your own documents using a local LLM — with zero internet dependency.

| Feature | Description |
|---|---|
| 🔒 100% Offline | Runs entirely on your machine — no OpenAI, no Google, no cloud |
| 📄 Document Support | Upload PDF, TXT, DOCX files |
| 🧠 Local LLM | Powered by Ollama (LLaMA3, Phi3, Mistral — your choice) |
| 🔍 Semantic Search | Finds relevant content using vector similarity (ChromaDB) |
| ✅ Hallucination Detection | Verifies every answer against your documents |
| 🎯 Confidence Scoring | Tells you how confident the AI is about its answer |
| 🛡️ Privacy Shield | Detects and redacts PII, blocks prompt injection attacks |
| 📚 Source Citations | Every answer shows exactly which file and page it came from |
| ⚡ Streaming | Word-by-word response streaming like ChatGPT |
| 🔄 Versioning | Re-upload a document and it auto-updates |

---

## 🏗️ Architecture

```
User Question
      ↓
Injection Guard ──── blocks jailbreak attempts
      ↓
Embedding Model ──── converts question to vector
      ↓
ChromaDB ──────────── finds top 5 similar chunks
      ↓
Prompt Builder ──── context + question + instructions
      ↓
Ollama LLM ─────── generates answer locally
      ↓
Verifier ──────────── Verified / Partial / Unverified
      ↓
Confidence Score ── 0.0 to 1.0
      ↓
Privacy Filter ──── redacts PII, blocks policy violations
      ↓
Citations ──────────── filename + page number
      ↓
Response to User
```

---

## 🚀 Quick Start

### Prerequisites
- Python 3.10+
- [Ollama](https://ollama.com/download) installed

### 1. Clone the repository
```bash
git clone https://github.com/Prince404bit/vaultmind.git
cd vaultmind
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Pull the AI model
```bash
ollama pull llama3
```

### 4. Start the backend
```bash
python main.py
```

### 5. Start the frontend
```bash
python serve_frontend.py
```

### 6. Open in browser

| Page | URL |
|---|---|
| 💬 Chat | http://localhost:3001/chat_ui/index.html |
| 📄 Upload | http://localhost:3001/upload_ui/upload.html |
| 📚 Sources | http://localhost:3001/source_viewer/sources.html |

> Keep both terminals running — one for backend, one for frontend.

---

## 📡 API Reference

All requests require header: `X-API-Key: local-dev-key-001`

Interactive docs at: **http://127.0.0.1:8000/docs**

| Endpoint | Method | Role | Description |
|---|---|---|---|
| `/health` | GET | public | Server status |
| `/documents/upload` | POST | user | Upload a file |
| `/documents/` | GET | user | List all documents |
| `/documents/{id}` | DELETE | admin | Delete a document |
| `/chat/query` | POST | user | Ask a question |
| `/stream/query` | POST | user | Streaming response |
| `/chat/history` | GET | user | Chat history |
| `/sources/{id}` | GET | user | View document chunks |

### API Keys
| Key | Role | Permissions |
|---|---|---|
| `local-dev-key-001` | admin | All endpoints including delete |
| `local-dev-key-002` | user | Upload, query, read only |

---

## ⚙️ Configuration

Edit `configs/settings.yaml` to customize:

```yaml
llm:
  model_name: "llama3"     # swap to phi3 for faster responses
  max_tokens: 512          # lower = faster
  temperature: 0.1         # lower = more factual

retrieval:
  top_k: 5                 # number of chunks to retrieve
  similarity_threshold: -1.0

chunking:
  chunk_size: 500          # words per chunk
  chunk_overlap: 50        # overlap between chunks
```

### Faster Responses
Switch to a smaller model:
```bash
ollama pull phi3
```
Then change `model_name: "phi3"` in `settings.yaml`.

---

## 🐳 Docker (Production)

```bash
docker-compose up --build
```

Pull the model inside Docker:
```bash
docker exec privacygpt_ollama ollama pull llama3
```

Access:
- Backend API: http://localhost:8000
- Frontend: run `python serve_frontend.py` → http://localhost:3001

---

## 🧪 Tests

```bash
python tests/run_tests.py
```

| Test File | Covers |
|---|---|
| `test_chunker.py` | Text splitting + chunk IDs |
| `test_privacy.py` | PII detection + redaction |
| `test_confidence.py` | Confidence score formula |
| `test_document_service.py` | File validation |
| `test_prompt.py` | Context + prompt building |
| `test_validators.py` | Request validation |
| `test_cache.py` | Embedding cache (memory + disk) |
| `test_security.py` | Prompt injection detection |
| `test_integration_ingestion.py` | Upload → chunk → DB |
| `test_integration_retrieval.py` | Retrieval → prompt pipeline |
| `test_integration_privacy.py` | Full privacy pipeline |
| `test_security_advanced.py` | Auth, PII, policy violations |

---

## 📁 Project Structure

```
vaultmind/
├── backend/
│   ├── api/              → FastAPI endpoints + auth + rate limiter + streaming
│   ├── ingestion/        → PDF/TXT/DOCX extraction + chunking
│   ├── embeddings/       → Vector generation + embedding cache
│   ├── retrieval/        → Semantic search + context + prompt builder
│   ├── llm/              → Ollama LLM engine + model registry
│   ├── verification/     → Hallucination detection
│   ├── privacy/          → PII detector + injection guard + response filter
│   ├── scoring/          → Confidence scoring engine
│   └── services/         → Document service + citation service + versioning
│
├── database/
│   ├── models.py         → SQLite table definitions
│   ├── database.py       → DB connection + session management
│   ├── vector_store.py   → ChromaDB operations
│   └── init_db.py        → Table creator
│
├── frontend/
│   ├── chat_ui/          → VaultMind chat interface
│   ├── upload_ui/        → Document upload + management
│   └── source_viewer/    → Document chunk browser
│
├── tests/                → 12 test files
├── configs/              → settings.yaml + settings.prod.yaml
├── main.py               → App entry point
├── serve_frontend.py     → Frontend server
└── docker-compose.yml    → Production Docker setup
```

---

## 🛡️ Security Features

- **API Key Authentication** — every request validated
- **Role-based Authorization** — admin vs user roles
- **Rate Limiting** — 30 requests/minute per key
- **Prompt Injection Guard** — 13 attack patterns detected
- **PII Detection** — Email, Phone, Aadhaar, PAN, Credit Card, API Keys, Passwords
- **Policy Engine** — blocks system prompt leaks, raw embedding exposure
- **Response Filtering** — PII redacted before sending to user

---

## 🐛 Known Issues & Fixes

| Issue | Fix |
|---|---|
| `np.float_` error | `pip install chromadb==0.4.15` |
| `no such column: version` | Delete `database/metadata_db/privacygpt.db` and restart |
| CORS error opening HTML directly | Use `python serve_frontend.py` |
| Slow responses | Reduce `max_tokens` in `settings.yaml` or switch to `phi3` model |
| Port already in use | Change `PORT` in `serve_frontend.py` |
| Ollama not found | Make sure Ollama is installed and running (`ollama serve`) |

---

## 🔮 Roadmap

- [ ] Multi-user support with login system
- [ ] Support for more file types (CSV, PPTX, HTML)
- [ ] Web scraping — index websites directly
- [ ] Chat session management
- [ ] Export chat history as PDF
- [ ] Mobile-responsive UI

---

## 📜 License

MIT License — free to use, modify, and distribute.

---

<div align="center">

**VaultMind — Private AI. Your Documents. Your Control.**

*Built with ❤️ using FastAPI · Ollama · ChromaDB · Sentence Transformers*

</div>
