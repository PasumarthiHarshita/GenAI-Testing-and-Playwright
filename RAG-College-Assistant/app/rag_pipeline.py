
import os

from dotenv import load_dotenv

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma

from langchain_core.prompts import ChatPromptTemplate


load_dotenv()


def create_rag_pipeline():

    # Step 1: Initialize embeddings
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    # Step 2: Load ChromaDB
    vector_store = Chroma(
        persist_directory="chroma_db",
        embedding_function=embeddings,
        collection_name="college_documents"
    )

    # Step 3: Initialize Gemini
    model_name = os.getenv(
        "GEMINI_MODEL",
        "gemini-3.5-flash-lite"
    )

    llm = ChatGoogleGenerativeAI(
        model=model_name,
        temperature=0.2
    )

    # Step 4: Create prompt
    prompt = ChatPromptTemplate.from_template(
        """
        You are an AI College Assistant.

        Answer the student's question using only
        the provided college document context.

        Follow these rules:
        1. Give clear and simple answers.
        2. Use bullet points wherever appropriate.
        3. Do not make up information.
        4. If the answer is not available in the context,
           clearly say that it is not available in
           the uploaded documents.

        Context:
        {context}

        Student Question:
        {question}

        Answer:
        """
    )

    # Step 5: Create retrieval function
    def get_answer(question):

        retrieved_docs = vector_store.similarity_search(
            question,
            k=4
        )

        context = "\n\n".join(
            doc.page_content for doc in retrieved_docs
        )

        if not context.strip():
            return {
                "answer": "No relevant information found in the uploaded documents.",
                "sources": []
            }

        # Generate response
        messages = prompt.invoke({
            "context": context,
            "question": question
        })

        response = llm.invoke(messages)

        # Extract clean text from Gemini response
        answer = response.content

        if isinstance(answer, list):

            answer = "\n".join(
                item.get("text", "")
                for item in answer
                if isinstance(item, dict)
                and item.get("type") == "text"
            )

        # Get document sources
        sources = list(
            dict.fromkeys(
                doc.metadata.get("source", "Unknown")
                for doc in retrieved_docs
            )
        )

        return {
            "answer": answer,
            "sources": sources
        }

    return get_answer
