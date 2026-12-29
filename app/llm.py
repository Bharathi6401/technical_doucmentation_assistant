from langchain_groq import ChatGroq
import os
from dotenv import load_dotenv

load_dotenv()

def get_llm():
    llm=ChatGroq(model="openai/gpt-oss-20b",api_key=os.getenv("GROQ_API_KEY"),temperature=0)
    return llm

if __name__=="__main__":
    llm=get_llm()
    messages="Explain Python in two sentences."
    response=llm.invoke(messages)
    print(response.content)