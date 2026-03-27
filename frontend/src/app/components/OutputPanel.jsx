"use client";

import { useState } from "react";

export default function OutputPanel({ enhancedPrompt, originalPrompt, mode }) {
  const [copied, setCopied] = useState(false);
  const [saved, setSaved] = useState(false);
  const [saveError, setSaveError] = useState("");

  const handleCopy = async () => {
    try {
      await navigator.clipboard.writeText(enhancedPrompt);
      setCopied(true);
      setTimeout(() => setCopied(false), 2000);
    } catch {
      // Fallback for older browsers
      const textarea = document.createElement("textarea");
      textarea.value = enhancedPrompt;
      document.body.appendChild(textarea);
      textarea.select();
      document.execCommand("copy");
      document.body.removeChild(textarea);
      setCopied(true);
      setTimeout(() => setCopied(false), 2000);
    }
  };

  const handleSave = async () => {
    setSaveError("");
    try {
      const res = await fetch("/api/save/", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          original_prompt: originalPrompt,
          enhanced_prompt: enhancedPrompt,
          mode,
        }),
      });

      if (!res.ok) throw new Error("Failed to save");

      setSaved(true);
      setTimeout(() => setSaved(false), 2500);
    } catch {
      setSaveError("Could not save. Is the backend running?");
      setTimeout(() => setSaveError(""), 3000);
    }
  };

  return (
    <div className="output-section" id="output-panel">
      <div className="output-header">
        <div className="section-label" style={{ marginBottom: 0 }}>
          <span className="icon"></span>
          Enhanced Prompt
        </div>
        <div style={{ display: "flex", gap: "0.5rem" }}>
          <button
            className={`btn-save ${saved ? "saved" : ""}`}
            onClick={handleSave}
            id="save-btn"
          >
            {saved ? "✓ Saved" : " Save"}
          </button>
          <button
            className={`btn-copy ${copied ? "copied" : ""}`}
            onClick={handleCopy}
            id="copy-btn"
          >
            {copied ? "✓ Copied!" : " Copy"}
          </button>
        </div>
      </div>
      {saveError && (
        <div className="error-message" style={{ marginTop: 0, marginBottom: "0.75rem" }}>
          <span className="error-icon"></span>
          {saveError}
        </div>
      )}
      <div className="output-content" id="enhanced-output">
        {enhancedPrompt}
      </div>
    </div>
  );
}
