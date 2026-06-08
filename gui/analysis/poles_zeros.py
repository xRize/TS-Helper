"""Analiză poli-zerouri cu derivare completă."""

import sympy as sp
from gui.models.system import System, s
from gui.analysis.base import AnalysisResult, Step
from gui.output.latex_utils import tf_to_latex


def analyze_poles_zeros(system: System) -> AnalysisResult:
    """Analiză completă poli-zerouri cu pași de calcul."""
    result = AnalysisResult(
        title=fr"Analiza Polilor și Zerourilor — {system.name}",
        theory_intro=(
            "Polii sunt valorile lui $s$ pentru care numitorul funcției de transfer "
            "se anulează. Zerourile sunt valorile lui $s$ pentru care numărătorul "
            "se anulează. Polii determină stabilitatea și caracterul răspunsului, "
            "iar zerourile influențează amplitudinea componentelor."
        ),
    )

    # Pas 1: Funcția de transfer
    tf_latex = sp.latex(system.tf_expr)
    result.steps.append(Step(
        description="Funcția de transfer",
        formulas=[fr"H(s) = {tf_latex}"],
    ))

    # Pas 2: Calculul polilor
    den_latex = sp.latex(system.tf_den.as_expr())
    poles = system.poles
    pole_formulas = [fr"\text{{Denominator: }} {den_latex} = 0"]
    for i, p in enumerate(poles):
        pole_formulas.append(fr"p_{{{i+1}}} = {sp.latex(p)}")

    pole_step = Step(
        description="Calculul polilor (rădăcinile numitorului)",
        formulas=pole_formulas,
    )

    # Clasificare poli
    classifications = []
    for i, p in enumerate(poles):
        re_p = sp.re(p)
        im_p = sp.im(p)
        parts = []
        if im_p == 0:
            parts.append("real")
        else:
            parts.append("complex")
        if re_p < 0:
            parts.append("stabil (semiplanul stâng)")
        elif re_p == 0:
            parts.append("pe axa imaginară (la limita stabilității)")
        else:
            parts.append("instabil (semiplanul drept)")
        classifications.append(fr"$p_{{{i+1}}} = {sp.latex(p)}$ — {', '.join(parts)}")

    pole_step.interpretation = "\n".join(classifications)
    result.steps.append(pole_step)

    # Pas 3: Calculul zerourilor
    zeros = system.zeros
    if zeros:
        num_latex = sp.latex(system.tf_num.as_expr())
        zero_formulas = [fr"\text{{Numerator: }} {num_latex} = 0"]
        for i, z in enumerate(zeros):
            zero_formulas.append(fr"z_{{{i+1}}} = {sp.latex(z)}")
        result.steps.append(Step(
            description="Calculul zerourilor (rădăcinile numărătorului)",
            formulas=zero_formulas,
        ))
    else:
        result.steps.append(Step(
            description="Calculul zerourilor",
            formulas=[],
            interpretation="Sistemul nu are zerouri finite.",
        ))

    # Pas 4: Clasificarea stabilității externe (BIBO)
    n_stable = sum(1 for p in poles if sp.re(p) < 0)
    n_unstable = sum(1 for p in poles if sp.re(p) > 0)
    n_imag = sum(1 for p in poles if sp.re(p) == 0)

    if n_unstable > 0:
        stab_ext = fr"**Extern instabil** (BIBO instabil) — {n_unstable} pol(i) în semiplanul drept"
    elif n_imag > 0:
        stab_ext = fr"**La limita stabilității externe** — {n_imag} pol(i) pe axa imaginară"
    else:
        stab_ext = fr"**Extern stabil** (BIBO stabil) — toți polii în semiplanul stâng"

    result.steps.append(Step(
        description="Clasificarea stabilității externe (BIBO)",
        formulas=[],
        interpretation=stab_ext + ".",
    ))

    # Pas 5: Clasificarea regimului de funcționare
    regime = _classify_regime(poles)
    result.steps.append(Step(
        description="Clasificarea regimului de funcționare",
        formulas=[],
        interpretation=fr"Regim: **{regime}**.",
    ))

    # Concluzie
    parts = []
    parts.append(f"Sistemul are {len(poles)} pol(i) și {len(zeros)} zero(uri).")
    parts.append(stab_ext + ".")
    parts.append(f"Regim: **{regime}**.")

    result.conclusion = " ".join(parts)
    result.plots.append("pzmap")
    return result


def _classify_regime(poles: list) -> str:
    """Clasifică regimul de funcționare pe baza polilor.

    Regimuri posibile:
    - Aperiodic amortizat: toți polii reali negativi, distincți
    - Amortizat critic: poli reali negativi cu multiplicitate > 1
    - Oscilant amortizat: poli complex conjugați cu Re < 0
    - Oscilant neamortizat (periodic): poli pur imaginari (Re = 0, Im ≠ 0)
    - Aperiodic instabil: poli reali pozitivi
    - Oscilant instabil: poli complecși cu Re > 0
    """
    if not poles:
        return "nedeterminat (fără poli)"

    has_complex_stable = False      # Re < 0, Im ≠ 0
    has_complex_unstable = False     # Re > 0, Im ≠ 0
    has_pure_imaginary = False       # Re = 0, Im ≠ 0
    has_real_stable = False          # Re < 0, Im = 0
    has_real_unstable = False        # Re > 0, Im = 0
    has_real_zero = False            # s = 0
    has_repeated_real_stable = False

    # Verificăm multiplicitate
    real_stable_poles = []
    for p in poles:
        re_p = sp.re(p)
        im_p = sp.im(p)
        if im_p == 0:
            if re_p < 0:
                has_real_stable = True
                real_stable_poles.append(p)
            elif re_p > 0:
                has_real_unstable = True
            else:
                has_real_zero = True
        else:
            if re_p < 0:
                has_complex_stable = True
            elif re_p > 0:
                has_complex_unstable = True
            else:
                has_pure_imaginary = True

    # Verificăm poli reali stabili repetiți
    if len(real_stable_poles) != len(set(real_stable_poles)):
        has_repeated_real_stable = True

    # Clasificare
    regimes = []

    if has_real_unstable or has_complex_unstable:
        if has_complex_unstable:
            regimes.append("oscilant instabil")
        if has_real_unstable:
            regimes.append("aperiodic instabil")
        return " + ".join(regimes)

    if has_pure_imaginary:
        regimes.append("oscilant neamortizat (periodic)")

    if has_complex_stable:
        regimes.append("oscilant amortizat")

    if has_repeated_real_stable:
        regimes.append("amortizat critic")
    elif has_real_stable and not has_complex_stable:
        regimes.append("aperiodic amortizat")
    elif has_real_stable and has_complex_stable:
        # Polii reali contribuie cu componente aperiodice
        pass  # deja avem "oscilant amortizat"

    if has_real_zero:
        regimes.append("integrator (pol în origine)")

    if not regimes:
        return "nedeterminat"

    return " + ".join(regimes)
