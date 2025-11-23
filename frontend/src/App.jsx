import { useState } from "react";
import Home from "./pages/Home";
import Interview from "./pages/Interview";
import Report from "./pages/Report";

export default function App() {
  const [sessionId, setSessionId] = useState(null);
  const [firstQuestion, setFirstQuestion] = useState(null);
  const [persona, setPersona] = useState("efficient");
  const [showReport, setShowReport] = useState(false);

  function handleStart(id, question, personaChoice) {
    setSessionId(id);
    setFirstQuestion(question);
    setPersona(personaChoice);
    setShowReport(false);
  }

  function handleFinish() {
    setShowReport(true);
  }

  if (showReport) {
    return <Report sessionId={sessionId} />;
  }

  if (!sessionId || !firstQuestion) {
    return <Home onStart={handleStart} />;
  }

  return (
    <Interview
      sessionId={sessionId}
      firstQuestion={firstQuestion}
      persona={persona}
      onFinish={handleFinish}
    />
  );
}
