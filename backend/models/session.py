from pydantic import BaseModel
from typing import Optional

class StartSessionRequest(BaseModel):
    user_name: str
    role: str
    level: str
    num_questions: int = 5
    persona: Optional[str] = None

class SubmitAnswerRequest(BaseModel):
    session_id: str
    question_id: str
    answer_text: str
    time_taken: Optional[int] = 0
