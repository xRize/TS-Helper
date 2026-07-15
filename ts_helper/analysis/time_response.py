"""Analiză răspuns în timp: treaptă, impuls, rampă — cu derivare simbolică completă."""

import sympy as sp
import numpy as np
from math import factorial
from scipy import signal as sig
from ts_helper.models.system import System, s
from ts_helper.analysis.base import AnalysisResult, Step
from ts_helper.utils.validators import check_proper

t = sp.Symbol('t', positive=True)


def _get_num_den_floats(system: System):
    """Extract float coefficient lists from a System."""
    num = [float(c) for c in system.num_coeffs]
    den = [float(c) for c in system.den_coeffs]
    return num, den


def _fmt(val, decimals=4):
    """Format a complex/real number for LaTeX display."""
    if isinstance(val, complex) or (isinstance(val, np.complexfloating)):
        re_v, im_v = float(np.real(val)), float(np.imag(val))
        if abs(im_v) < 1e-10:
            return _fmt(re_v, decimals)
        sign = '+' if im_v >= 0 else '-'
        return f"{re_v:.{decimals}f} {sign} {abs(im_v):.{decimals}f}j"
    val = float(np.real(val))
    if abs(val - round(val)) < 1e-10:
        return str(int(round(val)))
    return f"{val:.{decimals}f}"


def _residue_to_time_latex(residues, poles, direct_terms):
    """Build a LaTeX expression for y(t) from residue expansion."""
    parts = []
    used = set()
    for i, (r, p) in enumerate(zip(residues, poles)):
        if i in used:
            continue
        same_pole = [j for j in range(i, len(poles))
                     if j not in used and abs(poles[j] - p) < 1e-8]
        for j in same_pole:
            used.add(j)
        re_r, im_r = float(np.real(r)), float(np.imag(r))
        re_p, im_p = float(np.real(p)), float(np.imag(p))

        if abs(im_p) < 1e-10:
            # For a repeated pole, scipy orders residues by increasing
            # denominator power: r_j/(s-p)^(j+1).
            for j in same_pole:
                coeff = complex(residues[j])
                if abs(coeff) < 1e-10:
                    continue
                power = j - i
                factor = "" if power == 0 else f"\\frac{{t^{{{power}}}}}{{{factorial(power)}}}"
                exp_part = "" if abs(re_p) < 1e-10 else f"e^{{{_fmt(re_p)}t}}"
                parts.append(f"{_fmt(coeff.real)} {factor} {exp_part}".strip())
        else:
            if len(same_pole) > 1:
                parts.append(f"{_fmt(re_r)} e^{{{_fmt(re_p)}t}}")
                continue
            # Complex conjugate pair — combine into real sinusoidal form
            # Find conjugate
            for j in range(i + 1, len(poles)):
                if j not in used and abs(np.real(poles[j]) - re_p) < 1e-10 and abs(np.imag(poles[j]) + im_p) < 1e-10:
                    used.add(j)
                    break
            # 2*Re(r)*e^(σt)*cos(ωt) - 2*Im(r)*e^(σt)*sin(ωt)
            sigma = re_p
            omega = abs(im_p)
            A = 2 * re_r
            B = -2 * im_r
            exp_part = f"e^{{{_fmt(sigma)}t}}" if abs(sigma) > 1e-10 else ""
            cos_part = f"{_fmt(A)} {exp_part} \\cos({_fmt(omega)}t)" if abs(A) > 1e-10 else ""
            sin_sign = "+" if B >= 0 else "-"
            sin_part = f"{sin_sign} {_fmt(abs(B))} {exp_part} \\sin({_fmt(omega)}t)" if abs(B) > 1e-10 else ""
            combined = f"{cos_part} {sin_part}".strip()
            if combined:
                parts.append(combined)

    for d in direct_terms:
        if abs(d) > 1e-10:
            parts.append(f"{_fmt(d)} \\delta(t)")

    return " + ".join(parts) if parts else "0"


