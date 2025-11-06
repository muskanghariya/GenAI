
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
load_dotenv()
# client = OpenAI()
llm= ChatOpenAI()  ## default model will be used here
llm= ChatOpenAI(model="") ## in this we can specify particular model, if we want to..


response = llm.invoke("Explain the theory of relativity in simple terms")
# response = client.responses.create(
#     model="gpt-4o-mini",
#     input="Explain the theory of relativity in simple terms.",
# )
 
print(response.content)
