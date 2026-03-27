"use client";

import { useState } from "react";
import ModeSelector from "./ModeSelector";
import OutputPanel from "./OutputPanel";
import HistoryPanel from "./HistoryPanel";

const MAX_CHARS = 5000;

export default function PromptEnhancer() {
  const [prompt, setPrompt] = useState("");
  const [mode, setMode] = useState("senior_engineer");
  const [enhancedPrompt, setEnhancedPrompt] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [historyRefresh, setHistoryRefresh] = useState(0);

  const canSubmit = prompt.trim().length >= 3 && prompt.length <= MAX_CHARS && !loading;

  const handleEnhance = async () => {
    if (!canSubmit) return;

    setLoading(true);
    setError("");
    setEnhancedPrompt("");

    try {
      const res = await fetch("/api/enhance", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ prompt: prompt.trim(), mode }),
      });

      const data = await res.json();

      if (!res.ok) {
        throw new Error(data.error || `Request failed (${res.status})`);
      }

      setEnhancedPrompt(data.enhanced_prompt);
    } catch (err) {
      setError(
        err.message === "Failed to fetch"
          ? "Could not connect to the server. Make sure the backend is running on port 8000."
          : err.message
      );
    } finally {
      setLoading(false);
    }
  };

  const handleHistorySelect = (item) => {
    setPrompt(item.original_prompt);
    setMode(item.mode);
    setEnhancedPrompt(item.enhanced_prompt);
  };

  const handleKeyDown = (e) => {
    if (e.key === "Enter" && (e.ctrlKey || e.metaKey) && canSubmit) {
      handleEnhance();
    }
  };

  const charCountClass =
    prompt.length > MAX_CHARS
      ? "error"
      : prompt.length > MAX_CHARS * 0.9
      ? "warn"
      : "";

  return (
    <>
      <div className="glass-card">
        <ModeSelector selectedMode={mode} onSelect={setMode} />

        <div className="section-label">
          <span className="icon"></span>
          Your Prompt
        </div>
        <textarea
          className="prompt-textarea"
          placeholder="Type your raw prompt here... e.g. 'make a login page' or 'fix my api not working'"
          value={prompt}
          onChange={(e) => setPrompt(e.target.value)}
          onKeyDown={handleKeyDown}
          maxLength={MAX_CHARS + 100}
          id="prompt-input"
        />
        <div className={`char-count ${charCountClass}`}>
          {prompt.length > 0 && `${prompt.length} / ${MAX_CHARS}`}
          {prompt.length === 0 && "Ctrl+Enter to submit"}
        </div>

        <button
          className="btn-enhance"
          onClick={handleEnhance}
          disabled={!canSubmit}
          id="enhance-btn"
        >
          {loading ? (
            <>
              <span className="spinner" style={{ width: 18, height: 18, borderWidth: 2 }} />
              Enhancing...
            </>
          ) : (
            <>
              <span className="btn-icon">⚡</span>
              Enhance Prompt
            </>
          )}
        </button>

        {error && (
          <div className="error-message">
            <span className="error-icon"></span>
            <span>{error}</span>
          </div>
        )}
      </div>

      {loading && !enhancedPrompt && (
        <div className="glass-card" style={{ marginTop: "1.5rem" }}>
          <div className="loading-container">
            <div className="spinner" />
            <div className="loading-text">
              Running 3-step AI refinement pipeline
            </div>
            <div className="loading-step">
              Enhance → Critique → Refine
            </div>
          </div>
        </div>
      )}

      {enhancedPrompt && (
        <div className="glass-card" style={{ marginTop: "1.5rem" }}>
          <OutputPanel
            enhancedPrompt={enhancedPrompt}
            originalPrompt={prompt}
            mode={mode}
          />
        </div>
      )}

      <HistoryPanel
        onSelect={handleHistorySelect}
        refreshTrigger={historyRefresh}
      />
    </>
  );
}
