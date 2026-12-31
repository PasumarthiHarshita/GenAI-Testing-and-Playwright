
import streamlit as st

from app.document_loader import load_uploaded_documents
from app.ingest import ingest_documents
from app.rag_pipeline import create_rag_pipeline


# Page configuration
st.set_page_config(
    page_title="College AI Assistant",
    page_icon="🎓",
    layout="wide"
)


# Custom CSS
st.markdown("""
<style>

.main-title {
    font-size: 32px;
    font-weight: bold;
    color: #2563eb;
}

.subtitle {
    color: #64748b;
    font-size: 16px;
}

.stChatMessage {
    border-radius: 12px;
}

</style>
""", unsafe_allow_html=True)


# Initialize session state
if "messages" not in st.session_state:
    st.session_state.messages = []

if "rag_function" not in st.session_state:
    st.session_state.rag_function = None

if "documents_processed" not in st.session_state:
    st.session_state.documents_processed = False


# Application header
st.markdown(
    '<div class="main-title">🎓 College AI Assistant</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Your intelligent assistant for college-related information.</div>',
    unsafe_allow_html=True
)

st.divider()


# Sidebar
with st.sidebar:

    st.header("📁 Document Management")

    uploaded_files = st.file_uploader(
    "Upload your college documents",
    type=["pdf", "txt", "docx"],
    accept_multiple_files=True
    )

    st.caption(
    "Select multiple PDF, TXT, or DOCX files from your computer."
    )

    if st.button("Process Documents", use_container_width=True):

        if not uploaded_files:
            st.warning("Please upload a folder containing documents.")

        else:
            try:
                with st.spinner("Processing your documents..."):

                    documents = load_uploaded_documents(
                        uploaded_files
                    )

                    if not documents:
                        st.warning(
                            "No readable text found in the uploaded files."
                        )

                    else:
                        ingest_documents(documents)

                        st.session_state.rag_function = (
                            create_rag_pipeline()
                        )

                        st.session_state.documents_processed = True
                        st.session_state.messages = []

                        st.success(
                            f"Successfully processed {len(documents)} document sections!"
                        )

            except Exception as e:
                st.error(f"Error processing documents: {e}")

    st.divider()

    st.subheader("⚙️ Chat Settings")

    if st.button("Clear Chat History", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

    if st.button("Reset Documents", use_container_width=True):
        st.session_state.rag_function = None
        st.session_state.documents_processed = False
        st.session_state.messages = []
        st.rerun()

    st.divider()

    st.caption("Powered by Google Gemini and RAG")


# Main chat interface
st.subheader("💬 Chat with your College Assistant")


if not st.session_state.documents_processed:

    st.info(
        "👋 Welcome! Upload your college documents "
        "using the sidebar and click Process Documents "
        "to start chatting."
    )

else:

    st.success("Your college documents are ready!")

    # Display previous messages
    for message in st.session_state.messages:

        with st.chat_message(message["role"]):

            st.markdown(message["content"])

            if message.get("sources"):
                st.caption(
                    "Sources: " + ", ".join(message["sources"])
                )

    # Chat input
    question = st.chat_input(
        "Ask anything about your college..."
    )

    if question:

        # Display user question
        st.session_state.messages.append({
            "role": "user",
            "content": question
        })

        with st.chat_message("user"):
            st.markdown(question)

        # Generate AI response
        with st.chat_message("assistant"):

            with st.spinner("Finding information..."):

                try:
                    result = st.session_state.rag_function(
                        question
                    )

                    answer = result["answer"]
                    sources = result["sources"]

                    st.markdown(answer)

                    if sources:
                        st.caption(
                            "Sources: " + ", ".join(sources)
                        )

                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": answer,
                        "sources": sources
                    })

                except Exception as e:
                    st.error(f"Error generating answer: {e}")
