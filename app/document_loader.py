from langchain_community.document_loaders import (PyPDFLoader,TextLoader)

from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader, TextLoader


def load_document(file_path):
    extension = Path(file_path).suffix.lower()

    if extension == ".pdf":
        loader = PyPDFLoader(file_path)

    elif extension == ".md":
        loader = TextLoader(file_path, encoding="utf-8")

    else:
        raise ValueError(
            "Unsupported file format. Only PDF and Markdown are supported."
        )

    documents = loader.load()
    return documents

# def load_document(file_path):
#     if file_path.endswith(".pdf"):
#         loader = PyPDFLoader(file_path)

#     elif file_path.endswith(".md"):
#         loader = TextLoader(file_path, encoding="utf-8")

#     else:
#         raise ValueError("Unsupported file format. Only PDF and Markdown are supported.")

#     documents = loader.load()

#     return documents
    
    
    