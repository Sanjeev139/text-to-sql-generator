# app/app.py
import streamlit as st
from db_utils import execute_query
from models_utils import query_ollama
from schema_utils import get_schema, format_schema
from validator import validate_sql

st.set_page_config(page_title="📝 Safe Text-to-SQL Chatbot", page_icon="📝")
st.title("📝 Safe Text-to-SQL Chatbot (with Ollama)")

# Initialize chat history in session state
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history
for i, msg in enumerate(st.session_state.messages):
    if msg["role"] == "user":
        with st.chat_message("user"):
            st.markdown(msg["content"])
    elif msg["role"] == "assistant":
        with st.chat_message("assistant"):
            st.markdown(msg["content"])
            if msg.get("sql"):
                st.code(msg["sql"], language="sql")
                # Only execute and show result for the latest assistant message with SQL
                if i == len(st.session_state.messages) - 1:
                    from db_utils import execute_query
                    result = execute_query(msg["sql"])
                    st.markdown("**Execution Result:**")
                    st.write(result)
            if msg.get("error"):
                st.error(msg["error"])

# Chat input at the bottom
user_query = st.chat_input("Ask your question in natural language...")

if user_query:
    # Add user message to history
    st.session_state.messages.append({"role": "user", "content": user_query})

    # Prepare schema
    schema_dict = get_schema()
    schema_str = format_schema(schema_dict)

    # Generate SQL
    sql_query = query_ollama(user_query, schema_str, model="mistral")

    # Validate SQL
    if validate_sql(sql_query, schema_dict):
        st.session_state.messages.append({
            "role": "assistant",
            "content": "Here is the generated SQL:",
            "sql": sql_query
        })
    else:
        st.session_state.messages.append({
            "role": "assistant",
            "content": "⚠️ Invalid or unsafe SQL query generated. Please try again.",
            "sql": sql_query,
            "error": "Invalid or unsafe SQL query generated. Please try again."
        })
