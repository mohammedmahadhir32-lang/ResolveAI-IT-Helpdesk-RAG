
import streamlit as st

from vector_store import load_vector_store
from chatbot import generate_response


# Page configuration
st.set_page_config(
    page_title="ResolveAI - IT Helpdesk",
    page_icon="🤖",
    layout="wide"
)


# Load vector store only once
@st.cache_resource
def initialize_vector_store():
    return load_vector_store()


vector_store = initialize_vector_store()


# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []


# Sidebar
with st.sidebar:

    st.title("🤖 ResolveAI")

    st.caption("Intelligent IT Helpdesk Assistant")

    st.divider()

    st.subheader("Knowledge Base")

    st.success("5 IT troubleshooting documents")

    st.markdown("""
    - VPN Troubleshooting
    - Password Reset
    - Network Issues
    - Microsoft Outlook
    - Windows Performance
    """)

    st.divider()

    st.subheader("Try these questions")

    st.markdown("""
    - My VPN is not working
    - How do I reset my password?
    - My Wi-Fi has no internet
    - Outlook is not receiving emails
    - My laptop is running slowly
    """)

    st.divider()

    if st.button("🗑️ Clear Chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

    st.caption("Powered by RAG, FAISS and Groq")


# Main interface
st.title("ResolveAI")

st.subheader("Intelligent IT Helpdesk Assistant")

st.write(
    "Get instant troubleshooting solutions "
    "powered by Generative AI."
)

st.divider()


# Welcome message
if not st.session_state.messages:

    with st.chat_message("assistant"):
        st.markdown("""
        Hello! I am ResolveAI, your IT helpdesk assistant.

        I can help you troubleshoot VPN, network,
        password, Outlook and Windows-related issues.

        How can I help you today?
        """)


# Display previous messages
for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

        if message.get("sources"):

            with st.expander("Retrieved Sources"):

                for source in message["sources"]:
                    st.write(f"📄 {source}")


# User input
query = st.chat_input("Describe your IT issue...")


if query:

    # Store user message
    st.session_state.messages.append({
        "role": "user",
        "content": query
    })

    with st.chat_message("user"):
        st.markdown(query)


    # Generate AI response
    with st.chat_message("assistant"):

        with st.spinner("Searching knowledge base..."):

            try:

                answer, sources = generate_response(
                    query,
                    vector_store
                )

                st.markdown(answer)

                with st.expander("Retrieved Sources"):

                    for source in sources:
                        st.write(f"📄 {source}")

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer,
                    "sources": sources
                })

            except Exception:

                st.error(
                    "Unable to generate a response. "
                    "Please check your API configuration "
                    "and internet connection."
                )
