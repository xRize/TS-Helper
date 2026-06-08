import Plot from 'react-plotly.js';
import type { NyquistData } from '../types/analysis';
import { getPlotColors, basePlotLayout, axisStyle, plotConfig } from '../utils/plotTheme';
import { useTheme } from '../context/ThemeContext';

interface NyquistPlotProps {
  data: NyquistData;
}

export function NyquistPlot({ data }: NyquistPlotProps) {
  const { dark } = useTheme();
  if (!data?.real?.length) return null;

  const c = getPlotColors(dark);

  return (
    <Plot
      data={[
        {
          x: data.real, y: data.imag, type: 'scatter', mode: 'lines',
          name: 'H(jω)', line: { color: c.line1, width: 1.5 },
          hovertemplate: 'Re: %{x:.4f}<br>Im: %{y:.4f}<extra></extra>',
        },
        {
          x: [-1], y: [0], type: 'scatter', mode: 'markers',
          name: 'Punct critic (-1, 0)',
          marker: { color: c.line2, size: 10, symbol: 'x' },
        },
      ]}
      layout={{
        ...basePlotLayout('Diagrama Nyquist', dark),
        xaxis: { ...axisStyle('Re{H(jω)}', dark), zeroline: true, zerolinecolor: c.grid },
        yaxis: { ...axisStyle('Im{H(jω)}', dark), zeroline: true, zerolinecolor: c.grid, scaleanchor: 'x' as any },
        height: 450,
        hovermode: 'closest',
      }}
      config={plotConfig}
      style={{ width: '100%' }}
    />
  );
}
