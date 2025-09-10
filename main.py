import streamlit as st
from app.router import generate_test_query
from app.faq import ingest_faq_data, faq_chain
from pathlib import Path
from app.sql import sql_chain
from app.smalltalk import talk_chain

faq_path = Path(__file__).parent / "app/resources/faq_data.csv"
ingest_faq_data(faq_path)

def ask(query):
    response = generate_test_query(query)
    # return response
    if response == 'faq':
        return faq_chain(query)
    elif response == 'sql':
        return sql_chain(query)
    elif response == 'talk':        
        return talk_chain(query)
    else:
        return f"Route {response} is not implemented yet."

st.title("E commerce chatbot")

query = st.chat_input("Write your query")

if "messages" not in st.session_state:
    st.session_state["messages"] = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if query:
    with st.chat_message("user"):
        st.markdown(query)
    st.session_state['messages'].append({"role": "user", "content": query})

    response = ask(query)
    with st.chat_message("assistant"):
        st.markdown(response)
    st.session_state['messages'].append({"role": "assistant", "content": response})