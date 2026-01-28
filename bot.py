import streamlit as st
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_community.chat_models import ChatOllama

prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "You are a helpful assistant. Answer clearly and concisely."),
        ("human", "{question}")
    ]
)

def generate_response(question, model_name, temperature):
    try:
        llm = ChatOllama(
            model=model_name,
            temperature=temperature
        )
        chain = prompt | llm | StrOutputParser()
        return chain.invoke({"question": question})
    except Exception as e:
        return f"❌ Error: {e}"

st.set_page_config(page_title="Ollama Q&A Chatbot", page_icon="🦙")
st.title(" AI Chatbot For MANU")

 
st.sidebar.header("Model Settings")

model_name = st.sidebar.selectbox(
    "Select Open Source Model (Low RAM)",
    ["tinyllama", "phi"]
)

temperature = st.sidebar.slider("Temperature", 0.0, 1.0, 0.7)

user_input = st.text_input("You:")

if user_input:
    st.markdown("### 🤖 Assistant")
    st.write(generate_response(user_input, model_name, temperature))
else:
    st.info("Please enter a question.")
