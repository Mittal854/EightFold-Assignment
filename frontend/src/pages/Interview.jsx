import { useState } from "react";
import { submitAnswer, getNextQuestion } from "../services/api";
import ChatWindow from "../components/ChatWindow";

export default function Interview({
  sessionId,
  firstQuestion,
  persona,
  onFinish,
}) {
  const [messages, setMessages] = useState([
    { from: "interviewer", text: firstQuestion.question_text },
  ]);
  const [currentQuestion, setCurrentQuestion] = useState(firstQuestion);
  const [answer, setAnswer] = useState("");

  async function handleSubmit() {
    if (!answer.trim()) return;

    setMessages((prev) => [...prev, { from: "user", text: answer }]);


    const result = await submitAnswer({
      session_id: sessionId,
      question_id: currentQuestion.question_id,
      answer_text: answer,
      time_taken: 20,
    });

    setMessages((prev) => [
      ...prev,
      {
        from: "interviewer",
        text: `Score: ${result.scoring.score}\nFeedback: ${result.scoring.feedback}`,
      },
    ]);

    setAnswer("");
    
    if (result.followup) {
      setMessages((prev) => [
        ...prev,
        { from: "interviewer", text: result.followup.question_text },
      ]);

      setCurrentQuestion(result.followup);
      return;
    }

    const next = await getNextQuestion(sessionId, persona);

    if (!next.question) {
      setMessages((prev) => [
        ...prev,
        { from: "interviewer", text: "Interview completed!" },
      ]);
      setTimeout(() => onFinish(), 500);
      return;
    }


    setCurrentQuestion(next.question);

    setMessages((prev) => [
      ...prev,
      { from: "interviewer", text: next.question.question_text },
    ]);
  }

  return (
    <div className="max-w-4xl mx-auto p-6">
      <header className="mb-4">
        <h2 className="text-xl font-bold">Interview — Persona: {persona}</h2>
      </header>

      <ChatWindow messages={messages} />

      <textarea
        rows="4"
        className="w-full border mt-4 p-2"
        placeholder="Type your answer..."
        value={answer}
        onChange={(e) => setAnswer(e.target.value)}
      />

      <button
        className="bg-blue-600 text-white px-4 py-2 mt-2 rounded"
        onClick={handleSubmit}>
        Submit Answer
      </button>
    </div>
  );
}
