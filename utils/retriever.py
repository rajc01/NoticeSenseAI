from langchain_chroma import Chroma
from utils.embeddings import get_embedding_model


VECTOR_DB_PATH = "vectorstore"


def create_vector_store(chunks):
    """
    Create a fresh Chroma vector database.
    """

    embedding_model = get_embedding_model()

    vectorstore = Chroma.from_documents(
        documents=chunks,
        embedding=embedding_model,
        persist_directory=VECTOR_DB_PATH
    )

    return vectorstore


def load_vectorstore():
    """
    Load existing vector database.
    """

    embedding_model = get_embedding_model()

    return Chroma(
        persist_directory=VECTOR_DB_PATH,
        embedding_function=embedding_model
    )


def get_retriever():

    vectorstore = load_vectorstore()

    retriever = vectorstore.as_retriever(

        search_type="mmr",

        search_kwargs={
            "k": 5,
            "fetch_k": 20,
            "lambda_mult": 0.5
        }

    )

    return retriever