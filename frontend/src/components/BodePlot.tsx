import Plot from 'react-plotly.js';
import type { BodeData } from '../types/analysis';
import { getPlotColors, basePlotLayout, axisStyle, plotConfig } from '../utils/plotTheme';
import { useTheme } from '../context/ThemeContext';

interface BodePlotProps {
  data: BodeData;
}

export function BodePlot({ data }: BodePlotProps) {
  const { dark } = useTheme();
  if (!data?.w?.length) return null;

  const c = getPlotColors(dark);
  const logAxis = (label: string) => ({ ...axisStyle(label, dark), type: 'log' as const });

  return (
    <div className="space-y-2">
      <Plot
        data={[
          {
            x: data.w, y: data.mag, type: 'scatter', mode: 'lines',
            name: '|H(jω)| dB', line: { color: c.line1, width: 2 },
          },
        ]}
        layout={{
          ...basePlotLayout('Diagrama Bode — Magnitudine', dark),
          xaxis: logAxis('ω (rad/s)'),
          yaxis: axisStyle('|H(jω)| (dB)', dark),
          height: 280,
          hovermode: 'x unified',
          shapes: [
            { type: 'line', x0: data.w[0], x1: data.w[data.w.length - 1], y0: 0, y1: 0, line: { color: c.grid, dash: 'dash', width: 1 } },
          ],
        }}
        config={plotConfig}
        style={{ width: '100%' }}
      />
      <Plot
        data={[
          {
            x: data.w, y: data.phase, type: 'scatter', mode: 'lines',
            name: '∠H(jω)', line: { color: c.line2, width: 2 },
          },
        ]}
        layout={{
          ...basePlotLayout('Diagrama Bode — Fază', dark),
          xaxis: logAxis('ω (rad/s)'),
          yaxis: axisStyle('∠H(jω) (°)', dark),
          height: 280,
          hovermode: 'x unified',
          shapes: [
            { type: 'line', x0: data.w[0], x1: data.w[data.w.length - 1], y0: -180, y1: -180, line: { color: c.grid, dash: 'dash', width: 1 } },
          ],
        }}
        config={plotConfig}
        style={{ width: '100%' }}
      />
    </div>
  );
}
