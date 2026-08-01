from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
import os

DB_PATH = "vector_db"

embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

vectorstore = None


def create_vector_store(chunks):
    global vectorstore

    vectorstore = FAISS.from_texts(
        texts=chunks,
        embedding=embedding_model
    )

    vectorstore.save_local(DB_PATH)

    return vectorstore


def get_vector_store():
    global vectorstore

    if vectorstore is not None:
        return vectorstore

    if not os.path.exists(DB_PATH):
        return None

    vectorstore = FAISS.load_local(
        DB_PATH,
        embedding_model,
        allow_dangerous_deserialization=True
    )

    return vectorstore