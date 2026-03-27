"use client";

import { useState, useEffect } from "react";

export default function HistoryPanel({ onSelect, refreshTrigger }) {
  const [history, setHistory] = useState([]);
  const [isOpen, setIsOpen] = useState(false);
  const [loading, setLoading] = useState(false);

  const fetchHistory = async () => {
    setLoading(true);
    try {
      const res = await fetch("/api/history/");
      if (res.ok) {
        const data = await res.json();
        setHistory(data);
      }
    } catch {
      // Silently fail — history is optional
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    if (isOpen) fetchHistory();
  }, [isOpen, refreshTrigger]);

  const formatDate = (dateStr) => {
    const date = new Date(dateStr);
    return date.toLocaleDateString("en-US", {
      month: "short",
      day: "numeric",
      hour: "2-digit",
      minute: "2-digit",
    });
  };

  const modeLabels = {
    senior_engineer: "Senior Engineer",
    debugging: "Debugging",
    system_design: "System Design",
    code_review: "Code Review",
    general_writing: "Writing",
  };

  return (
    <div className="history-section" id="history-section">
      <button
        className="history-toggle"
        onClick={() => setIsOpen(!isOpen)}
        id="history-toggle"
      >
        <span></span>
        Prompt History
        {history.length > 0 && (
          <span style={{ color: "var(--text-muted)", fontSize: "0.75rem" }}>
            ({history.length})
          </span>
        )}
        <span className={`chevron ${isOpen ? "open" : ""}`}>▾</span>
      </button>

      {isOpen && (
        <div className="history-list">
          {loading && (
            <div className="history-empty">Loading...</div>
          )}
          {!loading && history.length === 0 && (
            <div className="history-empty">
              No saved prompts yet. Enhance and save a prompt to see it here.
            </div>
          )}
          {!loading &&
            history.map((item) => (
              <div
                key={item.id}
                className="history-item"
                onClick={() => onSelect(item)}
                role="button"
                tabIndex={0}
              >
                <div className="history-item-header">
                  <span className="history-item-mode">
                    {modeLabels[item.mode] || item.mode}
                  </span>
                  <span className="history-item-date">
                    {formatDate(item.created_at)}
                  </span>
                </div>
                <div className="history-item-text">
                  {item.original_prompt}
                </div>
              </div>
            ))}
        </div>
      )}
    </div>
  );
}
