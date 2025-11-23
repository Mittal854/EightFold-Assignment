import MessageBubble from "./MessageBubble";

export default function ChatWindow({ messages }) {
  return (
    <div className="bg-white shadow rounded p-4 h-[60vh] overflow-y-auto">
      {messages.map((m, i) => (
        <div
          key={i}
          className={`mb-3 flex ${
            m.from === "user" ? "justify-end" : "justify-start"
          }`}>
          <div
            className={`${
              m.from === "user"
                ? "bg-blue-600 text-white"
                : "bg-gray-100 text-gray-900"
            } p-3 rounded-lg max-w-[75%] whitespace-pre-wrap`}>
            <div className="text-sm">{m.text}</div>
          </div>
        </div>
      ))}
    </div>
  );
}

