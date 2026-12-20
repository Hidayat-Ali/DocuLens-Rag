import FileUpload from "./FileUpload";

function Sidebar({ documents, onNewChat, onSelectFile, onUpload, uploading }) {
  return (
    <aside className="sidebar">
      <div className="brand">
        <div className="brand-icon">D</div>
        <h2>DocuLens</h2>
      </div>

      <button className="new-chat-button" onClick={onNewChat}>
        + New Chat
      </button>

      <div className="sidebar-section">
        <h3>WORKSPACE</h3>

        <div className="sidebar-link active">
          <span>◫</span> Documents
        </div>

        <div className="sidebar-link">
          <span>◷</span> Chat History
        </div>
      </div>

      <div className="document-section">
        <h3>YOUR DOCUMENTS ({documents.length})</h3>

        {documents.length === 0 ? (
          <p className="empty-documents">No documents uploaded yet</p>
        ) : (
          documents.map((document) => (
            <button
              className="document-item"
              key={document.id}
              onClick={() => onSelectFile(document)}
              title={document.name}
            >
              <span className="pdf-icon">PDF</span>
              <span className="document-name">{document.name}</span>
            </button>
          ))
        )}
      </div>

      <div className="sidebar-upload">
        <FileUpload onUpload={onUpload} uploading={uploading} />
      </div>

      <div className="sidebar-footer">
        <span className="status-dot"></span>
        DocuLens RAG v1.0
      </div>
    </aside>
  );
}

export default Sidebar;
