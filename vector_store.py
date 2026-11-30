
from pathlib import Path
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

from document_loader import load_documents, split_documents

from config import (
    EMBEDDING_MODEL,
    VECTOR_STORE_PATH,
    TOP_K
)


def get_embeddings():

    embeddings = HuggingFaceEmbeddings(
        model_name=EMBEDDING_MODEL,
        model_kwargs={"device": "cpu"},
        encode_kwargs={"normalize_embeddings": True}
    )

    return embeddings


def create_vector_store():

    documents = load_documents()
    chunks = split_documents(documents)

    embeddings = get_embeddings()

    vector_store = FAISS.from_documents(
        chunks,
        embeddings
    )

    vector_store.save_local(VECTOR_STORE_PATH)

    print("FAISS vector store created successfully!")

    return vector_store


def load_vector_store():

    if not Path(VECTOR_STORE_PATH).exists():
        return create_vector_store()

    embeddings = get_embeddings()

    vector_store = FAISS.load_local(
        VECTOR_STORE_PATH,
        embeddings,
        allow_dangerous_deserialization=True
    )

    return vector_store


def retrieve_documents(query, vector_store):

    results = vector_store.similarity_search(
        query,
        k=TOP_K
    )

    return results


if __name__ == "__main__":

    vector_store = create_vector_store()

    print(f"\nTotal vectors: {vector_store.index.ntotal}")
    print(f"Vector dimensions: {vector_store.index.d}")

    query = "My VPN is not connecting"

    results = retrieve_documents(query, vector_store)

    print(f"\nUser query: {query}")

    for i, doc in enumerate(results, start=1):

        print(f"\nResult {i}:")
        print(doc.page_content)
        print("Source:", doc.metadata["source"])
