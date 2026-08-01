from fastapi import APIRouter
from app.interview.session import get_session

router = APIRouter(
    prefix="/dashboard",
    tags=["Dashboard"]
)


@router.get("/{session_id}")
async def dashboard(session_id: str):

    session = get_session(session_id)

    if session is None:
        return {
            "success": False,
            "error": "Invalid session."
        }

    return {
        "success": True,
        "scores": session["scores"],
        "answers": session["answers"],
        "questions": session["questions"]
    }