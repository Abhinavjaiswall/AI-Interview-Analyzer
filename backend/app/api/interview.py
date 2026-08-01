from fastapi import APIRouter
from pydantic import BaseModel
import re

from app.vectorstore.faiss_db import get_vector_store
from app.llm.groq_llm import llm
from app.services.report_generator import generate_report

from app.interview.session import (
    create_session,
    get_session,
    save_answer
)

router = APIRouter(
    prefix="/interview",
    tags=["Interview"]
)


class AnswerRequest(BaseModel):
    session_id: str
    answer: str


# --------------------------------------------------
# START INTERVIEW
# --------------------------------------------------
@router.post("/start")
async def start_interview():

    try:

        vectordb = get_vector_store()

        if vectordb is None:
            return {
                "success": False,
                "error": "Please upload your resume first."
            }

        docs = vectordb.similarity_search(
            "candidate resume skills projects experience",
            k=5
        )

        context = "\n\n".join(
            doc.page_content for doc in docs
        )

        prompt = f"""
You are a professional Technical Interviewer.

Candidate Resume:

{context}

Generate EXACTLY 10 interview questions.

Rules:

1. 3 HR Questions
2. 4 Technical Questions
3. 2 Project Questions
4. 1 Behavioral Question

Return ONLY the questions.

Example:

1. Tell me about yourself.

2. Explain OOP concepts.

...
"""

        response = llm.invoke(prompt)

        questions = []

        for line in response.content.split("\n"):

            line = line.strip()

            if not line:
                continue

            line = re.sub(r'^\d+[\.\)]\s*', '', line)

            questions.append(line)

        questions = questions[:10]

        if len(questions) == 0:

            return {
                "success": False,
                "error": "Unable to generate interview questions."
            }

        session_id = create_session(questions)

        return {
            "success": True,
            "session_id": session_id,
            "question": questions[0]
        }

    except Exception as e:

        return {
            "success": False,
            "error": str(e)
        }


# --------------------------------------------------
# ANSWER QUESTION
# --------------------------------------------------
@router.post("/answer")
async def answer_question(data: AnswerRequest):

    try:

        session = get_session(data.session_id)

        if session is None:

            return {
                "success": False,
                "error": "Invalid Interview Session."
            }

        current = session["current"]

        question = session["questions"][current]

        prompt = f"""
You are a Senior Technical Interviewer.

Evaluate the candidate.

Interview Question:

{question}

Candidate Answer:

{data.answer}

Return ONLY this format.

Score: X/10

Feedback:
(3-5 professional sentences)
"""

        response = llm.invoke(prompt)

        feedback = response.content

        score = 0

        match = re.search(r'(\d+(\.\d+)?)', feedback)

        if match:
            score = float(match.group(1))

        save_answer(
            data.session_id,
            data.answer,
            score
        )

        session = get_session(data.session_id)

        # -------------------------
        # Interview Finished
        # -------------------------
        if session["current"] >= len(session["questions"]):

            overall = round(
                sum(session["scores"]) / len(session["scores"]),
                2
            )

            report_path = generate_report(session)

            return {
                "success": True,
                "finished": True,
                "overall_score": overall,
                "feedback": feedback,
                "report": report_path
            }

        # -------------------------
        # Next Question
        # -------------------------

        next_question = session["questions"][session["current"]]

        return {
            "success": True,
            "finished": False,
            "score": score,
            "feedback": feedback,
            "next_question": next_question
        }

    except Exception as e:

        return {
            "success": False,
            "error": str(e)
        }