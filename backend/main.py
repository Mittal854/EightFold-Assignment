import uuid, time, json, os
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from models.session import StartSessionRequest, SubmitAnswerRequest
from database.db import init_db, save_session, load_session
from utils.llm import call_llm


with open(os.path.join("prompts", "interviewer_prompt.txt"), "r", encoding="utf-8") as f:
    INTERVIEWER_PROMPT = f.read()

with open(os.path.join("prompts", "scoring_prompt.txt"), "r", encoding="utf-8") as f:
    SCORING_PROMPT = f.read()


ROLE_TEMPLATES_PATH = os.path.join("prompts", "role_templates.json")
if os.path.exists(ROLE_TEMPLATES_PATH):
    with open(ROLE_TEMPLATES_PATH, "r", encoding="utf-8") as f:
        ROLE_TEMPLATES = json.load(f)
else:
    ROLE_TEMPLATES = {}


PERSONA_PATH = os.path.join("prompts", "persona_templates.json")
if os.path.exists(PERSONA_PATH):
    with open(PERSONA_PATH, "r", encoding="utf-8") as f:
        PERSONA_TEMPLATES = json.load(f)
else:
    PERSONA_TEMPLATES = {}

init_db()

app = FastAPI(title="Interview Practice Partner API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/start-session")
def start_session(req: StartSessionRequest):
    session_id = str(uuid.uuid4())
    session_data = {
        "session_id": session_id,
        "user_name": req.user_name,
        "role": req.role,
        "level": req.level,
        "num_questions": req.num_questions,
        "created_at": time.time(),
        "current_index": 0,
        "questions": [],
        "persona": req.persona or "efficient"
    }
    save_session(session_id, session_data)
    return {"session_id": session_id, "message": "Interview session started successfully."}


def _is_similar(a: str, b: str) -> bool:
    import re
    def normalize(s):
        s = re.sub(r'[^a-z0-9\s]', ' ', s.lower())
        return set([t for t in s.split() if len(t) > 2])
    A = normalize(a)
    B = normalize(b)
    if not A or not B:
        return False
    overlap = len(A & B)
    frac = overlap / max(1, min(len(A), len(B)))
    return frac > 0.6  

@app.get("/next-question")
def next_question(session_id: str, persona: str = None):
    session = load_session(session_id)
    if not session:
        raise HTTPException(status_code=404, detail="Session not found")

    if session["current_index"] >= session["num_questions"]:
        return {"message": "Interview complete", "question": None}

    asked_texts = [q["question_text"] for q in session["questions"]]

    payload = {
        "role": session["role"],
        "level": session["level"],
        "intent": "generate_interview_question",
        "already_asked": asked_texts,
        "persona": persona or session["persona"]
    }

    messages = []

    
    role_key = session["role"].lower().replace(" ", "_")
    role_info = ROLE_TEMPLATES.get(role_key)
    if role_info:
        messages.append({
            "role": "system",
            "content": f"Role: {role_info.get('display_name')}. Guidance: {role_info.get('hint')}"
        })

    persona_key = (persona or session.get("persona", "efficient")).lower()
    persona_info = PERSONA_TEMPLATES.get(persona_key)
    if persona_info:
        messages.append({
            "role": "system",
            "content": f"Persona style: {persona_info.get('description')}"
        })

   
    messages.append({"role": "system", "content": INTERVIEWER_PROMPT})
    messages.append({"role": "user", "content": json.dumps(payload)})



    raw = call_llm(messages, temperature=0.2, max_tokens=400)


    try:
        qobj = json.loads(raw)
    except:
        qobj = {
            "question_id": str(uuid.uuid4())[:8],
            "question_text": raw.strip(),
            "expected_points": [],
            "difficulty": "medium",
            "hints": []
        }

    qobj["question_id"] = qobj.get("question_id", str(uuid.uuid4())[:8])
    qobj["expected_points"] = qobj.get("expected_points", [])
    qobj["hints"] = qobj.get("hints", [])

   
    for prev in asked_texts:
        if _is_similar(prev, qobj["question_text"]):
            messages.append({"role": "assistant", "content": "That question was too similar. Generate a different one."})
            raw2 = call_llm(messages, temperature=0.2, max_tokens=400)
            try:
                qobj = json.loads(raw2)
                qobj["question_id"] = qobj.get("question_id", str(uuid.uuid4())[:8])
                break
            except:
                break

    session["questions"].append({
        "question_id": qobj["question_id"],
        "question_text": qobj["question_text"],
        "expected_points": qobj["expected_points"],
        "difficulty": qobj["difficulty"],
        "hints": qobj["hints"],
        "user_answer": None,
        "score": None,
        "feedback": None,
        "covered_points": [],
        "missing_points": [],
        "role": session["role"],
        "persona": payload["persona"]
    })

    session["current_index"] += 1
    save_session(session_id, session)

    return {"question": qobj}

