import katex from 'katex';

/**
 * Render a LaTeX string to HTML using KaTeX.
 * Handles both display-mode ($$...$$) and inline ($...$) math.
 */
export function renderLatex(latex: string, displayMode = false): string {
  try {
    return katex.renderToString(latex, {
      displayMode,
      throwOnError: false,
      trust: true,
      strict: false,
    });
  } catch {
    return `<span class="text-red-500">${latex}</span>`;
  }
}

/**
 * Render a text string that may contain inline $...$ and display $$...$$ LaTeX.
 * Returns HTML with rendered math.
 */
export function renderMixedLatex(text: string): string {
  // First handle display math $$...$$
  let result = text.replace(/\$\$(.+?)\$\$/g, (_match, latex) => {
    return renderLatex(latex, true);
  });
  // Then handle inline math $...$
  result = result.replace(/\$(.+?)\$/g, (_match, latex) => {
    return renderLatex(latex, false);
  });
  // Handle **bold** markdown
  result = result.replace(/\*\*(.+?)\*\*/g, '<strong>$1</strong>');
  return result;
}
