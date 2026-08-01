import gradio as gr
import requests
import matplotlib.pyplot as plt

BASE_URL = "http://127.0.0.1:8000"

session_id = None


# =============================
# Resume Upload
# =============================
def upload_resume(file):

    if file is None:
        return "Please select a PDF."

    with open(file.name, "rb") as f:

        response = requests.post(
            f"{BASE_URL}/resume/upload",
            files={"file": f}
        )

    try:
        return response.json()
    except:
        return response.text


# =============================
# Chat
# =============================
def ask_question(question):

    if question.strip() == "":
        return "Please enter a question."

    response = requests.post(
        f"{BASE_URL}/chat/",
        json={
            "question": question
        }
    )

    if response.status_code != 200:
        return response.text

    data = response.json()

    if "answer" in data:
        return data["answer"]

    if "error" in data:
        return data["error"]

    return str(data)


# =============================
# Start Interview
# =============================
def start_interview():

    global session_id

    response = requests.post(
        f"{BASE_URL}/interview/start"
    )

    data = response.json()

    if not data.get("success", False):
        return data.get("error", "Something went wrong.")

    session_id = data["session_id"]

    return data["question"]


# =============================
# Submit Answer
# =============================
def submit_answer(answer):

    global session_id

    if session_id is None:
        return (
            "Start interview first.",
            ""
        )

    response = requests.post(
        f"{BASE_URL}/interview/answer",
        json={
            "session_id": session_id,
            "answer": answer
        }
    )

    data = response.json()

    if data.get("finished"):

        return (
            f"""
Interview Finished!

Overall Score: {data['overall_score']}/10

Feedback:

{data['feedback']}

Report Generated Successfully.
""",
            ""
        )

    return (
        data["next_question"],
        ""
    )


# =============================
# Dashboard
# =============================
def show_dashboard():

    global session_id

    if session_id is None:
        return None

    response = requests.get(
        f"{BASE_URL}/dashboard/{session_id}"
    )

    data = response.json()

    if not data.get("success"):
        return None

    scores = data["scores"]

    labels = [
        f"Q{i+1}" for i in range(len(scores))
    ]

    plt.figure(figsize=(8,4))

    plt.bar(labels, scores)

    plt.ylim(0,10)

    plt.title("Interview Scores")

    plt.xlabel("Questions")

    plt.ylabel("Score")

    plt.grid(axis="y")

    plt.tight_layout()

    plt.savefig("dashboard.png")

    plt.close()

    return "dashboard.png"


# ===================================================
# UI
# ===================================================
with gr.Blocks(title="AI Interview Analyzer") as demo:

    gr.Markdown("# 🎯 AI Interview Analyzer")

    # ==========================================
    # Resume Upload
    # ==========================================
    with gr.Tab("📄 Upload Resume"):

        resume = gr.File(
            label="Resume PDF",
            file_types=[".pdf"]
        )

        upload_btn = gr.Button("Upload Resume")

        upload_status = gr.Textbox(
            label="Status"
        )

        upload_btn.click(
            upload_resume,
            inputs=resume,
            outputs=upload_status
        )

    # ==========================================
    # Chat
    # ==========================================
    with gr.Tab("💬 Chat"):

        question = gr.Textbox(
            label="Ask about Resume"
        )

        ask_btn = gr.Button("Ask AI")

        answer = gr.Textbox(
            label="Answer",
            lines=12
        )

        ask_btn.click(
            ask_question,
            inputs=question,
            outputs=answer
        )

    # ==========================================
    # Mock Interview
    # ==========================================
    with gr.Tab("🎤 Mock Interview"):

        start_btn = gr.Button("Start Interview")

        question_box = gr.Textbox(
            label="Interview Question",
            lines=4
        )

        answer_box = gr.Textbox(
            label="Your Answer",
            lines=6
        )

        submit_btn = gr.Button("Submit Answer")

        start_btn.click(
            start_interview,
            outputs=question_box
        )

        submit_btn.click(
            submit_answer,
            inputs=answer_box,
            outputs=[
                question_box,
                answer_box
            ]
        )

    # ==========================================
    # Dashboard
    # ==========================================
    with gr.Tab("📊 Dashboard"):

        chart = gr.Image(
            label="Interview Score Chart"
        )

        dashboard_btn = gr.Button(
            "Show Dashboard"
        )

        dashboard_btn.click(
            show_dashboard,
            outputs=chart
        )


demo.launch()