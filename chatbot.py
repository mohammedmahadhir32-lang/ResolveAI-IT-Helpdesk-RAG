
from pathlib import Path
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate

from vector_store import (
    load_vector_store,
    retrieve_documents
)

from config import (
    GROQ_API_KEY,
    LLM_MODEL,
    TEMPERATURE
)


def get_llm():

    llm = ChatGroq(
        api_key=GROQ_API_KEY,
        model=LLM_MODEL,
        temperature=TEMPERATURE
    )

    return llm


def generate_response(query, vector_store):

    # Step 1: Retrieve relevant documents
    documents = retrieve_documents(query, vector_store)

    # Step 2: Prepare context with source names
    context = "\n\n".join(
        f"Source: {Path(doc.metadata['source']).name}\n"
        f"{doc.page_content}"
        for doc in documents
    )

    # Step 3: Create prompt
    prompt = ChatPromptTemplate.from_messages([
        ("system", """
You are ResolveAI, an intelligent IT helpdesk assistant.

Follow these rules:
1. Answer only using the provided context.
2. Give clear, step-by-step troubleshooting instructions.
3. Do not invent information.
4. If the context does not contain the answer, say:
   "I could not find a relevant solution.
   Please contact your IT support team."
5. Be professional and concise.
6. Mention the source document used in your answer.
7. Never ask users to share passwords or OTPs.
"""),

        ("human", """
Context:
{context}

User Question:
{question}
""")
    ])

    # Step 4: Initialize LLM
    llm = get_llm()

    # Step 5: Create generation chain
    chain = prompt | llm

    # Step 6: Generate response
    response = chain.invoke({
        "context": context,
        "question": query
    })

    # Step 7: Collect retrieved source names
    sources = list(dict.fromkeys(
        Path(doc.metadata["source"]).name
        for doc in documents
    ))

    return response.content, sources


if __name__ == "__main__":

    vector_store = load_vector_store()

    print("\nResolveAI - IT Helpdesk Assistant")
    print("Type 'exit' to stop.\n")

    while True:

        query = input("You: ").strip()

        if query.lower() == "exit":
            break

        if not query:
            continue

        answer, sources = generate_response(
            query,
            vector_store
        )

        print("\nResolveAI:")
        print(answer)

        print("\nRetrieved Sources:")
        for source in sources:
            print("-", source)

        print()
