# 🎯 AI Interview Analyzer

An AI-powered Interview Preparation platform built using FastAPI, LangChain, FAISS, Groq LLM, HuggingFace Embeddings, and Gradio.

---

## 🚀 Features

- 📄 Resume Upload (PDF)
- 🤖 Resume-based AI Chat (RAG)
- 🎤 AI Mock Interview
- 📝 AI Answer Evaluation
- 📊 Interview Score Calculation
- 📑 PDF Interview Report
- 💻 Simple Gradio Frontend
- ⚡ FastAPI Backend
- 🗂️ FAISS Vector Database

---

## 🛠️ Tech Stack

### Backend

- FastAPI
- LangChain
- FAISS
- HuggingFace Embeddings
- Groq LLM
- ReportLab

### Frontend

- Gradio

### AI Models

- Llama 3 (Groq)
- all-MiniLM-L6-v2 Embedding Model

---

## 📂 Project Structure

```
AI-INTERVIEW-ANALYZER
│
├── backend
│   ├── app
│   │   ├── api
│   │   ├── interview
│   │   ├── llm
│   │   ├── services
│   │   ├── vectorstore
│   │   └── main.py
│   │
│   ├── reports
│   └── requirements.txt
│
├── frontend
│   ├── app.py
│   └── requirements.txt
│
├── .gitignore
└── README.md
```

---

## ⚙️ Installation

### Clone Repository

```bash
git clone https://github.com/yourusername/AI-Interview-Analyzer.git

cd AI-Interview-Analyzer
```

### Backend

```bash
cd backend

python -m venv venv

venv\Scripts\activate

pip install -r requirements.txt
```

### Frontend

```bash
cd ../frontend

pip install -r requirements.txt
```

---

## ▶️ Run Backend

```bash
cd backend

uvicorn app.main:app --reload
```

Backend:

```
http://127.0.0.1:8000
```

Swagger Docs:

```
http://127.0.0.1:8000/docs
```

---

## ▶️ Run Frontend

```bash
cd frontend

python app.py
```

---

## 📌 Current Features

- Resume Upload
- Resume Parsing
- Resume Question Answering
- AI Interview Question Generation
- AI Interview Evaluation
- Score Calculation
- PDF Report Generation

---

## 🚧 Upcoming Features

- ATS Resume Analysis
- Interactive Dashboard
- Voice Interview
- Speech-to-Text
- Emotion Detection
- Docker Support
- AWS Deployment
- CI/CD using GitHub Actions

---

## 📷 Screenshots

(Add screenshots here after pushing the project.)

---

# 👨‍💻 Author

**Abhinav Kumar Jaiswal**

B.Tech - Computer Science & Engineering (AI/ML)

---

## ⭐ Support

If you found this project useful, please consider giving it a ⭐ on GitHub.
## ⭐ Support

If you like this project, please give it a ⭐ on GitHub.
