"""Analiză în frecvență: Bode, Nyquist, margini de stabilitate, răspuns sinusoidal."""

import sympy as sp
from gui.models.system import System, s
from gui.analysis.base import AnalysisResult, Step
from gui.output.latex_utils import tf_to_latex

omega = sp.Symbol('omega', positive=True)


def analyze_frequency(system: System) -> AnalysisResult:
    """Analiză completă în frecvență."""
    result = AnalysisResult(
        title=fr"Analiza în Frecvență — {system.name}",
        theory_intro=(
            r"Analiza în frecvență studiază comportarea sistemului la intrări sinusoidale. "
            r"Diagrama Bode reprezintă modulul ($$|H(j\omega)|$$ în dB) și faza ($$\angle H(j\omega)$$) "
            r"în funcție de pulsație. Marginile de stabilitate (câștig și fază) indică robustețea."
        ),
    )

    H_expr = system.tf_expr

    # Pas 1: H(jω)
    H_jw = H_expr.subs(s, sp.I * omega)
    H_jw_simplified = sp.simplify(H_jw)

    result.steps.append(Step(
        description=r"Funcția de transfer în frecvență $$H(j\omega)$$",
        formulas=[
            f"H(s) = {sp.latex(H_expr)}",
            fr"H(j\omega) = {sp.latex(H_jw_simplified)}",
        ],
    ))

    # Pas 2: Modul și fază
    # Separăm partea reală și imaginară
    H_re = sp.re(H_jw_simplified)
    H_im = sp.im(H_jw_simplified)

    magnitude = sp.sqrt(H_re**2 + H_im**2)
    magnitude_simplified = sp.simplify(magnitude)
    phase = sp.atan2(H_im, H_re)

    result.steps.append(Step(
        description="Modulul și faza",
        formulas=[
            fr"|H(j\omega)| = {sp.latex(magnitude_simplified)}",
            fr"\angle H(j\omega) = \arctan\frac{{\text{{Im}}}}{{\text{{Re}}}} = {sp.latex(sp.simplify(phase))}",
        ],
    ))

    # Pas 3: Câștig static (ω→0) și câștig la frecvență infinită
    gain_dc = sp.limit(magnitude_simplified, omega, 0)
    gain_inf = sp.limit(magnitude_simplified, omega, sp.oo)

    result.steps.append(Step(
        description="Câștiguri limită",
        formulas=[
            fr"|H(j \cdot 0)| = {sp.latex(sp.simplify(gain_dc))}",
            fr"|H(j \cdot \infty)| = {sp.latex(sp.simplify(gain_inf))}",
        ],
        interpretation=(
            fr"Câștig la frecvență joasă: $${sp.latex(sp.simplify(gain_dc))}$$ "
            f"({'trece-jos' if gain_dc != 0 and gain_inf == 0 else 'trece-sus' if gain_dc == 0 else 'bandă'})."
        ),
    ))

    # Pas 4: Frecvențe de frângere (polii și zerourile)
    break_formulas = []
    for i, p in enumerate(system.poles):
        if p != 0 and sp.im(p) == 0:
            wc = sp.Abs(p)
            break_formulas.append(fr"\omega_{{p,{i+1}}} = |{sp.latex(p)}| = {sp.latex(wc)} \text{{ rad/s (pol)}}")
    for i, z in enumerate(system.zeros):
        if z != 0 and sp.im(z) == 0:
            wc = sp.Abs(z)
            break_formulas.append(fr"\omega_{{z,{i+1}}} = |{sp.latex(z)}| = {sp.latex(wc)} \text{{ rad/s (zero)}}")

    if break_formulas:
        result.steps.append(Step(
            description="Frecvențele de frângere",
            formulas=break_formulas,
            interpretation="La fiecare frecvență de frângere, panta diagramei Bode se modifică cu ±20 dB/dec.",
        ))

    # Pas 5: Margini de stabilitate (numeric)
    result.steps.append(Step(
        description="Marginile de stabilitate",
        formulas=[],
        interpretation=(
            "Marginea de câștig ($$G_m$$) și marginea de fază ($$P_m$$) se determină din diagramele Bode. "
            "Valorile exacte sunt calculate numeric și afișate pe grafic."
        ),
    ))

    result.conclusion = (
        fr"Analiza în frecvență completă. Câștig static: $${sp.latex(sp.simplify(gain_dc))}$$. "
        fr"Consultați diagramele Bode și Nyquist pentru detalii."
    )
    result.plots.extend(["bode", "nyquist"])
    return result


def analyze_sinusoidal_response(system: System, A: float, w0: float) -> AnalysisResult:
    """Calculează răspunsul permanent la intrare sinusoidală u(t) = A·sin(ω₀t)."""
    result = AnalysisResult(
        title=f"Răspuns Permanent Sinusoidal — {system.name}",
        theory_intro=(
            r"Dacă intrarea este $$u(t) = A \sin(\omega_0 t)$$, ieșirea la regim permanent este: "
            r"$$y_p(t) = A \cdot |H(j\omega_0)| \sin(\omega_0 t + \angle H(j\omega_0))$$."
        ),
    )

    H_expr = system.tf_expr
    w0_sym = sp.Rational(w0).limit_denominator(10**6) if isinstance(w0, float) else w0

    # H(jω₀)
    H_jw0 = H_expr.subs(s, sp.I * w0_sym)
    H_jw0_simplified = sp.simplify(H_jw0)

    re_part = sp.re(H_jw0_simplified)
    im_part = sp.im(H_jw0_simplified)

    mag = sp.simplify(sp.sqrt(re_part**2 + im_part**2))
    phase = sp.simplify(sp.atan2(im_part, re_part))

    result.steps.append(Step(
        description=fr"Calculul $$H(j\omega_0)$$ pentru \omega_0 = {w0}",
        formulas=[
            fr"H(j{w0}) = {sp.latex(H_jw0_simplified)}",
            fr"|H(j{w0})| = {sp.latex(mag)}",
            fr"\angle H(j{w0}) = {sp.latex(phase)} \text{{ rad}}",
        ],
    ))

    A_sym = sp.Rational(A).limit_denominator(10**6) if isinstance(A, float) else A
    y_amp = A_sym * mag

    result.steps.append(Step(
        description="Răspunsul permanent",
        formulas=[
            fr"y_p(t) = {sp.latex(A_sym)} \cdot {sp.latex(mag)} \sin({w0}t + {sp.latex(phase)})",
            fr"y_p(t) = {sp.latex(sp.simplify(y_amp))} \sin({w0}t + {sp.latex(phase)})",
        ],
    ))

    result.conclusion = (
        fr"$$y_p(t) = {sp.latex(sp.simplify(y_amp))} \sin({w0}t + {sp.latex(phase)})$$"
    )
    return result
