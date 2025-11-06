## working correctly...........
from langchain_ollama import ChatOllama
from dotenv import load_dotenv

load_dotenv()

llm = ChatOllama(model="phi3:3.8b")

response = llm.invoke("Explain the theory of relativity in simple terms.")

print(response.content)
