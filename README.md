# DocuMind Backend

**An AI-powered document intelligence backend built using FastAPI, LangChain, Google Gemini, PostgreSQL, pgvector, and Retrieval-Augmented Generation (RAG).**

DocuMind is an intelligent document question-answering system that allows users to upload documents, add website URLs, and ask natural-language questions about their content. It retrieves relevant information and generates context-aware answers with source references.

## Features

- **User Authentication:** Secure registration and login using password hashing and JWT authentication.
- **Document Upload:** Upload and process PDF and DOCX documents.
- **Web Ingestion:** Extract and index content from website URLs.
- **Document Processing:** Extract text and split documents into manageable chunks.
- **Vector Embeddings:** Generate semantic embeddings using Google Gemini.
- **Hybrid Retrieval:** Combine BM25 keyword search and pgvector similarity search.
- **Reciprocal Rank Fusion:** Merge keyword and vector search results.
- **AI Question Answering:** Generate contextual answers using Gemini.
- **Source Citations:** Return supporting document references with page or paragraph information.
- **Persistent Chat History:** Store and retrieve previous conversations.
- **User Data Isolation:** Keep documents and conversations associated with individual users.
- **RAG Evaluation:** Evaluate retrieval and answer quality using DeepEval.
- **Observability:** Monitor AI operations using Langfuse.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python 3.14+ | Backend development |
| FastAPI | REST API framework |
| PostgreSQL | Relational database |
| pgvector | Vector storage and similarity search |
| SQLAlchemy | Database ORM |
| Google Gemini | LLM and embeddings |
| LangChain | Document processing and retrieval |
| BM25 | Keyword retrieval |
| Reciprocal Rank Fusion | Hybrid result fusion |
| DeepEval | RAG evaluation |
| Groq | Evaluation LLM judge |
| JWT | Authentication |
| Langfuse | AI observability |
| uv | Dependency management |

## Architecture

DocuMind follows a Retrieval-Augmented Generation architecture.

```text
              Document Upload
                    |
                    v
             PDF / DOCX / URL
                    |
                    v
              Text Extraction
                    |
                    v
                Chunking
                    |
                    v
             Gemini Embeddings
                    |
                    v
            PostgreSQL + pgvector
                    |
                    |
               User Query
                    |
                    v
             Hybrid Retrieval
                    |
             +------+------+
             |             |
             v             v
          BM25 Search   Vector Search
             |             |
             +------+------+
                    |
                    v
       Reciprocal Rank Fusion (RRF)
                    |
                    v
           Relevant Documents
                    |
                    v
              Gemini LLM
                    |
                    v
          Answer + Source Citations
```

## Project Structure

```text
documind-backend/
│
├── api/
│   ├── routes_auth.py
│   ├── routes_chat.py
│   ├── routes_documents.py
│   ├── chat_service.py
│   ├── ingest_service.py
│   ├── security.py
│   ├── schemas.py
│   └── schemas_chat.py
│
├── database/
│   ├── connection.py
│   ├── session.py
│   ├── models.py
│   ├── crud.py
│   ├── chunk_store.py
│   └── init_db.py
│
├── u1/
│   ├── pdf_loader.py
│   ├── docx_loader.py
│   ├── web_loader.py
│   ├── ingestion_pipeline.py
│   └── hybrid_search.py
│
├── .deepeval/
│   ├── judge.py
│   ├── run_eval.py
│   ├── questions.json
│   └── thresholds.json
│
├── eval/
├── test/
│
├── main.py
├── pyproject.toml
├── uv.lock
├── .env.example
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Mehak-chaudary07/documind-backend.git

cd documind-backend
```

### 2. Install prerequisites

- Python 3.14+
- PostgreSQL
- pgvector PostgreSQL extension
- uv package manager

Install uv:

```bash
pip install uv
```

### 3. Install dependencies

```bash
uv sync
```

### 4. Configure environment variables

Create your local environment file:

```powershell
Copy-Item .env.example .env
```

Configure the following variables in `.env`:

