from fastapi import FastAPI, UploadFile, File, HTTPException
from pathlib import Path
from uuid import uuid4
from app.document_loader import load_document
from app.text_splitter import split_documents
from app.retriever import add_documents_to_store
from pydantic import BaseModel, Field, field_validator
from app.graph import app as rag_graph
app = FastAPI(
    title="Technical Documentation Assistant",
    description="API for document-based question answering",
    version="1.0.0"
)

class AskRequest(BaseModel):
    question: str = Field(..., min_length=1)
    @field_validator("question")
    @classmethod
    def validate_question(cls,value):
        if not value.strip():
            raise ValueError("Question cannot be empty or ontains only space")
        return value.strip()

UPLOAD_DIR = Path("data/uploads")
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

@app.post("/upload")
async def upload_document(file: UploadFile = File(...)):
    if not file.filename:
        raise HTTPException(status_code=400, detail="Filename is required")
    
    file_extension = Path(file.filename).suffix.lower()
    
    if file_extension not in [".pdf", ".md"]:
         raise HTTPException(
                status_code=400,
                detail="Only PDF and Markdown files are supported."
            )
    file_content = await file.read()
    if not file_content:
        raise HTTPException(
        status_code=400,
        detail="Uploaded file is empty."
    )

    safe_filename = Path(file.filename).name
    saved_filename = f"{uuid4().hex}_{safe_filename}"

    file_path = UPLOAD_DIR / saved_filename
    
    try:
        file_path.write_bytes(file_content)
        documents = load_document(str(file_path))
        chunks = split_documents(documents)
        chunk_ids = add_documents_to_store(chunks)
    except Exception as exc:
            raise HTTPException(
        status_code=500,
        detail="Failed to process uploaded document. Please try again."
    ) from exc
    
    
    return {
    "message": "Document uploaded and processed successfully",
    "filename": saved_filename,
    "total_chunks": len(chunks),
    "chunk_ids": chunk_ids
}    
    
@app.post("/ask")
def ask_question(request: AskRequest):
    try:
        result=rag_graph.invoke({"question":request.question})
    except Exception as exc:
        raise HTTPException(
            status_code=500,
            detail="Failed to generate answer. Please try again."
        ) from exc
        
    return {
    "question": request.question,
    "answer": result["answer"],
    "sources": result["sources"]
}