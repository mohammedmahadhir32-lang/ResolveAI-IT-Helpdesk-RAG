
from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

from config import KNOWLEDGE_BASE, CHUNK_SIZE, CHUNK_OVERLAP


def load_documents():
    documents = []

    for file in Path(KNOWLEDGE_BASE).glob("*.pdf"):

        loader = PyPDFLoader(str(file))
        pages = loader.load()

        documents.extend(pages)

        print(f"Loaded: {file.name}")

    if not documents:
        raise ValueError("No PDF documents found.")

    return documents


def split_documents(documents):

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP
    )

    chunks = splitter.split_documents(documents)

    return chunks


if __name__ == "__main__":

    documents = load_documents()
    chunks = split_documents(documents)

    print(f"\nTotal document pages: {len(documents)}")
    print(f"Total chunks: {len(chunks)}")

    print("\nSample chunk:")
    print(chunks[0].page_content)

    print("\nMetadata:")
    print(chunks[0].metadata)
