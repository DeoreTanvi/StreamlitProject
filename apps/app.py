import streamlit as st
from langchain_core.messages import AIMessage, HumanMessage
from langchain_ollama import ChatOllama

st.set_page_config(page_title="Ollama Chatbot", page_icon="💬")
st.title("Ollama Chatbot")

with st.sidebar:
    st.header("Settings")
    model_name = st.text_input("Ollama Model", value="llama3.2")
    temperature = st.slider("Temperature", min_value=0.0, max_value=1.0, value=0.7, step=0.1)
    if st.button("Clear Chat"):
        st.session_state.messages = []
        st.rerun()

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Ask something..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    history = [
        HumanMessage(content=m["content"]) if m["role"] == "user" else AIMessage(content=m["content"])
        for m in st.session_state.messages
    ]

    with st.chat_message("assistant"):
        try:
            llm = ChatOllama(model=model_name, temperature=temperature)
            response = st.write_stream(chunk.content for chunk in llm.stream(history))
            st.session_state.messages.append({"role": "assistant", "content": response})
        except Exception as e:
            st.error(f"Error connecting to Ollama: {e}")
