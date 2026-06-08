/**
 * Shared Plotly layout settings for dark/light mode.
 * Reads the current theme from the <html> element's class list.
 */

export function getPlotColors(dark: boolean) {
  return {
    bg: dark ? '#111827' : '#fafafa',
    paper: 'transparent',
    text: dark ? '#e2e8f0' : '#1f2937',
    grid: dark ? '#334155' : '#e5e7eb',
    axis: dark ? '#94a3b8' : '#6b7280',
    line1: dark ? '#60a5fa' : '#2563eb',
    line2: dark ? '#f87171' : '#dc2626',
    line3: dark ? '#34d399' : '#059669',
    line4: dark ? '#fbbf24' : '#d97706',
    marker1: dark ? '#3b82f6' : '#2563eb',
    marker2: dark ? '#ef4444' : '#dc2626',
  };
}

export function basePlotLayout(title: string, dark: boolean) {
  const c = getPlotColors(dark);
  return {
    title: { text: title, font: { color: c.text, size: 14 } },
    plot_bgcolor: c.bg,
    paper_bgcolor: c.paper,
    font: { color: c.text },
    margin: { t: 40, r: 20, b: 50, l: 60 },
    height: 350,
  };
}

export function axisStyle(label: string, dark: boolean) {
  const c = getPlotColors(dark);
  return {
    title: { text: label, font: { color: c.text } },
    gridcolor: c.grid,
    zerolinecolor: c.grid,
    tickfont: { color: c.axis },
  };
}

export const plotConfig = {
  responsive: true,
  displayModeBar: true,
  modeBarButtonsToRemove: ['lasso2d', 'select2d'] as any[],
  displaylogo: false,
};
