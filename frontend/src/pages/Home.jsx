import { useState } from "react";
import { startSession, getNextQuestion } from "../services/api";

export default function Home({ onStart }) {
  const [userName, setUserName] = useState("");
  const [role, setRole] = useState("Frontend Developer");
  const [level, setLevel] = useState("junior");
  const [persona, setPersona] = useState("efficient");

  async function handleStart() {
    const session = await startSession({
      user_name: userName || "Candidate",
      role,
      level,
      num_questions: 3,
      persona,
    });

    const q = await getNextQuestion(session.session_id, persona);
    onStart(session.session_id, q.question, persona);

  }

  return (
    <div className="max-w-3xl mx-auto p-6">
      <h1 className="text-3xl font-bold mb-4">Interview Practice Partner</h1>

      <label className="block mb-2">Your name</label>
      <input
        className="border p-2 w-full mb-4"
        value={userName}
        onChange={(e) => setUserName(e.target.value)}
      />

      <div className="grid grid-cols-2 gap-4">
        <div>
          <label className="block mb-2">Role</label>
          <select
            className="border p-2 w-full"
            value={role}
            onChange={(e) => setRole(e.target.value)}>
            
            <option>Frontend Developer</option>
            <option>Backend Developer</option>
            <option>Full Stack Engineer</option>
            <option>SDE Intern</option>
            <option>Data Engineer</option>
            <option>Machine Learning Engineer</option>
            <option>Mobile App Developer</option>
            <option>DevOps Engineer</option>
            <option>QA Automation Engineer</option>
            <option>Product Manager</option>
            <option>Sales Executive</option>
            <option>Customer Support Representative</option>
            <option>Account Manager</option>
            <option>HR Associate</option>
            <option>Marketing Intern</option>
            <option>Finance Analyst</option>
            <option>Retail Store Associate</option>
            <option>Cashier</option>
            <option>Hospitality Staff</option>
            <option>Telecaller</option>
            <option>UX Designer</option>
            <option>Data Analyst</option>
            <option>Security Engineer</option>
            <option>System Design Engineer</option>
          </select>
        </div>

        <div>
          <label className="block mb-2">Level</label>
          <select
            className="border p-2 w-full"
            value={level}
            onChange={(e) => setLevel(e.target.value)}>
            <option>junior</option>
            <option>mid</option>
            <option>senior</option>
          </select>

          <label className="block mt-4 mb-2">Persona</label>
          <select
            className="border p-2 w-full"
            value={persona}
            onChange={(e) => setPersona(e.target.value)}>
            <option value="efficient">Efficient</option>
            <option value="confused">Confused</option>
            <option value="chatty">Chatty</option>
            <option value="edge">Edge-case</option>
            <option value="stern">Stern</option>
          </select>
        </div>
      </div>

      <div className="mt-6">
        <button
          className="bg-blue-600 text-white px-4 py-2 rounded"
          onClick={handleStart}>
          Start Interview
        </button>
      </div>
    </div>
  );
}
