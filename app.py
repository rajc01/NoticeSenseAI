import os
import streamlit as st

from utils.loader import load_documents
from utils.chunker import split_documents
from utils.retriever import create_vector_store
from utils.rag_pipeline import ask_question

# -------------------------------------------------
# Page Configuration
# -------------------------------------------------

st.set_page_config(
    page_title="NoticeSenseAI",
    page_icon="🎓",
    layout="wide"
)

# -------------------------------------------------
# Session State
# -------------------------------------------------

if "history" not in st.session_state:
    st.session_state.history = []

if "processed" not in st.session_state:
    st.session_state.processed = False

if "last_files" not in st.session_state:
    st.session_state.last_files = []

# -------------------------------------------------
# Process Uploaded PDFs
# -------------------------------------------------

def process_uploaded_files(uploaded_files):

    os.makedirs("data/notices", exist_ok=True)

    # Remove old PDFs only
    for file in os.listdir("data/notices"):

        file_path = os.path.join("data/notices", file)

        if os.path.isfile(file_path):

            os.remove(file_path)

    # Save uploaded PDFs
    for uploaded_file in uploaded_files:

        save_path = os.path.join(
            "data/notices",
            uploaded_file.name
        )

        with open(save_path, "wb") as f:

            f.write(uploaded_file.getbuffer())

    # Load documents
    documents = load_documents("data/notices")

    if len(documents) == 0:

        st.error("❌ No readable PDF found.")

        return False

    # Split into chunks
    chunks = split_documents(documents)

    if len(chunks) == 0:

        st.error(
            "❌ This PDF contains no selectable text.\n\nPlease upload a text-based PDF."
        )

        return False

    # Create Vector Database
    create_vector_store(chunks)

    return True
# -------------------------------------------------
# Sidebar
# -------------------------------------------------

with st.sidebar:

    st.title("🎓 NoticeSenseAI")

    st.markdown("---")

    st.header("📂 Upload College Notices")

    uploaded_files = st.file_uploader(
        "Upload one or more PDF notices",
        type=["pdf"],
        accept_multiple_files=True
    )

    if uploaded_files:

        current_files = sorted([file.name for file in uploaded_files])

        if current_files != st.session_state.last_files:

            st.session_state.last_files = current_files

            st.session_state.processed = False

        if not st.session_state.processed:

            with st.spinner("Processing uploaded notices..."):

                success = process_uploaded_files(uploaded_files)

            if success:

                st.session_state.processed = True

                st.success("✅ Notices processed successfully!")

    st.markdown("---")

    st.header("📌 Project Information")

    st.write("**Project:** NoticeSenseAI")

    st.write("Intelligent College Circular & Deadline Assistant")

    st.write("Built using LLM + RAG")

    st.markdown("---")

    st.info(
        """
        **Technology Stack**

        • LangChain

        • ChromaDB

        • HuggingFace Embeddings

        • Groq Llama 3.1

        • Streamlit
        """
    )
    # -------------------------------------------------
# Main Page
# -------------------------------------------------

st.title("🎓 NoticeSenseAI")

st.subheader(
    "Intelligent College Circular & Deadline Assistant using LLM and RAG"
)

st.markdown("---")

st.write(
    """
    Upload college notice PDFs and ask questions in natural language.
    NoticeSenseAI retrieves relevant information from the uploaded notices
    using Retrieval-Augmented Generation (RAG).
    """
)

question = st.text_input(
    "💬 Ask your question",
    placeholder="Example: What documents are required for MCA admission?"
)

if st.button("Ask AI"):

    if question.strip() == "":

        st.warning("Please enter a question.")

    elif not st.session_state.processed:

        st.warning("Please upload and process at least one PDF first.")

    else:

        try:

            with st.spinner("Searching notices..."):

                answer, docs = ask_question(question)

            st.markdown("## 🤖 AI Response")

            st.success(answer)
            
            st.download_button(
    label="⬇ Download Response",
    data=answer,
    file_name="NoticeSenseAI_Response.txt",
    mime="text/plain"
)

            st.session_state.history.append(
                {
                    "question": question,
                    "answer": answer
                }
            )

            st.markdown("---")

            st.subheader("📄 Source Documents")

            if len(docs) == 0:

                st.info("No source documents found.")

            else:

                for i, doc in enumerate(docs, start=1):

                    source = os.path.basename(
                        doc.metadata.get("source", "Unknown")
                    )

                    page = doc.metadata.get("page", 0) + 1

                    with st.expander(f"📄 Source {i}"):

                        st.write(f"**File:** {source}")

                        st.write(f"**Page:** {page}")

                        st.write("**Relevant Content:**")

                        st.write(doc.page_content)

        except Exception as e:

            st.error("An unexpected error occurred.")

            st.exception(e)

st.markdown("---")

if st.button("Clear Conversation"):
    st.session_state.history = []
    st.rerun()

# -------------------------------------------------
# Conversation History
# -------------------------------------------------

st.markdown("---")

st.subheader("📝 Conversation History")

if len(st.session_state.history) == 0:

    st.info("No conversations yet.")

else:

    for index, chat in enumerate(
        reversed(st.session_state.history),
        start=1
    ):

        with st.expander(f"Conversation {index}"):

            st.markdown(
                f"**🙋 Question:** {chat['question']}"
            )

            st.markdown(
                f"**🤖 Answer:** {chat['answer']}"
            )

# -------------------------------------------------
# Footer
# -------------------------------------------------

st.markdown("---")

st.caption(
    "NoticeSenseAI • Intelligent College Circular & Deadline Assistant • "
    "Built using Streamlit, LangChain, ChromaDB, Hugging Face Embeddings and Groq Llama 3.1"
)