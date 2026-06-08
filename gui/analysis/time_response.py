"""Analiză răspuns în timp: treaptă, impuls, rampă — cu derivare simbolică completă."""

import sympy as sp
from gui.models.system import System, s
from gui.analysis.base import AnalysisResult, Step
from gui.output.latex_utils import tf_to_latex
from gui.utils.validators import check_proper

t = sp.Symbol('t', positive=True)


def _partial_fraction_steps(Y_expr, label="Y(s)") -> list[Step]:
    """Generează pașii de descompunere în fracții parțiale."""
    steps = []

    # Pas: Expresia în s
    steps.append(Step(
        description=fr"Expresia {label} în domeniul Laplace",
        formulas=[fr"{label} = {sp.latex(Y_expr)}"],
    ))

    # Factorizare numitor
    num, den = sp.fraction(sp.cancel(Y_expr))
    den_factored = sp.factor(den)
    steps.append(Step(
        description="Factorizarea numitorului",
        formulas=[fr"{label} = \frac{{{sp.latex(num)}}}{{{sp.latex(den_factored)}}}"],
    ))

    # Descompunere fracții parțiale
    pf = sp.apart(Y_expr, s)
    steps.append(Step(
        description="Descompunerea în fracții parțiale",
        formulas=[fr"{label} = {sp.latex(pf)}"],
    ))

    # Calculul coeficienților prin metoda reziduurilor
    # Extragem termenii individuali
    terms = sp.Add.make_args(pf)
    if len(terms) > 1:
        coeff_formulas = []
        for term in terms:
            coeff_formulas.append(sp.latex(term))
        steps.append(Step(
            description="Termenii descompunerii",
            formulas=[fr"\text{{Term: }} {f}" for f in coeff_formulas],
        ))

    return steps


def _inverse_laplace_steps(Y_expr, label="y(t)") -> tuple[sp.Expr, list[Step]]:
    """Calculează transformata Laplace inversă cu pași."""
    steps = []

    # Descompunere fracții parțiale
    pf = sp.apart(Y_expr, s)

    # Transformata inversă
    y_t = sp.inverse_laplace_transform(Y_expr, s, t)
    # Simplificare
    y_t = sp.simplify(y_t)
    # Elimină Heaviside dacă e prezent
    y_t = y_t.rewrite(sp.Piecewise)
    y_t = sp.simplify(y_t.replace(sp.Heaviside(t), 1))

    steps.append(Step(
        description="Transformata Laplace inversă",
        formulas=[
            fr"{label} = \mathcal{{L}}^{{-1}}\{{{sp.latex(pf)}\}}",
            fr"{label} = {sp.latex(y_t)}",
        ],
    ))

    return y_t, steps


def analyze_step_response(system: System) -> AnalysisResult:
    """Analiză completă a răspunsului la treaptă unitară."""
    result = AnalysisResult(
        title=fr"Răspunsul la Treaptă Unitară — {system.name}",
        theory_intro=(
            r"Răspunsul la treaptă unitară se obține calculând $$Y(s) = H(s) \cdot \frac{1}{s}$$, "
            r"urmat de descompunerea în fracții parțiale și aplicarea transformatei Laplace inverse. "
            r"Valoarea finală se poate verifica prin Teorema Valorii Finale: "
            r"$$y(\infty) = \lim_{s \to 0} s \cdot Y(s)$$."
        ),
    )

    # Pas 1: Funcția de transfer
    tf_latex = sp.latex(system.tf_expr)
    result.steps.append(Step(
        description="Funcția de transfer",
        formulas=[fr"H(s) = {tf_latex}"],
    ))

    # Pas 2: Y(s) = H(s) / s
    Y_s = system.tf_expr / s
    Y_s_simplified = sp.cancel(Y_s)
    result.steps.append(Step(
        description=fr"Calculul $$Y(s)$$ pentru intrare treaptă unitară $$U(s) = 1/s$$",
        formulas=[
            fr"Y(s) = H(s) \cdot U(s) = {tf_latex} \cdot \frac{{1}}{{s}}",
            fr"Y(s) = {sp.latex(Y_s_simplified)}",
        ],
    ))

    # Pas 3: Fracții parțiale
    pf_steps = _partial_fraction_steps(Y_s_simplified, "Y(s)")
    result.steps.extend(pf_steps)

    # Pas 4: Transformata inversă
    y_t, inv_steps = _inverse_laplace_steps(Y_s_simplified, "y(t)")
    result.steps.extend(inv_steps)

    # Pas 5: Verificare TVF
    if system.is_stable:
        y_inf = sp.limit(s * Y_s_simplified, s, 0)
        result.steps.append(Step(
            description="Verificare prin Teorema Valorii Finale",
            formulas=[
                fr"y(\infty) = \lim_{{s \to 0}} s \cdot Y(s) = \lim_{{s \to 0}} {sp.latex(sp.cancel(s * Y_s_simplified))} = {sp.latex(y_inf)}",
            ],
            interpretation=fr"Valoarea finală a răspunsului la treaptă: $$y(\infty) = {sp.latex(y_inf)}$$.",
        ))
    else:
        result.steps.append(Step(
            description="Verificare Teorema Valorii Finale",
            formulas=[],
            interpretation="TVF nu se aplică — sistemul este instabil.",
        ))

    result.conclusion = fr"Răspunsul la treaptă: $$y(t) = {sp.latex(y_t)}$$"
    result.plots.append("step")
    return result


