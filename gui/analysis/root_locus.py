"""Analiză Locul Rădăcinilor (Root Locus)."""

import sympy as sp
from gui.models.system import System, s
from gui.analysis.base import AnalysisResult, Step
from gui.output.latex_utils import tf_to_latex


def analyze_root_locus(system: System) -> AnalysisResult:
    """Analiză completă a locului rădăcinilor."""
    result = AnalysisResult(
        title=fr"Locul Rădăcinilor — {system.name}",
        theory_intro=(
        "Locul rădăcinilor (Root Locus) arată traiectoria polilor sistemului în buclă închisă "
        r"pe măsură ce câștigul $$k$$ variază de la $$0$$ la $$\infty$$. Regulile de trasare: "
        "ramurile pleacă din polii buclei deschise și ajung în zerouri (sau la infinit pe asimptote)."
    ),
    )

    poles = system.poles
    zeros = system.zeros
    n = len(poles)
    m = len(zeros)

    # Pas 1: Polii și zerourile
    result.steps.append(Step(
        description="Polii și zerourile sistemului în buclă deschisă",
        formulas=[
            fr"\text{{Poli }} (n={n}): " + ", ".join(fr"p_{{{i+1}}} = {sp.latex(p)}" for i, p in enumerate(poles)),
            fr"\text{{Zerouri }} (m={m}): " + (", ".join(fr"z_{{{i+1}}} = {sp.latex(z)}" for i, z in enumerate(zeros)) if zeros else r"\text{nu are}"),
        ],
    ))

    # Pas 2: Numărul de ramuri
    result.steps.append(Step(
        description="Numărul de ramuri",
        formulas=[fr"\text{{Număr ramuri}} = n = {n}"],
        interpretation=f"{n} ramuri pleacă din poli; {m} ajung în zerouri, {n-m} merg la infinit.",
    ))

    # Pas 3: Asimptote (dacă n > m)
    if n > m:
        diff = n - m
        # Centrul de greutate
        sum_poles = sum(sp.re(p) for p in poles)
        sum_zeros = sum(sp.re(z) for z in zeros)
        sigma_a = sp.simplify((sum_poles - sum_zeros) / diff)

        # Unghiuri
        angles = []
        for k_idx in range(diff):
            angle = sp.Rational((2 * k_idx + 1) * 180, diff)
            angles.append(angle)

        result.steps.append(Step(
            description="Asimptotele locului rădăcinilor",
            formulas=[
            fr"n - m = {diff}",
            fr"\sigma_a = \frac{{\sum Re(p_i) - \sum Re(z_i)}}{{n-m}} = "
            fr"\frac{{{sp.latex(sum_poles)} - {sp.latex(sum_zeros)}}}{{{diff}}} = {sp.latex(sigma_a)}",
            fr"\theta_k = \frac{{(2k+1) \cdot 180°}}{{{diff}}}: " +
            ", ".join(fr"{a}°" for a in angles),
        ],
        interpretation=fr"Centrul asimptotelor: $$\sigma_a = {sp.latex(sigma_a)}$$.",
        ))

    # Pas 4: Segmente pe axa reală
    real_singularities = sorted(
        [sp.re(p) for p in poles if sp.im(p) == 0] +
        [sp.re(z) for z in zeros if sp.im(z) == 0],
        reverse=True
    )
    if real_singularities:
        result.steps.append(Step(
            description="Segmente pe axa reală",
            formulas=[
                fr"\text{{Singularități reale: }} {', '.join(sp.latex(x) for x in real_singularities)}",
            ],
            interpretation=(
                "Un punct pe axa reală aparține LR dacă la dreapta sa se află "
                "un număr impar de poli și zerouri reale."
            ),
        ))

    # Pas 5: Puncte de desprindere (breakaway)
    H_expr = system.tf_expr
    num_expr = system.tf_num.as_expr()
    den_expr = system.tf_den.as_expr()
    # dk/ds = 0 echivalent cu d/ds(-den/num) = 0
    # adică num'*den - num*den' = 0
    num_d = sp.diff(num_expr, s)
    den_d = sp.diff(den_expr, s)
    breakaway_eq = sp.expand(num_d * den_expr - num_expr * den_d)
    breakaway_points = sp.solve(breakaway_eq, s)
    valid_breakaway = []
    for point in breakaway_points:
        point_numeric = complex(sp.N(point))
        if abs(point_numeric.imag) > 1e-8 or sp.simplify(num_expr.subs(s, point)) == 0:
            continue
        gain = sp.simplify(-den_expr.subs(s, point) / num_expr.subs(s, point))
        if abs(float(sp.im(sp.N(gain)))) <= 1e-8 and float(sp.re(sp.N(gain))) >= -1e-8:
            valid_breakaway.append((sp.re(sp.N(point, 12)), sp.re(sp.N(gain, 12))))
    result.breakawayPoints = breakaway_points
    result.validBreakawayPoints = valid_breakaway

    if breakaway_points:
        bp_real = [p for p in breakaway_points if sp.im(p) == 0]
        result.steps.append(Step(
            description="Punctele de desprindere (breakaway/break-in)",
            formulas=[
                r"\frac{d}{ds}\left(\frac{-P(s)}{Z(s)}\right) = 0",
                fr"\text{{Soluții algebrice: }} " + ", ".join(sp.latex(p) for p in breakaway_points),
                fr"\text{{Candidați validați pentru }} K \geq 0: " + (
                    ", ".join(
                        fr"s={sp.N(point, 8)},\ K={sp.latex(sp.simplify(gain))}"
                        for point, gain in valid_breakaway
                    ) or r"niciunul"
                ),
            ],
            interpretation=(
                fr"Puncte reale candidate: {', '.join(sp.latex(p) for p in bp_real) if bp_real else 'niciun punct real'}. "
                fr"Sunt păstrate doar punctele cu K=-D(s)/N(s) \geq 0."
            ),
        ))

    # Pas 6: Intersecția cu axa jω
    crossings = _imaginary_axis_crossings(num_expr, den_expr)
    result.imaginaryAxisCrossings = crossings
    result.steps.append(Step(
        description="Intersecția cu axa $$j\\omega$$",
        formulas=(
            [
                fr"K = {sp.latex(sp.simplify(gain))},\quad s = {sp.latex(sp.simplify(pole))}"
                for gain, pole in crossings
            ] or [r"Nu există traversări pentru K \\geq 0."]
        ),
        interpretation=(
            "Se determină prin criteriul Routh-Hurwitz aplicat polinomului caracteristic "
            "al buclei închise; valorile afișate satisfac exact "
            "$$D(j\\omega)+K N(j\\omega)=0$$ pentru $$K\\geq0$$."
        ),
        ))

    result.conclusion = (
        fr"Locul rădăcinilor are {n} ramuri, pleacă din {n} poli și ajunge în "
        fr"{m} zerouri" + (f" + {n-m} asimptote" if n > m else "") + "."
    )
    result.plots.append("rlocus")
    return result


