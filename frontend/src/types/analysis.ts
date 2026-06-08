// Backend DTO types matching the Python models exactly

export interface StepDTO {
  description: string;
  formulas: string[];
  interpretation?: string;
}

export interface AnalysisResultDTO {
  title: string;
  theory_intro?: string;
  steps: StepDTO[];
  conclusion?: string;
  plots: string[];
}

export interface SystemSummaryDTO {
  name: string;
  tf_latex: string;
  analyses: AnalysisResultDTO[];
  plots_data: PlotsData;
}

export interface AnalysisResponse {
  systems: SystemSummaryDTO[];
  success: boolean;
  error?: string;
  warnings: string[];
}

// Plot data types matching backend plot_gen output

export interface StepResponseData {
  t: number[];
  y: number[];
  steady_state?: number;
}

export interface ImpulseResponseData {
  t: number[];
  y: number[];
}

export interface BodeData {
  w: number[];
  mag: number[];
  phase: number[];
}

export interface NyquistData {
  real: number[];
  imag: number[];
}

export interface RootLocusData {
  branches_real: number[][];
  branches_imag: number[][];
  poles_real: number[];
  poles_imag: number[];
  zeros_real: number[];
  zeros_imag: number[];
}

export interface PzMapData {
  poles_real: number[];
  poles_imag: number[];
  zeros_real: number[];
  zeros_imag: number[];
}

export interface PlotsData {
  step?: StepResponseData;
  impulse?: ImpulseResponseData;
  bode?: BodeData;
  nyquist?: NyquistData;
  rlocus?: RootLocusData;
  pzmap?: PzMapData;
}
