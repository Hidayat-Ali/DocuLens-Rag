import { useState } from "react";

function ChatInput({ onSend, loading, disabled }) {
  const [question, setQuestion] = useState("");

  async function handleSubmit(event) {
    event.preventDefault();

    const trimmedQuestion = question.trim();

    if (!trimmedQuestion || loading || disabled) return;

    await onSend(trimmedQuestion);
    setQuestion("");
  }

  return (
    <form className="chat-input-container" onSubmit={handleSubmit}>
      <input
        type="text"
        placeholder={
          disabled
            ? "Upload a PDF before asking questions..."
            : "Ask something about your documents..."
        }
        value={question}
        onChange={(event) => setQuestion(event.target.value)}
        disabled={disabled || loading}
      />

      <button type="submit" disabled={!question.trim() || loading || disabled}>
        {loading ? "Thinking..." : "Send ↑"}
      </button>
    </form>
  );
}

export default ChatInput;
