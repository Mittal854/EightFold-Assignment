export default function MessageBubble({ from, text }) {
  const isUser = from === "user";
  return (
    <div className={`mb-3 flex ${isUser ? "justify-end" : "justify-start"}`}>
      <div
        className={`${
          isUser ? "bg-blue-600 text-white" : "bg-gray-100 text-gray-900"
        } p-3 rounded-lg max-w-[75%] whitespace-pre-wrap`}>
        <div className="text-sm">{text}</div>
      </div>
    </div>
  );
}
