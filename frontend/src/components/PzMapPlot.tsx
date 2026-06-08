import Plot from 'react-plotly.js';
import type { PzMapData } from '../types/analysis';
import { getPlotColors, basePlotLayout, axisStyle, plotConfig } from '../utils/plotTheme';
import { useTheme } from '../context/ThemeContext';

interface PzMapPlotProps {
  data: PzMapData;
}

export function PzMapPlot({ data }: PzMapPlotProps) {
  const { dark } = useTheme();
  if (!data) return null;

  const c = getPlotColors(dark);
  const traces: any[] = [];

  if (data.poles_real?.length) {
    traces.push({
      x: data.poles_real, y: data.poles_imag, type: 'scatter', mode: 'markers',
      name: 'Poli (×)',
      marker: { color: c.line2, size: 12, symbol: 'x', line: { width: 2 } },
      hovertemplate: 'Pol: %{x:.4f} + %{y:.4f}j<extra></extra>',
    });
  }

  if (data.zeros_real?.length) {
    traces.push({
      x: data.zeros_real, y: data.zeros_imag, type: 'scatter', mode: 'markers',
      name: 'Zerouri (○)',
      marker: { color: c.line1, size: 12, symbol: 'circle-open', line: { width: 2 } },
      hovertemplate: 'Zero: %{x:.4f} + %{y:.4f}j<extra></extra>',
    });
  }

  return (
    <Plot
      data={traces}
      layout={{
        ...basePlotLayout('Harta Poli-Zerouri', dark),
        xaxis: { ...axisStyle('Re', dark), zeroline: true, zerolinecolor: c.grid },
        yaxis: { ...axisStyle('Im', dark), zeroline: true, zerolinecolor: c.grid, scaleanchor: 'x' as any },
        height: 400,
        hovermode: 'closest',
      }}
      config={plotConfig}
      style={{ width: '100%' }}
    />
  );
}
