import "./globals.css";

export const metadata = {
  title: "AI Prompt Enhancer — Transform Your Prompts",
  description:
    "Turn vague ideas into structured, professional-grade AI prompts. Powered by multi-step AI refinement.",
};

export default function RootLayout({ children }) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}