```env
# Google Gemini
GOOGLE_API_KEY=your_google_api_key

# PostgreSQL
PGUSER=your_database_username
PGPASSWORD=your_database_password
PGHOST=your_database_host
PGPORT=5432
PGDATABASE=your_database_name

# Authentication
JWT_SECRET=your_secure_random_secret
TOKEN_MINUTES=60

# DeepEval
GROQ_API_KEY=your_groq_api_key
JUDGE_MODEL=openai/gpt-oss-120b
DEEPEVAL_TELEMETRY_OPT_OUT=YES

# Langfuse
LANGFUSE_SECRET_KEY=your_langfuse_secret
LANGFUSE_PUBLIC_KEY=your_langfuse_public_key
LANGFUSE_BASE_URL=https://cloud.langfuse.com
```

Never upload your actual `.env` file or API keys to GitHub.

### 5. Initialize the database

Configure PostgreSQL and ensure the pgvector extension is available.

Run:

```bash
uv run python -m database.init_db
```

This initializes the database extension and creates the required tables.

### 6. Run the backend

```bash
uv run uvicorn main:app --reload
```

Backend URL:

```text
http://127.0.0.1:8000
```

### 7. API Documentation

FastAPI provides interactive API documentation.

- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc
- Health Check: http://127.0.0.1:8000/health

## API Endpoints

### Authentication

| Method | Endpoint | Description |
|---|---|---|
| POST | `/auth/register` | Register a new user |
| POST | `/auth/login` | Login and receive JWT |
| GET | `/auth/me` | Get authenticated user details |

### Documents

| Method | Endpoint | Description |
|---|---|---|
| GET | `/documents` | Retrieve uploaded documents |
| POST | `/documents/upload` | Upload PDF or DOCX |
| POST | `/documents/url` | Ingest website content |
| DELETE | `/documents/{document_id}` | Delete a document |

### Chat and Conversations

| Method | Endpoint | Description |
|---|---|---|
| POST | `/chat` | Ask questions about documents |
| POST | `/conversations/exchange` | Save question-answer exchange |
| GET | `/conversations` | Retrieve conversation history |
| GET | `/conversations/{conversation_id}` | Retrieve conversation messages |
| DELETE | `/conversations/{conversation_id}` | Delete a conversation |

Protected endpoints require valid JWT authentication.

## Retrieval Modes

DocuMind supports three retrieval modes:

| Mode | Description |
|---|---|
| Keyword | Retrieves content using BM25 |
| Vector | Retrieves semantically similar content using embeddings |
| Hybrid | Combines keyword and vector retrieval using Reciprocal Rank Fusion |

The default retrieval mode is `hybrid`.

## RAG Evaluation with DeepEval

DocuMind includes a RAG evaluation workflow using DeepEval.

Implemented metrics:

| Metric | Purpose |
|---|---|
| Answer Relevancy | Measures whether answers address the questions |
| Faithfulness | Checks whether answers are supported by retrieved context |
| Contextual Precision | Evaluates the relevance of retrieved context |
| Contextual Recall | Measures how much relevant information was retrieved |

Groq is used as the evaluation LLM judge.

Configure the evaluation variables in `.env`:

```env
EVAL_EMAIL=your_registered_email
EVAL_DOCUMENT=your_uploaded_document_name
```

Run all evaluation metrics:

```bash
uv run python .deepeval/run_eval.py
```

Run an individual metric:

```bash
uv run python .deepeval/run_eval.py faithfulness
```

Other supported metrics:

- `answer_relevancy`
- `faithfulness`
- `contextual_precision`
- `contextual_recall`

## Testing

Run tests using:

```bash
uv run pytest
```

## Security

- Passwords are hashed before storage.
- JWT authentication protects private endpoints.
- User-specific document and conversation access is enforced.
- Uploaded files have a 10 MB size limit.
- PDF and DOCX uploads are supported.
- URL ingestion includes checks against private and local network addresses.
- API keys and database credentials are stored in environment variables.

## Future Improvements

- Advanced retrieval and reranking.
- Improved conversational context handling.
- Streaming AI responses.
- Expanded RAG evaluation.
- Improved retrieval performance and scalability.

---

**DocuMind Backend — Turning documents into intelligent, searchable knowledge.**