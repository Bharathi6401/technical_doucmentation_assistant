from langchain_google_genai import GoogleGenerativeAIEmbeddings
import os
from dotenv import load_dotenv
from app.document_loader import load_document
from app.text_splitter import split_documents

load_dotenv()

def get_embeddings():
    MODEL="gemini-embedding-001"
    embeddings=GoogleGenerativeAIEmbeddings(api_key=os.getenv("GEMINI_API_KEY"),model=MODEL)
    return embeddings

# documents=load_document('data/uploads/sample.md')
# chunks=split_documents(documents)

# texts=[chunk.page_content for chunk in chunks]
# embeddings=get_embeddings()
# vectors=embeddings.embed_documents(texts)


# print("Total chunks:", len(chunks))

# print("Total embeddings:",len(vectors))
# print("Dimension of the first vector:",len(vectors[0]))