def analyze_impulse_response(system: System) -> AnalysisResult:
    """Analiză completă a răspunsului la impuls (funcția pondere)."""
    result = AnalysisResult(
        title=fr"Răspunsul la Impuls (Funcția Pondere) — {system.name}",
        theory_intro=(
            r"Răspunsul la impuls (funcția pondere) este $$h(t) = \mathcal{L}^{-1}\{H(s)\}$$. "
            r"Reprezintă răspunsul sistemului la intrarea $$u(t) = \delta(t)$$, adică $$U(s) = 1$$."
        ),
    )

    tf_latex = sp.latex(system.tf_expr)
    result.steps.append(Step(
        description="Funcția de transfer",
        formulas=[fr"H(s) = {tf_latex}"],
    ))

    # Y(s) = H(s) * 1 = H(s)
    Y_s = system.tf_expr
    result.steps.append(Step(
        description=fr"$$Y(s) = H(s) \cdot U(s) = H(s) \cdot 1 = H(s)$$",
        formulas=[fr"Y(s) = {tf_latex}"],
    ))

    # Fracții parțiale
    pf_steps = _partial_fraction_steps(Y_s, "H(s)")
    result.steps.extend(pf_steps)

    # Transformata inversă
    h_t, inv_steps = _inverse_laplace_steps(Y_s, "h(t)")
    result.steps.extend(inv_steps)

    result.conclusion = fr"Funcția pondere: $$h(t) = {sp.latex(h_t)}$$"
    result.plots.append("impulse")
    return result


def analyze_ramp_response(system: System) -> AnalysisResult:
    """Analiză completă a răspunsului la rampă unitară."""
    result = AnalysisResult(
        title=fr"Răspunsul la Rampă Unitară — {system.name}",
        theory_intro=(
            r"Răspunsul la rampă unitară se obține calculând $$Y(s) = H(s) \cdot \frac{1}{s^2}$$, "
            r"unde $$U(s) = 1/s^2$$ este transformata Laplace a rampei $$u(t) = t \cdot 1(t)$$."
        ),
    )

    tf_latex = sp.latex(system.tf_expr)
    Y_s = sp.cancel(system.tf_expr / s**2)

    result.steps.append(Step(
        description=fr"Calculul $$Y(s)$$ pentru intrare rampă",
        formulas=[
            fr"Y(s) = H(s) \cdot \frac{{1}}{{s^2}} = {sp.latex(Y_s)}",
        ],
    ))

    pf_steps = _partial_fraction_steps(Y_s, "Y(s)")
    result.steps.extend(pf_steps)

    y_t, inv_steps = _inverse_laplace_steps(Y_s, "y(t)")
    result.steps.extend(inv_steps)

    result.conclusion = fr"Răspunsul la rampă: $$y(t) = {sp.latex(y_t)}$$"
    return result
