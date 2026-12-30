# Technical Documentation Assistant

An AI-powered Technical Documentation Assistant that allows users to upload PDF and Markdown documents and ask questions about their content.

The application uses Retrieval-Augmented Generation (RAG) to retrieve relevant document information and generate context-aware answers using an LLM.

## Architecture

The application follows a Retrieval-Augmented Generation (RAG) architecture.

1. User uploads PDF or Markdown documents.
2. FastAPI receives and validates the files.
3. LangChain loads and splits documents into chunks.
4. Gemini generates embeddings.
5. ChromaDB stores document embeddings and metadata.
6. User submits a question through the `/ask` endpoint.
7. LangGraph manages the retrieval and answer-generation workflow.
8. Groq generates an answer using retrieved document context.
9. API returns the answer with source references.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Programming language |
| FastAPI | Backend API development |
| LangChain | Document processing and RAG |
| LangGraph | Workflow orchestration |
| Gemini | Text embeddings |
| ChromaDB | Vector database |
| Groq | LLM response generation |
| Pydantic | Request validation |
| Uvicorn | ASGI server |

## API Endpoints

### 1. Upload Document

**Endpoint:** `POST /upload`

Uploads and processes PDF or Markdown documents.

**Supported formats:**
- PDF
- Markdown (.md)

**Response:**
```json
{
  "message": "Document uploaded and processed successfully",
  "filename": "example.md",
  "total_chunks": 7,
  "chunk_ids": ["<chunk-id>"]
}
```

### 2. Ask Question

**Endpoint:** `POST /ask`

Accepts a question and generates an answer using retrieved document context.

**Request:**
```json
{
  "question": "What is ChromaDB?"
}
```

**Response:**
```json
{
  "question": "What is ChromaDB?",
  "answer": "ChromaDB is a vector database...",
  "sources": [
    {
      "source": "example.md"
    }
  ]
}
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Bharathi6401/technical_doucmentation_assistant.git

cd technical_doucmentation_assistant
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

### 3. Activate the Environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create a `.env` file in the project root.

Add your API keys:

```env
GEMINI_API_KEY=your_gemini_api_key
GROQ_API_KEY=your_groq_api_key
```

Never upload your actual API keys to GitHub.

### 6. Run the Application

```bash
uvicorn app.main:app --reload
```

### 7. Open API Documentation

Visit:

http://127.0.0.1:8000/docs



## Features

- Upload PDF and Markdown documents.
- Automatically extract and split document content.
- Generate text embeddings using Gemini.
- Store document vectors in persistent ChromaDB.
- Retrieve relevant document chunks using similarity search.
- Generate context-aware answers using Groq.
- Manage the RAG workflow using LangGraph.
- Provide source references with PDF page numbers.
- Validate user questions and uploaded files.
- Handle invalid files and processing errors.
- Expose APIs through FastAPI and Swagger UI.


## Testing

The following scenarios were tested successfully:

- Successful PDF and Markdown uploads.
- Question answering using uploaded documents.
- Unknown questions with fallback responses.
- Empty question validation.
- Whitespace-only question validation.
- Empty file rejection.
- Unsupported file format rejection.
- Corrupted PDF error handling.
- Source filename and PDF page number retrieval.
- ChromaDB persistence after application restart.