from fastapi import APIRouter
from pydantic import BaseModel
import traceback
import time

from app.vectorstore.faiss_db import get_vector_store
from app.llm.groq_llm import llm

router = APIRouter(
    prefix="/chat",
    tags=["Chat"]
)


class Question(BaseModel):
    question: str


@router.post("/")
async def ask_question(data: Question):
    try:
        # ----------------------------
        # Load FAISS Vector Store
        # ----------------------------
        start = time.time()

        vectordb = get_vector_store()

        print(f"Vector DB Load Time: {time.time() - start:.2f} sec")

        if vectordb is None:
            return {
                "success": False,
                "error": "Upload resume first."
            }

        # ----------------------------
        # Similarity Search
        # ----------------------------
        start = time.time()

        docs = vectordb.similarity_search(
            data.question,
            k=3
        )

        print(f"Similarity Search Time: {time.time() - start:.2f} sec")

        if not docs:
            return {
                "success": False,
                "error": "No relevant resume information found."
            }

        # ----------------------------
        # Build Context
        # ----------------------------
        context = "\n\n".join(
            [doc.page_content for doc in docs]
        )

        prompt = f"""
You are an AI Interview Coach.

Use ONLY the resume information below.

Resume:
{context}

Question:
{data.question}

Give a detailed and professional answer.
"""

        # ----------------------------
        # Groq LLM
        # ----------------------------
        start = time.time()

        response = llm.invoke(prompt)

        print(f"Groq Response Time: {time.time() - start:.2f} sec")

        return {
            "success": True,
            "answer": response.content
        }

    except Exception as e:
        traceback.print_exc()

        return {
            "success": False,
            "error": str(e)
        }