@app.post("/submit-answer")
def submit_answer(req: SubmitAnswerRequest):
    session = load_session(req.session_id)
    if not session:
        raise HTTPException(status_code=404, detail="Session not found")

    question = next((q for q in session["questions"] if q["question_id"] == req.question_id), None)
    if not question:
        raise HTTPException(status_code=404, detail="Question not found")

    question["user_answer"] = req.answer_text

    scoring_payload = {
        "role": session["role"],
        "level": session["level"],
        "question_text": question["question_text"],
        "expected_points": question["expected_points"],
        "user_answer": req.answer_text
    }

    messages = [
        {"role": "system", "content": SCORING_PROMPT},
        {"role": "user", "content": json.dumps(scoring_payload)}
    ]

    raw_score = call_llm(messages, temperature=0.0, max_tokens=500)

    try:
        scoring = json.loads(raw_score)
    except:
        scoring = {
            "score": 5,
            "confidence": 0.5,
            "covered_points": [],
            "missing_points": question["expected_points"],
            "feedback": "Unable to parse scoring output.",
            "suggested_practice": []
        }

    question.update({
        "score": scoring["score"],
        "confidence": scoring.get("confidence"),
        "covered_points": scoring.get("covered_points", []),
        "missing_points": scoring.get("missing_points", []),
        "feedback": scoring.get("feedback", "")
    })

    followup_question = None

    if len(question["missing_points"]) >= 2 or scoring["score"] <= 5:
        followup_prompt = (
            f"Original question: {question['question_text']}\n"
            f"Expected points: {question['expected_points']}\n"
            f"User answer: {req.answer_text}\n"
            "Generate ONE follow-up question only."
        )

        followup_raw = call_llm([
            {"role": "system", "content": "You are an interviewer. Give only a follow-up question."},
            {"role": "user", "content": followup_prompt},
        ], temperature=0.2, max_tokens=150)

        followup_question = {
            "question_id": str(uuid.uuid4())[:8],
            "question_text": followup_raw.strip(),
            "expected_points": [],
            "difficulty": "followup",
            "hints": [],
            "user_answer": None,
            "score": None,
            "feedback": None,
        }

        session["questions"].append(followup_question)
     
        save_session(req.session_id, session)

    save_session(req.session_id, session)
    return {"scoring": scoring, "followup": followup_question}

@app.get("/report")
def report(session_id: str):
    session = load_session(session_id)
    if not session:
        raise HTTPException(status_code=404, detail="Session not found")

    total = sum([q.get("score") or 0 for q in session["questions"]])
    count = len(session["questions"]) or 1

    strengths = [q["question_text"] for q in session["questions"] if (q.get("score") or 0) >= 7]
    weaknesses = [q["question_text"] for q in session["questions"] if (q.get("score") or 0) < 7]

    return {
        "report": {
            "session_id": session_id,
            "user_name": session["user_name"],
            "role": session["role"],
            "level": session["level"],
            "average_score": round(total / count, 2),
            "strengths": strengths,
            "weaknesses": weaknesses,
            "questions": session["questions"],
        }
    }
