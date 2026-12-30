from app.retriever import retrieve_documents
from app.llm import get_llm
from typing import TypedDict
from langgraph.graph import StateGraph, START, END

class GraphState(TypedDict):
    question: str
    documents: list
    answer: str
    sources: list
    
def retrieve_node(state: GraphState):
    question=state.get("question")
    documents = retrieve_documents(question)
    return {"documents": documents}


def answer_node(state: GraphState):
    question=state.get("question")
    documents=state.get("documents")
    sources=[]
    seen_sources=set()
    for doc in documents:
        source=doc.metadata.get("source")
        page=doc.metadata.get("page")
        if page is not None:
            page += 1
        source_key = (source, page)
        if source_key not in seen_sources:
            seen_sources.add(source_key)
            source_info = {"source": source}

            if page is not None:
                source_info["page"] = page

            sources.append(source_info)
            
#     sources = list(dict.fromkeys(
#     doc.metadata.get("source")
#     for doc in documents
#     if doc.metadata.get("source")
# ))
    context = " ".join([doc.page_content for doc in documents])
    llm=get_llm()
    prompt = f"""
            You are a helpful technical documentation assistant.
    
            Answer the question using only the provided context.
            If the answer is not available in the context, say:
            "I couldn't find the answer in the provided documents."
    
            Context:
            {context}
    
            Question:
            {question}
    
            Answer:
            """
    response=llm.invoke(prompt)
    return {"answer":response.content,
            "sources":sources}
    
workflow = StateGraph(GraphState)
workflow.add_node("retrieve",retrieve_node)
workflow.add_node("answer",answer_node)

workflow.add_edge(START,"retrieve")
workflow.add_edge("retrieve","answer")
workflow.add_edge("answer", END)

app=workflow.compile()
    
# def generate_answer(question):
#     documents=retrieve_documents(question)
#     context= " ".join([doc.page_content for doc in documents])
#     llm=get_llm()
#     prompt = f"""
#         You are a helpful technical documentation assistant.

#         Answer the question using only the provided context.
#         If the answer is not available in the context, say:
#         "I couldn't find the answer in the provided documents."

#         Context:
#         {context}

#         Question:
#         {question}

#         Answer:
#         """
#     response=llm.invoke(prompt)
#     return response.content



# if __name__=="__main__":
#     question="What is python?"
#     answer=generate_answer(question)
#     print("Answer:",answer)
    
if __name__ == "__main__":
    result = app.invoke({
        "question": "What is Python?"
    })

    print("Answer:", result["answer"])