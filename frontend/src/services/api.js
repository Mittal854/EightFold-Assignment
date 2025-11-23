const API_BASE = import.meta.env.VITE_API_BASE_URL || "http://localhost:8000";

export async function startSession(payload) {
  const res = await fetch(`${API_BASE}/start-session`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
  return res.json();
}

export async function getNextQuestion(sessionId, persona) {
  const res = await fetch(
    `${API_BASE}/next-question?session_id=${sessionId}&persona=${persona}`
  );
  return res.json();
}


export async function submitAnswer(payload) {
  const res = await fetch(`${API_BASE}/submit-answer`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
  return res.json();
}

export async function getReport(sessionId) {
  const res = await fetch(`${API_BASE}/report?session_id=${sessionId}`);
  return res.json();
}
