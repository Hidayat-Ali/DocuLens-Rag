import Message from "./Message";
import ChatInput from "./ChatInput";

function ChatWindow({ messages, documents, loading, onSend, error }) {
  const hasMessages = messages.length > 0;

  return (
    <main className="main-content">
      <header className="top-header">
        <div>
          <h3>Document Assistant</h3>
          <p>Ask questions about your documents</p>
        </div>

        <div className="ai-status">
          <span className="status-dot"></span>
          AI Powered
        </div>
      </header>

      <section className="chat-area">
        {!hasMessages ? (
          <div className="welcome-container">
            <div className="welcome-icon">✦</div>

            <h1>Welcome to DocuLens</h1>

            <p>
              Your intelligent document assistant. Upload a PDF using the
              sidebar and start asking questions.
            </p>

            {documents.length === 0 ? (
              <p className="document-count">
                Upload your first PDF to get started.
              </p>
            ) : (
              <p className="document-count">
                {documents.length} document(s) in your workspace. You can now
                ask questions.
              </p>
            )}
          </div>
        ) : (
          <div className="messages-container">
            {messages.map((message) => (
              <Message key={message.id} message={message} />
            ))}

            {loading && (
              <div className="typing-indicator">DocuLens AI is thinking...</div>
            )}
          </div>
        )}
      </section>

      {error && <div className="global-error">{error}</div>}

      <footer className="chat-footer">
        <ChatInput
          onSend={onSend}
          loading={loading}
          disabled={documents.length === 0}
        />

        <p className="footer-note">
          DocuLens AI can make mistakes. Verify important information.
        </p>
      </footer>
    </main>
  );
}

export default ChatWindow;
