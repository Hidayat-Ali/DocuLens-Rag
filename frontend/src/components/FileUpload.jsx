import { useRef, useState } from "react";

function FileUpload({ onUpload, uploading }) {
  const fileInputRef = useRef(null);
  const [selectedFile, setSelectedFile] = useState(null);
  const [error, setError] = useState("");

  function handleFileChange(event) {
    const file = event.target.files[0];

    if (!file) return;

    setError("");

    const isPdf =
      file.type === "application/pdf" ||
      file.name.toLowerCase().endsWith(".pdf");

    if (!isPdf) {
      setError("Please select a PDF file.");
      setSelectedFile(null);
      event.target.value = "";
      return;
    }

    setSelectedFile(file);
  }

  async function handleUpload() {
    if (!selectedFile) return;

    try {
      await onUpload(selectedFile);
      setSelectedFile(null);

      if (fileInputRef.current) {
        fileInputRef.current.value = "";
      }
    } catch {
      // The parent component displays the upload error.
    }
  }

  return (
    <div className="upload-card">
      <div className="upload-icon">↑</div>

      <h3>Upload your document</h3>

      <p>Select a PDF document to add it to your knowledge base.</p>

      <input
        ref={fileInputRef}
        type="file"
        accept=".pdf,application/pdf"
        onChange={handleFileChange}
        hidden
      />

      <button
        className="browse-button"
        onClick={() => fileInputRef.current.click()}
        disabled={uploading}
      >
        Choose PDF
      </button>

      {selectedFile && (
        <div className="selected-file">
          <span className="pdf-icon">PDF</span>
          <span>{selectedFile.name}</span>
        </div>
      )}

      {error && <p className="error-text">{error}</p>}

      {selectedFile && (
        <button
          className="upload-button"
          onClick={handleUpload}
          disabled={uploading}
        >
          {uploading ? "Uploading..." : "Upload document"}
        </button>
      )}

      <small>PDF files only</small>
    </div>
  );
}

export default FileUpload;
