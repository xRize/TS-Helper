export interface TransferFunction {
  num: number[];
  den: number[];
}

export interface SystemAnalysis {
  poles: { real: number; imag: number }[];
  zeros: { real: number; imag: number }[];
  isStable: boolean;
  stepResponse: {
    time: number[];
    response: number[];
  };
  steadyStateError: number;
  performance: {
    riseTime: number;
    settlingTime: number;
    overshoot: number;
    steadyStateError: number;
  };
  frequencyResponse: {
    mag: number[];
    phase: number[];
    w: number[];
  };
  stateSpace: {
    A: number[][];
    B: number[][];
    C: number[][];
    D: number[][];
  };
}
