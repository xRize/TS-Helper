"""Analiză Locul Rădăcinilor (Root Locus)."""

import sympy as sp
from ts_helper.models.system import System, s
from ts_helper.analysis.base import AnalysisResult, Step


def analyze_root_locus(system: System) -> AnalysisResult:
    """Analiză completă a locului rădăcinilor."""
    result = AnalysisResult(
        title=f"Locul Rădăcinilor — {system.name}",
        theory_intro=(
            "Locul rădăcinilor (Root Locus) arată traiectoria polilor sistemului în buclă închisă "
            "pe măsură ce câștigul $k$ variază de la $0$ la $\\infty$. Regulile de trasare: "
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
            f"\\text{{Poli }} (n={n}): " + ", ".join(f"p_{{{i+1}}} = {sp.latex(p)}" for i, p in enumerate(poles)),
            f"\\text{{Zerouri }} (m={m}): " + (", ".join(f"z_{{{i+1}}} = {sp.latex(z)}" for i, z in enumerate(zeros)) if zeros else "\\text{nu are}"),
        ],
    ))

    # Pas 2: Numărul de ramuri
    result.steps.append(Step(
        description="Numărul de ramuri",
        formulas=[f"\\text{{Număr ramuri}} = n = {n}"],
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
                f"n - m = {diff}",
                f"\\sigma_a = \\frac{{\\sum Re(p_i) - \\sum Re(z_i)}}{{n-m}} = "
                f"\\frac{{{sp.latex(sum_poles)} - {sp.latex(sum_zeros)}}}{{{diff}}} = {sp.latex(sigma_a)}",
                f"\\theta_k = \\frac{{(2k+1) \\cdot 180°}}{{{diff}}}: " +
                ", ".join(f"{a}°" for a in angles),
            ],
            interpretation=f"Centrul asimptotelor: $\\sigma_a = {sp.latex(sigma_a)}$.",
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
                f"\\text{{Singularități reale: }} {', '.join(sp.latex(x) for x in real_singularities)}",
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

    if breakaway_points:
        bp_real = [p for p in breakaway_points if sp.im(p) == 0]
        result.steps.append(Step(
            description="Punctele de desprindere (breakaway/break-in)",
            formulas=[
                f"\\frac{{d}}{{ds}}\\left(\\frac{{-N_d(s)}}{{N_n(s)}}\\right) = 0",
                f"\\text{{Soluții: }} " + ", ".join(sp.latex(p) for p in breakaway_points),
            ],
            interpretation=(
                f"Puncte reale candidate: {', '.join(sp.latex(p) for p in bp_real) if bp_real else 'niciun punct real'}. "
                "Se verifică dacă aparțin segmentelor LR de pe axa reală."
            ),
        ))

    # Pas 6: Intersecția cu axa jω
    result.steps.append(Step(
        description="Intersecția cu axa $j\\omega$",
        formulas=[],
        interpretation=(
            "Se determină prin criteriul Routh-Hurwitz aplicat polinomului caracteristic "
            "al buclei închise, identificând valoarea lui $k$ pentru care un rând devine zero."
        ),
    ))

    result.conclusion = (
        f"Locul rădăcinilor are {n} ramuri, pleacă din {n} poli și ajunge în "
        f"{m} zerouri" + (f" + {n-m} asimptote" if n > m else "") + "."
    )
    result.plots.append("rlocus")
    return result
