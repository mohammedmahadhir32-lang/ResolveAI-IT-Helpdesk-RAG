import os
from dotenv import load_dotenv

load_dotenv(override=True)

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"

CHUNK_SIZE = 500
CHUNK_OVERLAP = 100
TOP_K = 3

KNOWLEDGE_BASE = "knowledge_base"
VECTOR_STORE_PATH = "faiss_index"

LLM_MODEL = "openai/gpt-oss-120b"
TEMPERATURE = 0.2