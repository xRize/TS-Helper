import { useState } from 'react';
import { analysisService } from '../services/api';
import type { AnalysisResponse, SystemSummaryDTO, AnalysisResultDTO, StepDTO, PlotsData } from '../types/analysis';
import { renderLatex, renderMixedLatex } from '../utils/latex';
import { StepResponsePlot } from './StepResponsePlot';
import { BodePlot } from './BodePlot';
import { NyquistPlot } from './NyquistPlot';
import { RootLocusPlot } from './RootLocusPlot';
import { PzMapPlot } from './PzMapPlot';
import {
  convertODEToTF,
  convertBlockDiagramToTF,
  parseBlockDiagramText,
  type ConversionStep,
} from '../utils/converters';

/* ── Tiny helpers ── */

function LatexBlock({ latex }: { latex: string }) {
  return (
    <div
      className="my-2 overflow-x-auto text-center"
      dangerouslySetInnerHTML={{ __html: renderLatex(latex, true) }}
    />
  );
}

function MixedText({ text }: { text: string }) {
  return <span dangerouslySetInnerHTML={{ __html: renderMixedLatex(text) }} />;
}

/* ── Icons for analysis sections ── */

const SECTION_ICONS: Record<string, string> = {
  'Poli': '•',
  'Stabilitate': '•',
  'Treaptă': '•',
  'Impuls': '•',
  'Eroare': '•',
  'Performanț': '•',
  'Frecvenț': '•',
  'Locul': '•',
  'Stare': '•',
};

function getIcon(title: string): string {
  for (const [key, icon] of Object.entries(SECTION_ICONS)) {
    if (title.includes(key)) return icon;
  }
  return '•';
}

/* ── Step rendering ── */

function StepView({ step, index }: { step: StepDTO; index: number }) {
  return (
    <div className="mb-5 pl-4 border-l-2 border-blue-300 dark:border-blue-600 animate-slideInLeft" style={{ animationDelay: `${index * 60}ms` }}>
      <div className="flex items-start gap-3 mb-2">
        <span className="flex-shrink-0 w-7 h-7 rounded-full bg-blue-600 dark:bg-blue-500 text-white text-xs font-bold flex items-center justify-center mt-0.5">
          {index + 1}
        </span>
        <p className="font-semibold text-gray-800 dark:text-gray-200 text-sm leading-relaxed">
          <MixedText text={step.description} />
        </p>
      </div>
      {step.formulas.length > 0 && (
        <div className="ml-10 bg-gray-50 dark:bg-gray-800/60 rounded-lg p-3 border border-gray-100 dark:border-gray-700">
          {step.formulas.map((formula, fi) => (
            <LatexBlock key={fi} latex={formula} />
          ))}
        </div>
      )}
      {step.interpretation && (
        <div className="ml-10 mt-2 flex items-start gap-2">
          <p className="text-gray-600 dark:text-gray-400 text-sm italic leading-relaxed">
            <MixedText text={step.interpretation} />
          </p>
        </div>
      )}
    </div>
  );
}

/* ── Plot renderer ── */

function PlotForAnalysis({ plotKey, plotsData }: { plotKey: string; plotsData: PlotsData }) {
  switch (plotKey) {
    case 'pzmap':
      return plotsData.pzmap ? <PzMapPlot data={plotsData.pzmap} /> : null;
    case 'step':
      return plotsData.step ? <StepResponsePlot data={plotsData.step} title="Răspuns la Treaptă Unitară" /> : null;
    case 'impulse':
      return plotsData.impulse ? <StepResponsePlot data={plotsData.impulse} title="Răspuns la Impuls" /> : null;
    case 'bode':
      return plotsData.bode ? <BodePlot data={plotsData.bode} /> : null;
    case 'nyquist':
      return plotsData.nyquist ? <NyquistPlot data={plotsData.nyquist} /> : null;
    case 'rlocus':
      return plotsData.rlocus ? <RootLocusPlot data={plotsData.rlocus} /> : null;
    default:
      return null;
  }
}

