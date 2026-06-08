import Plot from 'react-plotly.js';
import type { StepResponseData, ImpulseResponseData } from '../types/analysis';
import { getPlotColors, basePlotLayout, axisStyle, plotConfig } from '../utils/plotTheme';
import { useTheme } from '../context/ThemeContext';

interface StepResponsePlotProps {
  data: StepResponseData | ImpulseResponseData;
  title?: string;
}

export function StepResponsePlot({ data, title }: StepResponsePlotProps) {
  const { dark } = useTheme();
  if (!data?.t?.length) return null;

  const c = getPlotColors(dark);
  const steadyState = 'steady_state' in data ? (data as StepResponseData).steady_state : undefined;

  return (
    <Plot
      data={[
        {
          x: data.t,
          y: data.y,
          type: 'scatter',
          mode: 'lines',
          name: title || 'y(t)',
          line: { color: c.line1, width: 2 },
        },
        ...(steadyState !== undefined
          ? [
              {
                x: [data.t[0], data.t[data.t.length - 1]],
                y: [steadyState, steadyState],
                type: 'scatter' as const,
                mode: 'lines' as const,
                name: `Regim staționar = ${steadyState.toFixed(4)}`,
                line: { color: c.line2, width: 1.5, dash: 'dash' as const },
              },
            ]
          : []),
      ]}
      layout={{
        ...basePlotLayout(title || 'Răspuns Temporal', dark),
        xaxis: axisStyle('t (s)', dark),
        yaxis: axisStyle('y(t)', dark),
        legend: { x: 0.7, y: 0.95, font: { color: c.text } },
        hovermode: 'x unified',
      }}
      config={plotConfig}
      style={{ width: '100%' }}
    />
  );
}
