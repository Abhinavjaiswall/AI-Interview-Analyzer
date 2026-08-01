from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
import os

from app.api.resume import router as resume_router
from app.api.chat import router as chat_router
from app.api.interview import router as interview_router
from app.api.dashboard import router as dashboard_router

app = FastAPI(
    title="AI Interview Analyzer"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

os.makedirs("reports", exist_ok=True)

app.mount(
    "/reports",
    StaticFiles(directory="reports"),
    name="reports"
)

app.include_router(resume_router)
app.include_router(chat_router)
app.include_router(interview_router)
app.include_router(dashboard_router)


@app.get("/")
def root():
    return {
        "message": "AI Interview Analyzer API Running"
    }