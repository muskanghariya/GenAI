## adding streamlit code with chatprompt 
from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
import streamlit as st

# Streamlit usage
# stremlit page setup
st.set_page_config(page_title="ChatBot" ,page_icon="👩‍🎨")
st.title("Let's Find using langchain and ollama")
st.write("To find new things!!")


# user input -------------

person = st.text_input("Enter name of the person: ")
category = st.text_input("Enter the category (e.g. sports, science etc..) ")


#--------------- button to trigger the LLM call and output------

if st.button("Submit Button"):
    if not person or not category: 
        st.warning("Please enter both fields")
    else:
        with st.spinner("Fetching outputsss......"):
            try :
                    prompt = ChatPromptTemplate.from_messages([
                    ("system", "you are a helpful assistant."),
                    ("user", "Tell me a key achivements of {person} in 4 bulleted points in {category}?")
                    ])
                    llm = ChatOllama(model="llama3.2:latest")

                    chain = prompt | llm 

                    response = chain.invoke({"person":person,"category":category})
                ## printing response
                    st.write(response.content)
            except Exception as e:
                    st.write(e)
