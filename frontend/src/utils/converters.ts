/**
 * Converters for different input types → MATLAB tf() syntax.
 * Each converter also produces LaTeX steps showing the conversion process.
 */

export interface ConversionResult {
  matlabCode: string;
  steps: ConversionStep[];
  error?: string;
}

export interface ConversionStep {
  title: string;
  latex: string;       // display-mode LaTeX
  explanation?: string; // plain text explanation
}

/* ═══════════════════════════════════════════════════════════════
   1. ODE / Polynomial Input
   Input format: "a_n y^(n) + ... + a_1 y' + a_0 y = b_m u^(m) + ... + b_1 u' + b_0 u"
   Supports: y'', y', y, u'', u', u  (primes notation)
   Also supports: y(3), u(2) etc. for higher orders
   ═══════════════════════════════════════════════════════════════ */

interface ODETerm {
  coeff: number;
  order: number;
  variable: 'y' | 'u';
}

function parseODETerms(expr: string): ODETerm[] {
  const terms: ODETerm[] = [];
  // Normalize: remove spaces around +/-, but keep sign info
  let normalized = expr.replace(/\s+/g, ' ').trim();

  // Split into terms preserving signs
  // Insert a separator before + or - (but not inside parentheses)
  normalized = normalized.replace(/(?<=[^(])\s*([+-])\s*/g, ' §$1');
  // Also handle leading sign
  const parts = normalized.split('§').map(s => s.trim()).filter(Boolean);

  for (const part of parts) {
    const term = parseSingleODETerm(part);
    if (!term) throw new Error(`Termen EDO nu este valid: "${part}".`);
    terms.push(term);
  }
  return terms;
}

function parseSingleODETerm(term: string): ODETerm | null {
  term = term.trim();
  if (!term) return null;

  // Match patterns like: 3y'', -2.5u', y, 4u(3), etc.
  // Pattern: optional_coeff * variable * derivative_notation
  const regex = /^([+-]?\s*(?:(?:\d+(?:\.\d*)?)|(?:\.\d+))?)\s*\*?\s*([yu])\s*((?:'+|\(\d+\))?)\s*$/;
  const m = term.match(regex);
  if (!m) return null;

  let coeffStr = m[1].replace(/\s/g, '');
  const variable = m[2] as 'y' | 'u';
  const derivStr = m[3];

  // Parse coefficient
  let coeff: number;
  if (coeffStr === '' || coeffStr === '+') coeff = 1;
  else if (coeffStr === '-') coeff = -1;
  else coeff = parseFloat(coeffStr);

  if (isNaN(coeff)) return null;

  // Parse derivative order
  let order = 0;
  if (derivStr.startsWith('(') && derivStr.endsWith(')')) {
    order = parseInt(derivStr.slice(1, -1));
  } else {
    order = (derivStr.match(/'/g) || []).length;
  }

  return { coeff, order, variable };
}

function coeffsToPolyString(coeffs: number[]): string {
  return '[' + coeffs.join(' ') + ']';
}

function coeffsToLatexPoly(coeffs: number[], variable: string): string {
  const degree = coeffs.length - 1;
  const parts: string[] = [];
  for (let i = 0; i < coeffs.length; i++) {
    const c = coeffs[i];
    if (c === 0) continue;
    const power = degree - i;
    let term = '';
    if (parts.length === 0) {
      // First term
      if (c === -1 && power > 0) term = '-';
      else if (c === 1 && power > 0) term = '';
      else term = String(c);
    } else {
      if (c > 0) term = '+ ';
      else term = '- ';
      const absC = Math.abs(c);
      if (absC === 1 && power > 0) term += '';
      else term += String(absC);
    }
    if (power === 0) {
      if (c === 1 && parts.length > 0) term += '1';
      else if (c === -1 && parts.length > 0) term += '1';
      else if (term === '' || term === '-') term += String(Math.abs(c));
    } else if (power === 1) {
      term += variable;
    } else {
      term += `${variable}^{${power}}`;
    }
    parts.push(term);
  }
  return parts.length > 0 ? parts.join(' ') : '0';
}

export function convertODEToTF(input: string): ConversionResult {
  const steps: ConversionStep[] = [];

  // Split by =
  const eqParts = input.split('=');
  if (eqParts.length !== 2) {
    return { matlabCode: '', steps: [], error: 'Ecuația trebuie să conțină exact un semn "=".' };
  }

  const lhsStr = eqParts[0].trim();
  const rhsStr = eqParts[1].trim();

  let lhsTerms: ODETerm[];
  let rhsTerms: ODETerm[];
  try {
    lhsTerms = parseODETerms(lhsStr);
    rhsTerms = /^[-+]?0(?:\.0+)?$/.test(rhsStr) ? [] : parseODETerms(rhsStr);
  } catch (err) {
    return { matlabCode: '', steps: [], error: (err as Error).message };
  }

  if (lhsTerms.length === 0) {
    return { matlabCode: '', steps: [], error: 'Nu s-au putut parsa termenii din partea stângă.' };
  }

  // Step 1: Show the original ODE
  steps.push({
    title: 'Ecuația diferențială originală',
    latex: lhsStr.replace(/'/g, "'") + ' = ' + rhsStr.replace(/'/g, "'"),
    explanation: 'Ecuația diferențială ordinară (EDO) care descrie sistemul.',
  });

  // Collect y-terms (output) from LHS and u-terms (input) from RHS
  const yTerms = lhsTerms.filter(t => t.variable === 'y');
  const uTerms = rhsTerms.filter(t => t.variable === 'u');
  if (yTerms.length !== lhsTerms.length) {
    return { matlabCode: '', steps: [], error: 'Partea stângă poate conține doar termeni cu y.' };
  }
  if (uTerms.length !== rhsTerms.length) {
    return { matlabCode: '', steps: [], error: 'Partea dreaptă poate conține doar termeni cu u.' };
  }

  // Also check for constant terms on RHS (terms without variable) - we'll ignore for TF
  // and any cross terms
  const maxYOrder = Math.max(...yTerms.map(t => t.order), 0);
  const maxUOrder = Math.max(...uTerms.map(t => t.order), 0);

  // Build coefficient arrays (highest order first)
  const denCoeffs = new Array(maxYOrder + 1).fill(0);
  for (const t of yTerms) {
    denCoeffs[maxYOrder - t.order] += t.coeff;
  }

  const numCoeffs = new Array(maxUOrder + 1).fill(0);
  for (const t of uTerms) {
    numCoeffs[maxUOrder - t.order] += t.coeff;
  }

  // Step 2: Apply Laplace transform
  const yLaplaceTerms = yTerms.map(t => {
    if (t.order === 0) return `${t.coeff}Y(s)`;
    return `${t.coeff}s${t.order > 1 ? `^{${t.order}}` : ''}Y(s)`;
  }).join(' + ').replace(/\+ -/g, '- ');

  const uLaplaceTerms = uTerms.map(t => {
    if (t.order === 0) return `${t.coeff}U(s)`;
    return `${t.coeff}s${t.order > 1 ? `^{${t.order}}` : ''}U(s)`;
  }).join(' + ').replace(/\+ -/g, '- ');

  steps.push({
    title: 'Aplicăm transformata Laplace (condiții inițiale nule)',
    latex: `${yLaplaceTerms} = ${uLaplaceTerms}`,
    explanation: 'Folosim proprietatea: $\\mathcal{L}\\{y^{(n)}(t)\\} = s^n Y(s)$ (cu condiții inițiale nule).',
  });

  // Step 3: Factor out Y(s) and U(s)
  const denLatex = coeffsToLatexPoly(denCoeffs, 's');
  const numLatex = coeffsToLatexPoly(numCoeffs, 's');

  steps.push({
    title: 'Factorizăm Y(s) și U(s)',
    latex: `(${denLatex}) \\cdot Y(s) = (${numLatex}) \\cdot U(s)`,
    explanation: 'Grupăm termenii care conțin Y(s) în stânga și U(s) în dreapta.',
  });

  // Step 4: Form the transfer function
  steps.push({
    title: 'Funcția de transfer H(s) = Y(s)/U(s)',
    latex: `H(s) = \\frac{Y(s)}{U(s)} = \\frac{${numLatex}}{${denLatex}}`,
    explanation: 'Funcția de transfer este raportul ieșire/intrare în domeniul Laplace.',
  });

  // Step 5: MATLAB code
  const numStr = coeffsToPolyString(numCoeffs);
  const denStr = coeffsToPolyString(denCoeffs);
  const matlabCode = `H = tf(${numStr}, ${denStr})`;

  steps.push({
    title: 'Cod MATLAB echivalent',
    latex: `\\texttt{H = tf(${numStr}, ${denStr})}`,
    explanation: `Coeficienții numărătorului: ${numStr}, numitorului: ${denStr}.`,
  });

  return { matlabCode, steps };
}

/* ═══════════════════════════════════════════════════════════════
   2. Block Diagram / Feedback System Input
   Supports: series blocks with negative/positive feedback
   Input: define individual TFs and a topology
   ═══════════════════════════════════════════════════════════════ */

export interface BlockTF {
  name: string;
  num: number[];
  den: number[];
}

export interface BlockDiagramConfig {
  blocks: BlockTF[];
  topology: 'negative_feedback' | 'positive_feedback' | 'series' | 'parallel';
  // For feedback: forward path blocks (in series), feedback path blocks (in series)
  forwardPath: string[];   // block names in forward path
  feedbackPath: string[];  // block names in feedback path (empty = unity feedback)
}

function polyMultiply(a: number[], b: number[]): number[] {
  const result = new Array(a.length + b.length - 1).fill(0);
  for (let i = 0; i < a.length; i++) {
    for (let j = 0; j < b.length; j++) {
      result[i + j] += a[i] * b[j];
    }
  }
  return result;
}

function polyAdd(a: number[], b: number[]): number[] {
  const maxLen = Math.max(a.length, b.length);
  const result = new Array(maxLen).fill(0);
  // Align from the right (lowest order)
  for (let i = 0; i < a.length; i++) {
    result[maxLen - a.length + i] += a[i];
  }
  for (let i = 0; i < b.length; i++) {
    result[maxLen - b.length + i] += b[i];
  }
  return result;
}

function polySub(a: number[], b: number[]): number[] {
  return polyAdd(a, b.map(c => -c));
}

function tfToLatex(num: number[], den: number[]): string {
  return `\\frac{${coeffsToLatexPoly(num, 's')}}{${coeffsToLatexPoly(den, 's')}}`;
}

export function convertBlockDiagramToTF(config: BlockDiagramConfig): ConversionResult {
  const steps: ConversionStep[] = [];
  if (!config.blocks.length) return { matlabCode: '', steps, error: 'Schema nu conține blocuri.' };
  if (!config.forwardPath.length) return { matlabCode: '', steps, error: 'Calea directă nu poate fi goală.' };
  if (!['negative_feedback', 'positive_feedback', 'series', 'parallel'].includes(config.topology)) {
    return { matlabCode: '', steps, error: 'Topologia schemei nu este suportată.' };
  }
  const blockMap = new Map<string, BlockTF>();
  for (const b of config.blocks) {
    if (!b.num.length || !b.den.length || b.den.every(c => c === 0) ||
        [...b.num, ...b.den].some(c => !Number.isFinite(c))) {
      return { matlabCode: '', steps, error: `Coeficienți invalizi pentru blocul "${b.name}".` };
    }
    blockMap.set(b.name, b);
  }

  // Step 1: Show individual blocks
  const blockLatexParts = config.blocks.map(b =>
    `${b.name}(s) = ${tfToLatex(b.num, b.den)}`
  ).join(', \\quad ');

  steps.push({
    title: 'Funcțiile de transfer ale blocurilor',
    latex: blockLatexParts,
    explanation: 'Definim funcțiile de transfer individuale ale fiecărui bloc din schemă.',
  });

  // Compute forward path TF (series of blocks)
  let fwdNum = [1];
  let fwdDen = [1];
  for (const name of config.forwardPath) {
    const block = blockMap.get(name);
    if (!block) return { matlabCode: '', steps, error: `Blocul "${name}" nu a fost definit.` };
    fwdNum = polyMultiply(fwdNum, block.num);
    fwdDen = polyMultiply(fwdDen, block.den);
  }

  if (config.forwardPath.length > 1) {
    steps.push({
      title: 'Funcția de transfer pe calea directă (serie)',
      latex: `G_d(s) = ${config.forwardPath.join(' \\cdot ')} = ${tfToLatex(fwdNum, fwdDen)}`,
      explanation: 'Blocurile în serie se înmulțesc: numărătorii se înmulțesc, numitorii se înmulțesc.',
    });
  }

  // Compute feedback path TF
  let fbNum = [1];
  let fbDen = [1];
  const isUnityFeedback = config.feedbackPath.length === 0;

  if (!isUnityFeedback) {
    for (const name of config.feedbackPath) {
      const block = blockMap.get(name);
      if (!block) return { matlabCode: '', steps, error: `Blocul "${name}" nu a fost definit.` };
      fbNum = polyMultiply(fbNum, block.num);
      fbDen = polyMultiply(fbDen, block.den);
    }
    steps.push({
      title: 'Funcția de transfer pe calea de reacție',
      latex: `H(s) = ${tfToLatex(fbNum, fbDen)}`,
      explanation: 'Funcția de transfer din bucla de reacție.',
    });
  }

  if (config.topology === 'series') {
    // Just series, no feedback
    const matlabCode = `H = tf(${coeffsToPolyString(fwdNum)}, ${coeffsToPolyString(fwdDen)})`;
    steps.push({
      title: 'Rezultat: conexiune serie',
      latex: `H(s) = ${tfToLatex(fwdNum, fwdDen)}`,
    });
    return { matlabCode, steps };
  }

  if (config.topology === 'parallel') {
    let resNum = [0];
    let resDen = [1];
    for (const name of config.forwardPath) {
      const block = blockMap.get(name);
      if (!block) return { matlabCode: '', steps, error: `Blocul "${name}" nu a fost definit.` };
      resNum = polyAdd(polyMultiply(resNum, block.den), polyMultiply(block.num, resDen));
      resDen = polyMultiply(resDen, block.den);
    }
    const matlabCode = `H = tf(${coeffsToPolyString(resNum)}, ${coeffsToPolyString(resDen)})`;
    steps.push({ title: 'Rezultat: conexiune paralelă', latex: `H(s) = ${tfToLatex(resNum, resDen)}` });
    return { matlabCode, steps };
  }

  // Feedback topology
  // Closed-loop: H_cl = G_d / (1 ± G_d * H_fb)
  const openLoopNum = polyMultiply(fwdNum, fbNum);
  const openLoopDen = polyMultiply(fwdDen, fbDen);

  steps.push({
    title: `Funcția de transfer în buclă deschisă`,
    latex: `G_d(s) \\cdot ${isUnityFeedback ? '1' : 'H(s)'} = ${tfToLatex(openLoopNum, openLoopDen)}`,
    explanation: 'Produsul funcțiilor de transfer pe calea directă și calea de reacție.',
  });

  // Closed-loop denominator: den_fwd * den_fb ± num_fwd * num_fb
  const isNegative = config.topology === 'negative_feedback';
  const clDen = isNegative
    ? polyAdd(openLoopDen, openLoopNum)   // 1 + G*H
    : polySub(openLoopDen, openLoopNum);  // 1 - G*H

  // Closed-loop numerator: num_fwd * den_fb
  const clNum = polyMultiply(fwdNum, fbDen);

  const sign = isNegative ? '+' : '-';
  const fbType = isNegative ? 'negativă' : 'pozitivă';

  steps.push({
    title: `Formula sistemului cu reacție ${fbType}`,
    latex: `H_{cl}(s) = \\frac{G_d(s)}{1 ${sign} G_d(s) \\cdot ${isUnityFeedback ? '1' : 'H(s)'}} = \\frac{${coeffsToLatexPoly(clNum, 's')}}{${coeffsToLatexPoly(clDen, 's')}}`,
    explanation: `Pentru reacție ${fbType}: $H_{cl} = \\frac{G_d}{1 ${sign} G_d \\cdot H}$.`,
  });

  const matlabCode = `H = tf(${coeffsToPolyString(clNum)}, ${coeffsToPolyString(clDen)})`;

  steps.push({
    title: 'Cod MATLAB echivalent',
    latex: `\\texttt{H = tf(${coeffsToPolyString(clNum)}, ${coeffsToPolyString(clDen)})}`,
  });

  return { matlabCode, steps };
}

/* ═══════════════════════════════════════════════════════════════
   3. Parse block diagram from a simple text format
   Format:
     K = tf([1 6], [1 4])
     G = tf([2], [1 3 0])
     feedback: negative
     forward: K, G
     feedback_path:          (empty = unity)
   ═══════════════════════════════════════════════════════════════ */

export function parseBlockDiagramText(text: string): { config: BlockDiagramConfig; error?: string } {
  const lines = text.split('\n').map(l => l.trim()).filter(Boolean);
  const blocks: BlockTF[] = [];
  let topology: BlockDiagramConfig['topology'] = 'negative_feedback';
  let forwardPath: string[] = [];
  let feedbackPath: string[] = [];

  for (const line of lines) {
    // Check for tf definition: Name = tf([...], [...])
    const tfMatch = line.match(/^(\w+)\s*=\s*tf\(\s*\[([^\]]*)\]\s*,\s*\[([^\]]*)\]\s*\)\s*;?$/i);
    if (tfMatch) {
      const name = tfMatch[1];
      const parseCoefficients = (value: string): number[] | null => {
        const tokenPattern = '[+-]?(?:(?:\\d+(?:\\.\\d*)?)|(?:\\.\\d+))(?:[eE][+-]?\\d+)?';
        const tokens = value.trim() ? value.trim().split(/[\s,]+/) : [];
        if (!tokens.length || tokens.some(token => !new RegExp(`^${tokenPattern}$`).test(token))) return null;
        return tokens.map(Number);
      };
      const num = parseCoefficients(tfMatch[2]);
      const den = parseCoefficients(tfMatch[3]);
      if (!num || !den || den.every(n => n === 0)) {
        return { config: { blocks, topology, forwardPath, feedbackPath }, error: `Coeficienți invalizi pentru blocul "${name}".` };
      }
      blocks.push({ name, num, den });
      continue;
    }

    // Check for topology
    const topoMatch = line.match(/^(?:feedback|topology|tip)\s*:\s*(.+)/i);
    if (topoMatch) {
      const val = topoMatch[1].trim().toLowerCase();
      if (val.includes('negativ')) topology = 'negative_feedback';
      else if (val.includes('pozitiv') || val.includes('positive')) topology = 'positive_feedback';
      else if (val.includes('serie') || val.includes('series')) topology = 'series';
      else if (val.includes('paralel') || val.includes('parallel')) topology = 'parallel';
      else return { config: { blocks, topology, forwardPath, feedbackPath }, error: `Topologie necunoscută: "${val}".` };
      continue;
    }

    // Check for forward path
    const fwdMatch = line.match(/^(?:forward|direct|cale_directa|calea_directa)\s*:\s*(.+)/i);
    if (fwdMatch) {
      forwardPath = fwdMatch[1].split(/[\s,]+/).map(s => s.trim()).filter(Boolean);
      continue;
    }

    // Check for feedback path
    const fbMatch = line.match(/^(?:feedback_path|reactie|cale_reactie|calea_reactie)\s*:\s*(.+)/i);
    if (fbMatch) {
      const val = fbMatch[1].trim();
      if (val && val.toLowerCase() !== 'unity' && val !== '1' && val !== '') {
        feedbackPath = val.split(/[\s,]+/).map(s => s.trim()).filter(Boolean);
      }
      continue;
    }

    return { config: { blocks, topology, forwardPath, feedbackPath }, error: `Linie necunoscută: "${line}".` };
  }

  if (blocks.length === 0) {
    return { config: { blocks, topology, forwardPath, feedbackPath }, error: 'Nu s-au găsit definiții de blocuri (ex: K = tf([1], [1 2])).' };
  }

  // Default forward path: all blocks in order
  if (forwardPath.length === 0) {
    forwardPath = blocks.map(b => b.name);
  }

  return { config: { blocks, topology, forwardPath, feedbackPath } };
}
