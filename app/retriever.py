from langchain_chroma import Chroma
from app.embeddings import get_embeddings
from app.document_loader import load_document
from app.text_splitter import split_documents

# chroma_client=chromadb.PersistentClient(path="./chroma_db")
# collection=chroma_client.get_collection(name="technical documentation")


def get_vector_store():
    embeddings=get_embeddings()
    vector_store=Chroma(
       embedding_function=embeddings,
       collection_name="technical_documentation",
       persist_directory="./vector_store"
       
   )
    return vector_store
    
    
def add_documents_to_store(chunks):
    vector_store=get_vector_store()
    chunk_ids=vector_store.add_documents(documents=chunks)
    return chunk_ids


def retrieve_documents(query):
    vector_store=get_vector_store()
    results=vector_store.similarity_search(query,k=3)
    return results
    
if __name__=="__main__":
    query="What is python"
    retrieve_doc=retrieve_documents(query)
    for id,doc in  enumerate(retrieve_doc):
        print(f"Document {id}:")
        print("Content:", doc.page_content)
        print("Metadata:", doc.metadata)
        
    
    
# documents=load_document('data/uploads/sample.md')
# chunks=split_documents(documents)
# print(add_documents_to_store(chunks))