def _partial_fraction_steps_numerical(num_coeffs, den_coeffs, label="Y(s)") -> list[Step]:
    """Generate partial fraction steps using scipy (fast, numerical)."""
    steps = []

    r, p, k = sig.residue(num_coeffs, den_coeffs)

    # Show the expression
    pf_parts = []
    for ri, pi in zip(r, p):
        ri_s = _fmt(ri)
        pi_s = _fmt(pi)
        if abs(np.imag(pi)) < 1e-10 and abs(np.real(pi)) < 1e-10:
            pf_parts.append(f"\\frac{{{ri_s}}}{{s}}")
        elif abs(np.imag(pi)) < 1e-10:
            pf_parts.append(f"\\frac{{{ri_s}}}{{s - ({pi_s})}}")
        else:
            pf_parts.append(f"\\frac{{{ri_s}}}{{s - ({pi_s})}}")

    pf_latex = " + ".join(pf_parts)
    if len(k) > 0 and any(abs(ki) > 1e-10 for ki in k):
        pf_latex += " + " + " + ".join(_fmt(ki) for ki in k if abs(ki) > 1e-10)

    steps.append(Step(
        description="Descompunerea în fracții parțiale (reziduuri numerice)",
        formulas=[fr"{label} = {pf_latex}"],
        interpretation="Reziduurile sunt calculate numeric pentru eficiență.",
    ))

    # Show residue table
    res_formulas = []
    for i, (ri, pi) in enumerate(zip(r, p)):
        res_formulas.append(
            fr"r_{{{i+1}}} = {_fmt(ri)}, \quad p_{{{i+1}}} = {_fmt(pi)}"
        )
    steps.append(Step(
        description="Reziduurile și polii corespunzători",
        formulas=res_formulas,
    ))

    return steps, r, p, k


def _partial_fraction_steps(Y_expr, label="Y(s)") -> list[Step]:
    """Generează pașii de descompunere în fracții parțiale (simbolic)."""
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
    """Calculează transformata Laplace inversă cu pași (simbolic, doar pt ordin ≤ 2)."""
    steps = []

    pf = sp.apart(Y_expr, s)

    y_t = sp.inverse_laplace_transform(Y_expr, s, t)
    y_t = sp.simplify(y_t)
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


