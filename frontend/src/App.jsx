import { useState } from "react";
import Sidebar from "./components/Sidebar";
import ChatWindow from "./components/ChatWindow";
import "./App.css";

const API_BASE_URL =
  import.meta.env.VITE_API_BASE_URL || "http://localhost:8000";

function App() {
  const [documents, setDocuments] = useState([]);
  const [messages, setMessages] = useState([]);
  const [loading, setLoading] = useState(false);
  const [uploading, setUploading] = useState(false);
  const [error, setError] = useState("");

  async function handleUpload(file) {
    setUploading(true);
    setError("");

    try {
      const formData = new FormData();
      formData.append("file", file);

      const response = await fetch(`${API_BASE_URL}/upload`, {
        method: "POST",
        body: formData,
      });

      const data = await response.json().catch(() => ({}));

      if (!response.ok) {
        throw new Error(data.detail || "Document upload failed.");
      }

      const newDocument = {
        id: crypto.randomUUID(),
        name: data.filename || file.name,
      };

      setDocuments((previous) => [...previous, newDocument]);

      setMessages((previous) => [
        ...previous,
        {
          id: crypto.randomUUID(),
          role: "assistant",
          content: `Successfully uploaded "${newDocument.name}". You can now ask questions about your documents.`,
        },
      ]);
    } catch (err) {
      setError(err.message || "Unable to upload the document.");
      throw err;
    } finally {
      setUploading(false);
    }
  }

  async function handleSend(question) {
    setError("");
    setLoading(true);

    const userMessage = {
      id: crypto.randomUUID(),
      role: "user",
      content: question,
    };

    setMessages((previous) => [...previous, userMessage]);

    try {
      const response = await fetch(`${API_BASE_URL}/ask`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({ question }),
      });

      const data = await response.json().catch(() => ({}));

      if (!response.ok) {
        throw new Error(data.detail || "Unable to generate an answer.");
      }

      setMessages((previous) => [
        ...previous,
        {
          id: crypto.randomUUID(),
          role: "assistant",
          content: data.answer,
        },
      ]);
    } catch (err) {
      setError(err.message || "Something went wrong.");

      setMessages((previous) => [
        ...previous,
        {
          id: crypto.randomUUID(),
          role: "assistant",
          content:
            "Sorry, I could not process your question. Please try again.",
        },
      ]);
    } finally {
      setLoading(false);
    }
  }

  function handleNewChat() {
    setMessages([]);
    setError("");
  }

  function handleSelectFile(document) {
    setMessages([
      {
        id: crypto.randomUUID(),
        role: "assistant",
        content: `"${document.name}" is in your workspace. You can ask questions about your uploaded documents.`,
      },
    ]);

    setError("");
  }

  return (
    <div className="app-container">
      <Sidebar
        documents={documents}
        onNewChat={handleNewChat}
        onSelectFile={handleSelectFile}
        onUpload={handleUpload}
        uploading={uploading}
      />

      <ChatWindow
        messages={messages}
        documents={documents}
        loading={loading}
        onSend={handleSend}
        error={error}
      />
    </div>
  );
}

export default App;
