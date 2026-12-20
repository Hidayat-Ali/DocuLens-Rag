function Message({ message }) {
  const isUser = message.role === "user";

  return (
    <div className={`message-row ${isUser ? "user-row" : "assistant-row"}`}>
      {!isUser && <div className="avatar assistant-avatar">D</div>}

      <div
        className={`message-bubble ${isUser ? "user-bubble" : "assistant-bubble"}`}
      >
        {!isUser && <span className="message-label">DocuLens AI</span>}
        <p>{message.content}</p>
      </div>

      {isUser && <div className="avatar user-avatar">You</div>}
    </div>
  );
}

export default Message;