def _inverse_laplace_numerical(num_coeffs, den_coeffs, label="y(t)"):
    """Compute inverse Laplace via residues (fast, numerical)."""
    steps = []
    r, p, k = sig.residue(num_coeffs, den_coeffs)

    y_latex = _residue_to_time_latex(r, p, k)

    steps.append(Step(
        description="Transformata Laplace inversă (din reziduuri)",
        formulas=[
            fr"{label} = \sum_{{i}} r_i \cdot e^{{p_i t}}",
            fr"{label} = {y_latex}",
        ],
        interpretation=(
            r"Fiecare reziduu $$r_i$$ corespunde unui pol $$p_i$$: "
            r"$$\mathcal{L}^{-1}\left\{\frac{r_i}{s - p_i}\right\} = r_i e^{p_i t}$$. "
            r"Polii complecși conjugați se combină în termeni sinusoidali amortizați."
        ),
    ))

    return y_latex, steps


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

    num_f, den_f = _get_num_den_floats(system)
    use_numerical = system.order > 2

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

    if use_numerical:
        # Numerical path: multiply den by [1, 0] to add 1/s
        den_step = list(np.convolve(den_f, [1, 0]))
        pf_steps, r, p, k = _partial_fraction_steps_numerical(num_f, den_step, "Y(s)")
        result.steps.extend(pf_steps)

        y_latex, inv_steps = _inverse_laplace_numerical(num_f, den_step, "y(t)")
        result.steps.extend(inv_steps)
        conclusion_yt = y_latex
    else:
        # Symbolic path (fast for order ≤ 2)
        pf_steps = _partial_fraction_steps(Y_s_simplified, "Y(s)")
        result.steps.extend(pf_steps)

        y_t, inv_steps = _inverse_laplace_steps(Y_s_simplified, "y(t)")
        result.steps.extend(inv_steps)
        conclusion_yt = sp.latex(y_t)

    # Verificare TVF
    if system.is_stable:
        y_inf = sp.limit(s * Y_s_simplified, s, 0)
        result.steps.append(Step(
            description="Verificare prin Teorema Valorii Finale",
            formulas=[
                fr"y(\infty) = \lim_{{s \to 0}} s \cdot Y(s) = {sp.latex(y_inf)}",
            ],
            interpretation=fr"Valoarea finală a răspunsului la treaptă: $$y(\infty) = {sp.latex(y_inf)}$$.",
        ))
    else:
        result.steps.append(Step(
            description="Verificare Teorema Valorii Finale",
            formulas=[],
            interpretation="TVF nu se aplică — sistemul este instabil.",
        ))

    result.conclusion = fr"Răspunsul la treaptă: $$y(t) = {conclusion_yt}$$"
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

    num_f, den_f = _get_num_den_floats(system)
    use_numerical = system.order > 2

    tf_latex = sp.latex(system.tf_expr)
    result.steps.append(Step(
        description="Funcția de transfer",
        formulas=[fr"H(s) = {tf_latex}"],
    ))

    # Y(s) = H(s) * 1 = H(s)
    result.steps.append(Step(
        description=fr"$$Y(s) = H(s) \cdot U(s) = H(s) \cdot 1 = H(s)$$",
        formulas=[fr"Y(s) = {tf_latex}"],
    ))

    if use_numerical:
        pf_steps, r, p, k = _partial_fraction_steps_numerical(num_f, den_f, "H(s)")
        result.steps.extend(pf_steps)

        h_latex, inv_steps = _inverse_laplace_numerical(num_f, den_f, "h(t)")
        result.steps.extend(inv_steps)
        conclusion_ht = h_latex
    else:
        Y_s = system.tf_expr
        pf_steps = _partial_fraction_steps(Y_s, "H(s)")
        result.steps.extend(pf_steps)

        h_t, inv_steps = _inverse_laplace_steps(Y_s, "h(t)")
        result.steps.extend(inv_steps)
        conclusion_ht = sp.latex(h_t)

    result.conclusion = fr"Funcția pondere: $$h(t) = {conclusion_ht}$$"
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

    num_f, den_f = _get_num_den_floats(system)
    use_numerical = system.order > 2

    tf_latex = sp.latex(system.tf_expr)
    Y_s = sp.cancel(system.tf_expr / s**2)

    result.steps.append(Step(
        description=fr"Calculul $$Y(s)$$ pentru intrare rampă",
        formulas=[
            fr"Y(s) = H(s) \cdot \frac{{1}}{{s^2}} = {sp.latex(Y_s)}",
        ],
    ))

    if use_numerical:
        den_ramp = list(np.convolve(den_f, [1, 0, 0]))  # multiply den by s^2
        pf_steps, r, p, k = _partial_fraction_steps_numerical(num_f, den_ramp, "Y(s)")
        result.steps.extend(pf_steps)

        y_latex, inv_steps = _inverse_laplace_numerical(num_f, den_ramp, "y(t)")
        result.steps.extend(inv_steps)
        conclusion_yt = y_latex
    else:
        pf_steps = _partial_fraction_steps(Y_s, "Y(s)")
        result.steps.extend(pf_steps)

        y_t, inv_steps = _inverse_laplace_steps(Y_s, "y(t)")
        result.steps.extend(inv_steps)
        conclusion_yt = sp.latex(y_t)

    result.conclusion = fr"Răspunsul la rampă: $$y(t) = {conclusion_yt}$$"
    return result
