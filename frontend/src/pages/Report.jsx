import { useEffect, useState } from "react";
import { getReport } from "../services/api";

export default function Report({ sessionId }) {
  const [report, setReport] = useState(null);

  useEffect(() => {
    if (!sessionId) return;
    getReport(sessionId).then((res) => setReport(res.report));
  }, [sessionId]);

  if (!report) return <div className="p-6">Loading report...</div>;

  return (
    <div className="max-w-4xl mx-auto p-6">
      <h2 className="text-2xl font-bold mb-4">Interview Report</h2>
      <div>
        Average Score: <strong>{report.average_score}</strong>
      </div>

      <h3 className="mt-4 font-semibold">Strengths</h3>
      <ul className="list-disc ml-6">
        {report.strengths.map((s, i) => (
          <li key={i}>{s}</li>
        ))}
      </ul>

      <h3 className="mt-4 font-semibold">Weaknesses</h3>
      <ul className="list-disc ml-6">
        {report.weaknesses.map((w, i) => (
          <li key={i}>{w}</li>
        ))}
      </ul>
    </div>
  );
}