def _imaginary_axis_crossings(num_expr, den_expr):
    """Returnează perechi (K, s) pentru traversările exacte ale axei jω."""
    x = sp.Symbol("x", real=True)
    crossings = []
    num_poly = sp.Poly(num_expr, s)
    den_poly = sp.Poly(den_expr, s)

    def parity_poly(poly, odd):
        degree = poly.degree()
        expression = sp.S.Zero
        for power in range(degree + 1):
            if power % 2 == (1 if odd else 0):
                coefficient = poly.nth(power)
                expression += coefficient * (-1) ** (power // 2) * x ** ((power - (1 if odd else 0)) // 2)
        return sp.Poly(expression, x)

    num_even = parity_poly(num_poly, False).as_expr()
    num_odd = parity_poly(num_poly, True).as_expr()
    den_even = parity_poly(den_poly, False).as_expr()
    den_odd = parity_poly(den_poly, True).as_expr()

    num_at_zero = num_expr.subs(s, 0)
    if num_at_zero != 0:
        gain_zero = sp.simplify(-den_expr.subs(s, 0) / num_at_zero)
        if gain_zero.is_real and float(sp.N(gain_zero)) >= -1e-8:
            crossings.append((gain_zero, sp.S.Zero))

    elimination = sp.Poly(sp.expand(den_even * num_odd - den_odd * num_even), x)
    if not elimination.is_zero and elimination.degree() > 0:
        for x_value in sp.nroots(elimination.as_expr()):
            x_numeric = complex(x_value)
            if abs(x_numeric.imag) > 1e-8 or x_numeric.real <= 1e-8:
                continue
            omega = sp.sqrt(sp.re(x_value))
            num_value = sp.N((num_even + sp.I * omega * num_odd).subs(x, x_value))
            den_value = sp.N((den_even + sp.I * omega * den_odd).subs(x, x_value))
            if abs(complex(num_value)) > 1e-10:
                gain = sp.N(-den_value / num_value)
                if abs(complex(gain).imag) <= 1e-7 and float(complex(gain).real) >= -1e-8:
                    pole = sp.I * omega
                    if not any(abs(complex(sp.N(gain - old_gain))) < 1e-7 for old_gain, _ in crossings):
                        crossings.append((sp.nsimplify(gain), pole))
    return crossings
