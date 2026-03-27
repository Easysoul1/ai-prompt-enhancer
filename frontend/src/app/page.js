import PromptEnhancer from "./components/PromptEnhancer";

export default function Home() {
  return (
    <div className="app-container">
      <header className="app-header">
        <div className="app-logo">
          <div className="app-logo-icon">✨</div>
          <h1 className="app-title">Prompt Enhancer</h1>
        </div>
        <p className="app-subtitle">
          Transform vague ideas into structured, professional-grade AI prompts
          through multi-step refinement
        </p>
      </header>

      <main>
        <PromptEnhancer />
      </main>
    </div>
  );
}