/* ── Single analysis section (full content panel) ── */

function AnalysisPanel({ analysis, plotsData }: { analysis: AnalysisResultDTO; plotsData: PlotsData }) {
  return (
    <div className="animate-fadeIn">
      {/* Title */}
      <h2 className="text-2xl font-bold text-gray-800 dark:text-gray-100 mb-4">
        {analysis.title}
      </h2>

      {/* Theory / Definition block */}
      {analysis.theory_intro && (
        <div className="mb-6 bg-blue-50 dark:bg-blue-950/40 border border-blue-200 dark:border-blue-800 rounded-xl p-5 animate-slideInUp">
          <div>
            <p className="font-semibold text-blue-800 dark:text-blue-300 text-sm mb-2">Definiție & Teorie</p>
            <div>
              <div className="text-gray-700 dark:text-gray-300 text-sm leading-relaxed">
                <MixedText text={analysis.theory_intro} />
              </div>
            </div>
          </div>
        </div>
      )}

      {/* Steps */}
      {analysis.steps.length > 0 && (
        <div className="mb-6">
          <h3 className="text-lg font-semibold text-gray-700 dark:text-gray-300 mb-4">
            Rezolvare pas cu pas
          </h3>
          <div className="space-y-1">
            {analysis.steps.map((step, i) => (
              <StepView key={i} step={step} index={i} />
            ))}
          </div>
        </div>
      )}

      {/* Plots */}
      {analysis.plots.length > 0 && (
        <div className="mb-6 animate-slideInUp" style={{ animationDelay: '200ms' }}>
          <h3 className="text-lg font-semibold text-gray-700 dark:text-gray-300 mb-3">
            Grafice Interactive
          </h3>
          <div className="bg-white dark:bg-gray-800/50 rounded-xl border border-gray-200 dark:border-gray-700 p-4">
            {analysis.plots.map((plotKey) => (
              <div key={plotKey} className="mb-4 last:mb-0">
                <PlotForAnalysis plotKey={plotKey} plotsData={plotsData} />
              </div>
            ))}
          </div>
        </div>
      )}

      {/* Conclusion */}
      {analysis.conclusion && (
        <div className="p-4 bg-green-50 dark:bg-green-950/30 border border-green-200 dark:border-green-800 rounded-xl animate-slideInUp" style={{ animationDelay: '300ms' }}>
          <div>
            <p className="font-semibold text-green-800 dark:text-green-300 text-sm mb-1">Concluzie</p>
            <div>
              <p className="text-green-700 dark:text-green-400 text-sm leading-relaxed">
                <MixedText text={analysis.conclusion} />
              </p>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}

/* ── System view with sidebar navigation ── */

function SystemView({ system }: { system: SystemSummaryDTO }) {
  const [activeIdx, setActiveIdx] = useState(0);
  const activeAnalysis = system.analyses[activeIdx];

  return (
    <div className="mb-8 animate-slideInUp">
      {/* Transfer function header */}
      <div className="mb-6 p-5 bg-gradient-to-r from-indigo-50 to-blue-50 dark:from-indigo-950/40 dark:to-blue-950/30 rounded-xl border border-indigo-200 dark:border-indigo-800 shadow-sm">
        <h2 className="text-xl font-bold text-indigo-800 dark:text-indigo-300 mb-3">
          Funcție de Transfer — <span className="font-mono">{system.name}</span>
        </h2>
        <div className="bg-white dark:bg-gray-800/60 rounded-lg p-4 border border-indigo-100 dark:border-indigo-800">
          <LatexBlock latex={system.tf_latex} />
        </div>
      </div>

      {/* Layout: sidebar + content */}
      <div className="flex gap-6">
        {/* Sidebar navigation */}
        <nav className="w-64 flex-shrink-0">
          <div className="sticky top-4 bg-white dark:bg-gray-900 rounded-xl border border-gray-200 dark:border-gray-700 shadow-sm overflow-hidden">
            <div className="px-4 py-3 bg-gray-50 dark:bg-gray-800 border-b border-gray-200 dark:border-gray-700">
              <p className="text-xs font-semibold text-gray-500 dark:text-gray-400 uppercase tracking-wider">Analize disponibile</p>
            </div>
            <ul className="py-1 stagger-children">
              {system.analyses.map((analysis, i) => (
                <li key={i}>
                  <button
                    onClick={() => setActiveIdx(i)}
                    className={`w-full text-left px-4 py-3 text-sm transition-all duration-200 flex items-center gap-3 ${
                      i === activeIdx
                        ? 'bg-blue-50 dark:bg-blue-950/40 text-blue-700 dark:text-blue-300 font-semibold border-l-[3px] border-l-blue-600 dark:border-l-blue-400'
                        : 'text-gray-600 dark:text-gray-400 hover:bg-gray-50 dark:hover:bg-gray-800 hover:text-gray-800 dark:hover:text-gray-200 border-l-[3px] border-l-transparent'
                    }`}
                  >
                    <span className="text-base">{getIcon(analysis.title)}</span>
                    <span className="truncate">{analysis.title}</span>
                  </button>
                </li>
              ))}
            </ul>
          </div>
        </nav>

        {/* Main content panel */}
        <div className="flex-1 min-w-0 bg-white dark:bg-gray-900 rounded-xl border border-gray-200 dark:border-gray-700 shadow-sm p-6">
          {activeAnalysis && (
            <AnalysisPanel
              key={activeIdx}
              analysis={activeAnalysis}
              plotsData={system.plots_data}
            />
          )}
        </div>
      </div>
    </div>
  );
}

/* ── Conversion steps display ── */

function ConversionStepsDisplay({ steps }: { steps: ConversionStep[] }) {
  if (steps.length === 0) return null;
  return (
    <div className="mb-6 bg-indigo-50 dark:bg-indigo-950/30 border border-indigo-200 dark:border-indigo-800 rounded-xl p-5 animate-slideInUp">
      <h3 className="font-bold text-indigo-800 dark:text-indigo-300 text-sm mb-4">Conversie la Funcție de Transfer</h3>
      <div className="space-y-4">
        {steps.map((step, i) => (
          <div key={i} className="pl-4 border-l-2 border-indigo-300 dark:border-indigo-600 animate-slideInLeft" style={{ animationDelay: `${i * 80}ms` }}>
            <p className="text-xs font-semibold text-indigo-700 dark:text-indigo-400 mb-1">
              Pasul {i + 1}: {step.title}
            </p>
            <div
              className="overflow-x-auto text-center bg-white dark:bg-gray-800/60 rounded-lg p-2 border border-indigo-100 dark:border-indigo-800"
              dangerouslySetInnerHTML={{ __html: renderLatex(step.latex, true) }}
            />
            {step.explanation && (
              <p className="text-xs text-indigo-600 dark:text-indigo-400 mt-1 italic">
                <MixedText text={step.explanation} />
              </p>
            )}
          </div>
        ))}
      </div>
    </div>
  );
}

/* ── Input mode type ── */

type InputMode = 'matlab' | 'ode' | 'block';

const INPUT_TABS: { mode: InputMode; label: string; desc: string }[] = [
  { mode: 'matlab', label: 'MATLAB / tf()', desc: 'Funcție de transfer directă' },
  { mode: 'ode', label: 'Ecuație Diferențială', desc: 'ODE → Laplace → H(s)' },
  { mode: 'block', label: 'Schemă Bloc', desc: 'Reacție negativă / serie / paralel' },
];

/* ── Main exported component ── */

export function AnalysisResults() {
  const [inputMode, setInputMode] = useState<InputMode>('matlab');
  const [matlabCode, setMatlabCode] = useState<string>('H = tf([2 1], [1 5 6])');
  const [odeInput, setOdeInput] = useState<string>("y'' + 5y' + 6y = 2u' + u");
  const [blockInput, setBlockInput] = useState<string>(
    "K = tf([1 6], [1 4])\nG = tf([2], [1 3 0])\nfeedback: negative\nforward: K, G"
  );
  const [conversionSteps, setConversionSteps] = useState<ConversionStep[]>([]);
  const [response, setResponse] = useState<AnalysisResponse | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const handleAnalyze = async () => {
    setLoading(true);
    setError(null);
    setResponse(null);
    setConversionSteps([]);

    let codeToSend = matlabCode;

    try {
      if (inputMode === 'ode') {
        const result = convertODEToTF(odeInput);
        if (result.error) {
          setError(result.error);
          setLoading(false);
          return;
        }
        codeToSend = result.matlabCode;
        setConversionSteps(result.steps);
      } else if (inputMode === 'block') {
        const { config, error: parseErr } = parseBlockDiagramText(blockInput);
        if (parseErr) {
          setError(parseErr);
          setLoading(false);
          return;
        }
        const result = convertBlockDiagramToTF(config);
        if (result.error) {
          setError(result.error);
          setLoading(false);
          return;
        }
        codeToSend = result.matlabCode;
        setConversionSteps(result.steps);
      }

      const apiResult = await analysisService.analyzeSystem(codeToSend);
      if (!apiResult.success) {
        setError(apiResult.error || 'Eroare necunoscută de la server.');
      }
      setResponse(apiResult);
    } catch (err: any) {
      setError(err?.message || 'Nu s-a putut contacta serverul.');
    } finally {
      setLoading(false);
    }
  };

  const matlabExamples = [
    { label: 'Sistem ordin 2', code: 'H = tf([2 1], [1 5 6])' },
    { label: 'Sistem simplu', code: 'H = tf([1], [1 2 1])' },
    { label: 'Sistem ordin 3', code: 'H = tf([1 2], [1 3 3 1])' },
  ];

  const odeExamples = [
    { label: 'Ordin 2', code: "y'' + 5y' + 6y = 2u' + u" },
    { label: 'Ordin 1', code: "y' + 3y = 2u" },
    { label: 'Ordin 3', code: "y''' + 3y'' + 3y' + y = u' + 2u" },
  ];

  const blockExamples = [
    {
      label: 'Reacție negativă (sys.png)',
      code: "K = tf([1 6], [1 4])\nG = tf([2], [1 3 0])\nfeedback: negative\nforward: K, G",
    },
    {
      label: 'Reacție unitară',
      code: "G = tf([5], [1 4 5])\nfeedback: negative\nforward: G",
    },
    {
      label: 'Serie simplă',
      code: "G1 = tf([1], [1 2])\nG2 = tf([3], [1 5])\ntopology: series\nforward: G1, G2",
    },
  ];

  const currentExamples = inputMode === 'matlab' ? matlabExamples : inputMode === 'ode' ? odeExamples : blockExamples;
  const currentValue = inputMode === 'matlab' ? matlabCode : inputMode === 'ode' ? odeInput : blockInput;
  const currentSetter = inputMode === 'matlab' ? setMatlabCode : inputMode === 'ode' ? setOdeInput : setBlockInput;

  const placeholders: Record<InputMode, string> = {
    matlab: "H = tf([2 1], [1 5 6])",
    ode: "y'' + 5y' + 6y = 2u' + u",
    block: "K = tf([1 6], [1 4])\nG = tf([2], [1 3 0])\nfeedback: negative\nforward: K, G",
  };

  const helpTexts: Record<InputMode, string> = {
    matlab: "Sintaxă MATLAB: H = tf([numărător], [numitor]) · Mai multe sisteme pe linii separate",
    ode: "Format: termeni cu y (ieșire) = termeni cu u (intrare). Derivate: y', y'', y''' sau y(n). Ex: y'' + 3y' + 2y = u' + u",
    block: "Definiți blocuri (K = tf([...], [...])), apoi: feedback: negative/positive, forward: K, G, feedback_path: H (opțional, implicit unitar)",
  };

  return (
    <div className="max-w-7xl mx-auto p-4">
      {/* Header */}
        <div className="bg-gradient-to-r from-blue-700 to-indigo-800 dark:from-blue-900 dark:to-indigo-950 rounded-2xl shadow-xl p-8 mb-8 text-white animate-slideInUp">
          <div className="flex items-center gap-4 mb-2">
            <div>
              <h1 className="text-3xl font-bold">TS-Helper — Analiză Sisteme</h1>
              <p className="text-blue-200 dark:text-blue-300 text-sm mt-1">
                Rezolvare completă pas cu pas · Grafice interactive · MATLAB / Ecuații diferențiale / Scheme bloc
              </p>
            </div>
          </div>
        </div>

        {/* Input section */}
        <div className="bg-white dark:bg-gray-900 rounded-2xl shadow-lg p-6 mb-6 border border-gray-100 dark:border-gray-800 animate-slideInUp" style={{ animationDelay: '100ms' }}>
          {/* Input mode tabs */}
          <div className="flex gap-1 mb-5 bg-gray-100 dark:bg-gray-800 rounded-xl p-1">
            {INPUT_TABS.map((tab) => (
              <button
                key={tab.mode}
                onClick={() => { setInputMode(tab.mode); setConversionSteps([]); setError(null); }}
                className={`flex-1 flex items-center justify-center gap-2 px-4 py-3 rounded-lg text-sm font-medium transition-all duration-200 ${
                  inputMode === tab.mode
                    ? 'bg-white dark:bg-gray-700 text-blue-700 dark:text-blue-300 shadow-sm'
                    : 'text-gray-500 dark:text-gray-400 hover:text-gray-700 dark:hover:text-gray-200 hover:bg-gray-50 dark:hover:bg-gray-700/50'
                }`}
              >
                <span className="hidden sm:inline">{tab.label}</span>
                <span className="sm:hidden text-xs">{tab.mode.toUpperCase()}</span>
              </button>
            ))}
          </div>

          {/* Mode description */}
          <div className="flex items-center gap-2 mb-3">
            <h2 className="text-lg font-bold text-gray-800 dark:text-gray-100">{INPUT_TABS.find(t => t.mode === inputMode)?.label}</h2>
            <span className="text-xs text-gray-400 dark:text-gray-500 ml-2">{INPUT_TABS.find(t => t.mode === inputMode)?.desc}</span>
          </div>

          {/* Quick examples */}
          <div className="flex flex-wrap gap-2 mb-4">
            <span className="text-xs text-gray-500 dark:text-gray-400 self-center mr-1">Exemple:</span>
            {currentExamples.map((ex, i) => (
              <button
                key={i}
                onClick={() => currentSetter(ex.code)}
                className="px-3 py-1.5 text-xs bg-gray-100 dark:bg-gray-800 hover:bg-blue-100 dark:hover:bg-blue-900/40 text-gray-700 dark:text-gray-300 hover:text-blue-700 dark:hover:text-blue-300 rounded-lg transition-colors duration-200 font-mono"
              >
                {ex.label}
              </button>
            ))}
          </div>

          <div className="mb-4">
            <textarea
              value={currentValue}
              onChange={(e) => currentSetter(e.target.value)}
              rows={inputMode === 'block' ? 5 : 3}
              className="w-full px-4 py-3 border border-gray-300 dark:border-gray-600 rounded-xl font-mono text-sm focus:ring-2 focus:ring-blue-500 focus:border-transparent transition-all bg-gray-50 dark:bg-gray-800 text-gray-900 dark:text-gray-100 placeholder-gray-400 dark:placeholder-gray-500"
              placeholder={placeholders[inputMode]}
            />
            <p className="text-xs text-gray-400 dark:text-gray-500 mt-1">{helpTexts[inputMode]}</p>
          </div>

          <button
            onClick={handleAnalyze}
            disabled={loading}
            className="px-8 py-3 bg-gradient-to-r from-blue-600 to-indigo-600 dark:from-blue-500 dark:to-indigo-500 text-white rounded-xl hover:from-blue-700 hover:to-indigo-700 dark:hover:from-blue-600 dark:hover:to-indigo-600 focus:ring-4 focus:ring-blue-300 dark:focus:ring-blue-800 disabled:opacity-50 disabled:cursor-not-allowed transition-all duration-200 font-semibold shadow-md hover:shadow-lg hover:scale-[1.02] active:scale-[0.98]"
          >
            {loading ? (
              <span className="flex items-center gap-2">
                <svg className="animate-spin h-5 w-5" fill="none" viewBox="0 0 24 24">
                  <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4" />
                  <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z" />
                </svg>
                Se analizează...
              </span>
            ) : (
              <span className="flex items-center gap-2">
                Analizează Sistemul
              </span>
            )}
          </button>
        </div>

        {/* Conversion steps (for ODE and Block Diagram modes) */}
        {conversionSteps.length > 0 && (
          <ConversionStepsDisplay steps={conversionSteps} />
        )}

        {/* Error */}
        {error && (
          <div className="bg-red-50 dark:bg-red-950/30 border border-red-200 dark:border-red-800 rounded-xl p-4 mb-6 flex items-start gap-3 animate-fadeIn">
            <p className="text-red-700 dark:text-red-400 font-medium">{error}</p>
          </div>
        )}

        {/* Warnings */}
        {response?.warnings && response.warnings.length > 0 && (
          <div className="bg-amber-50 dark:bg-amber-950/30 border border-amber-200 dark:border-amber-800 rounded-xl p-4 mb-6 animate-fadeIn">
            <div className="flex items-start gap-3">
              <div>
                <p className="text-amber-800 dark:text-amber-300 font-semibold text-sm mb-1">Avertismente</p>
                <ul className="list-disc list-inside text-amber-700 dark:text-amber-400 text-sm space-y-0.5">
                  {response.warnings.map((w, i) => <li key={i}>{w}</li>)}
                </ul>
              </div>
            </div>
          </div>
        )}

        {/* Loading */}
        {loading && (
          <div className="flex items-center justify-center py-20 animate-fadeIn">
            <div className="text-center">
              <div className="animate-spin rounded-full h-16 w-16 border-4 border-blue-200 dark:border-blue-800 border-t-blue-600 dark:border-t-blue-400 mx-auto mb-4" />
              <p className="text-gray-500 dark:text-gray-400 font-medium">Se calculează analiza completă...</p>
              <p className="text-gray-400 dark:text-gray-500 text-sm mt-1">Poli, zerouri, stabilitate, răspunsuri, frecvență...</p>
            </div>
          </div>
        )}

        {/* Results */}
        {!loading && response?.success && response.systems.length > 0 && (
          <div className="animate-fadeIn">
            <div className="flex items-center gap-3 mb-6">
              <h2 className="text-xl font-bold text-gray-800 dark:text-gray-100">
                Rezultate — {response.systems.length} sistem{response.systems.length > 1 ? 'e' : ''} analizat{response.systems.length > 1 ? 'e' : ''}
              </h2>
            </div>
            {response.systems.map((system, i) => (
              <SystemView key={i} system={system} />
            ))}
          </div>
        )}

        {!loading && response?.success && response.systems.length === 0 && (
          <div className="bg-amber-50 dark:bg-amber-950/30 border border-amber-200 dark:border-amber-800 rounded-xl p-8 text-center animate-fadeIn">
            <p className="text-amber-700 dark:text-amber-400 font-medium">Nu s-au găsit definiții de sisteme în codul introdus.</p>
            <p className="text-amber-600 dark:text-amber-500 text-sm mt-1">Verificați sintaxa: <code className="bg-amber-100 dark:bg-amber-900/50 px-1 rounded">H = tf([num], [den])</code></p>
          </div>
        )}
      </div>
    );
}
