# TS-Helper Frontend

React + TypeScript web interface for the TS-Helper control systems analysis tool. Communicates with the Python/FastAPI backend to perform symbolic and numerical analysis of transfer functions.

## Tech Stack

- **React 18** with TypeScript
- **Vite** for development and builds
- **Tailwind CSS** with dark mode support (`class` strategy)
- **Plotly.js** (via `react-plotly.js`) for interactive graphs
- **KaTeX** for LaTeX math rendering

## Setup

```bash
npm install
npm run dev
```

The dev server starts at `http://localhost:5173`. The backend must be running at `http://localhost:8000` (see root README).

## Build

```bash
npm run build
```

Output is written to `dist/`.

## Project Structure

```
src/
  App.tsx                    # Root component with dark mode toggle
  main.tsx                   # Entry point, KaTeX CSS import
  index.css                  # Tailwind base, animations, dark overrides
  components/
    AnalysisResults.tsx      # Main UI: input tabs, sidebar nav, step rendering
    StepResponsePlot.tsx     # Step/impulse response (Plotly)
    BodePlot.tsx             # Bode magnitude + phase (Plotly)
    NyquistPlot.tsx          # Nyquist diagram (Plotly)
    PzMapPlot.tsx            # Pole-zero map (Plotly)
    RootLocusPlot.tsx        # Root locus (Plotly)
  services/
    api.ts                   # Axios client for backend /analyze endpoint
  types/
    analysis.ts              # TypeScript types matching backend DTOs
    katex.d.ts               # KaTeX type declarations
  utils/
    latex.ts                 # KaTeX rendering helpers (renderLatex, renderMixedLatex)
    converters.ts            # ODE-to-TF and block-diagram-to-TF converters
    plotTheme.ts             # Shared Plotly dark/light theme utilities
```

## Input Modes

1. **MATLAB / tf()** — direct transfer function definition (e.g., `H = tf([2 1], [1 5 6])`)
2. **Differential Equation** — ODE input converted to TF via Laplace transform client-side
3. **Block Diagram** — define blocks and topology (negative feedback, series, parallel), converted to TF client-side

Modes 2 and 3 show conversion steps with LaTeX before sending the resulting `tf()` code to the backend.

## Dark Mode

Dark mode is toggled via a floating button (top-right corner). The preference is persisted in `localStorage` and defaults to the system color scheme. All components, including Plotly charts and KaTeX formulas, adapt to the current theme.

## Scripts

| Command | Description |
|---------|-------------|
| `npm run dev` | Start Vite dev server with HMR |
| `npm run build` | Production build to `dist/` |
| `npm run preview` | Preview production build locally |
| `npm run lint` | Run ESLint |
