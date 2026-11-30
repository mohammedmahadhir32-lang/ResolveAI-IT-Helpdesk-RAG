# ResolveAI – Intelligent IT Helpdesk Assistant

ResolveAI is a Generative AI-powered IT helpdesk chatbot that uses Retrieval-Augmented Generation (RAG) to provide context-aware troubleshooting solutions based on a custom PDF knowledge base.

## Features

- PDF-based IT troubleshooting knowledge base
- Semantic similarity search
- Hugging Face text embeddings
- FAISS vector indexing
- Groq-powered LLM responses
- Context-aware troubleshooting instructions
- Source document references
- Interactive Streamlit chatbot
- Session-based chat history

## Technologies Used

Python, LangChain, Hugging Face, Sentence Transformers, FAISS, Groq API, PyPDF, ReportLab and Streamlit.

## Architecture

PDF Documents → Text Extraction → Text Chunking → Embeddings → FAISS Vector Store → Relevant Context Retrieval → LLM → Generated Response

## Installation

1. Clone the repository.
2. Create and activate a Python virtual environment.
3. Install dependencies using `pip install -r requirements.txt`.
4. Create a `.env` file and configure your Groq API key.
5. Run `python create_documents.py`.
6. Run `python vector_store.py`.
7. Launch the application using `streamlit run app.py`.

## Use Cases

- VPN connectivity issues
- Password reset
- Network troubleshooting
- Microsoft Outlook issues
- Windows performance issues

## Limitations

The current prototype uses five sample troubleshooting documents. Chat history is maintained within the session, but questions are processed independently. Responses depend on the retrieved knowledge base and LLM accuracy.

## Future Enhancements

- Dynamic document uploads
- Conversational memory
- IT ticket management integration
- User authentication
- Cloud deployment