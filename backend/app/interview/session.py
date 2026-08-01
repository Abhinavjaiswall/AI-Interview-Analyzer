import uuid

# Stores interview sessions in memory
# Later we'll move this to a database
sessions = {}


def create_session(questions):
    session_id = str(uuid.uuid4())

    sessions[session_id] = {
        "questions": questions,
        "current": 0,
        "answers": [],
        "scores": []
    }

    return session_id


def get_session(session_id):
    return sessions.get(session_id)


def save_answer(session_id, answer, score):
    session = sessions[session_id]

    session["answers"].append(answer)
    session["scores"].append(score)
    session["current"] += 1