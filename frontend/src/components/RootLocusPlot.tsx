import Plot from 'react-plotly.js';
import type { RootLocusData } from '../types/analysis';
import { getPlotColors, basePlotLayout, axisStyle, plotConfig } from '../utils/plotTheme';
import { useTheme } from '../context/ThemeContext';

interface RootLocusPlotProps {
  data: RootLocusData;
}

export function RootLocusPlot({ data }: RootLocusPlotProps) {
  const { dark } = useTheme();
  if (!data?.branches_real?.length) return null;

  const c = getPlotColors(dark);
  const traces: any[] = [];

  const numBranches = data.branches_real.length;
  const branchColors = [c.line1, c.line3, c.line4, '#9333ea', '#ea580c', '#0891b2'];

  for (let b = 0; b < numBranches; b++) {
    const xVals = data.branches_real[b];
    const yVals = data.branches_imag[b];
    if (!yVals || xVals.length !== yVals.length) continue;
    traces.push({
      x: xVals, y: yVals, type: 'scatter', mode: 'lines',
      name: `Ramura ${b + 1}`,
      line: { color: branchColors[b % branchColors.length], width: 1.5 },
      hovertemplate: 'Re: %{x:.4f}<br>Im: %{y:.4f}<extra></extra>',
    });
  }

  if (data.poles_real?.length) {
    traces.push({
      x: data.poles_real, y: data.poles_imag, type: 'scatter', mode: 'markers',
      name: 'Poli OL (×)',
      marker: { color: c.line2, size: 10, symbol: 'x', line: { width: 2 } },
    });
  }

  if (data.zeros_real?.length) {
    traces.push({
      x: data.zeros_real, y: data.zeros_imag, type: 'scatter', mode: 'markers',
      name: 'Zerouri OL (○)',
      marker: { color: c.line1, size: 10, symbol: 'circle-open', line: { width: 2 } },
    });
  }

  return (
    <Plot
      data={traces}
      layout={{
        ...basePlotLayout('Locul Rădăcinilor', dark),
        xaxis: { ...axisStyle('Re', dark), zeroline: true, zerolinecolor: c.grid },
        yaxis: { ...axisStyle('Im', dark), zeroline: true, zerolinecolor: c.grid, scaleanchor: 'x' as any },
        height: 450,
        hovermode: 'closest',
      }}
      config={plotConfig}
      style={{ width: '100%' }}
    />
  );
}
