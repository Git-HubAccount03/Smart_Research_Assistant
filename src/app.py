import streamlit as st
import sys
import os

# Add agents folder to Python path
agents_path = os.path.join(os.path.dirname(__file__), "agents")
sys.path.append(agents_path)

from orchestrator import Orchestrator

# -----------------------------------
# Streamlit Page Configuration
# -----------------------------------
st.set_page_config(
    page_title="Smart Research Assistant",
    page_icon="🤖",
    layout="wide"
)

# -----------------------------------
# Initialize Orchestrator
# -----------------------------------
@st.cache_resource
def load_assistant():
    return Orchestrator()

assistant = load_assistant()

# -----------------------------------
# Header
# -----------------------------------
st.title("🤖 Smart Research Assistant (Multi-Agent)")
st.write("Ask questions from your indexed PDF documents.")

st.markdown("---")

# -----------------------------------
# Chat History
# -----------------------------------
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous conversation
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# -----------------------------------
# User Input
# -----------------------------------
question = st.chat_input("Ask your question...")

if question:

    # Show user message
    st.session_state.messages.append(
        {
            "role": "user",
            "content": question
        }
    )

    with st.chat_message("user"):
        st.markdown(question)

    # Assistant response
    with st.chat_message("assistant"):

        with st.spinner("🤖 Query Agent is understanding your question..."):
            pass

        with st.spinner("🔍 Search Agent is retrieving documents..."):
            pass

        with st.spinner("📝 Summarization Agent is preparing summary..."):
            pass

        with st.spinner("💡 Answer Agent is generating response..."):

            answer = assistant.run(question)

        st.markdown(answer)

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer
        }
    )