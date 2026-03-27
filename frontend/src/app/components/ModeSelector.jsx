"use client";

const MODES = [
  { id: "senior_engineer", label: "Senior Engineer", icon: "" },
  { id: "debugging", label: "Debugging", icon: "" },
  { id: "system_design", label: "System Design", icon: "" },
  { id: "code_review", label: "Code Review", icon: "" },
  { id: "general_writing", label: "General Writing", icon: "" },
];

export default function ModeSelector({ selectedMode, onSelect }) {
  return (
    <div>
      <div className="section-label">
        <span className="icon"></span>
        Enhancement Mode
      </div>
      <div className="mode-selector-grid">
        {MODES.map((mode) => (
          <button
            key={mode.id}
            className={`mode-chip ${selectedMode === mode.id ? "active" : ""}`}
            onClick={() => onSelect(mode.id)}
            type="button"
            id={`mode-${mode.id}`}
          >
            <span className="mode-icon">{mode.icon}</span>
            {mode.label}
          </button>
        ))}
      </div>
    </div>
  );
}
