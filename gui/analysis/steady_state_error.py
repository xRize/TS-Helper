"""Analiză eroare staționară la regim permanent."""

import sympy as sp
from gui.models.system import System, s
from gui.analysis.base import AnalysisResult, Step
from gui.output.latex_utils import tf_to_latex


def analyze_steady_state_error(system: System) -> AnalysisResult:
    """Analiză completă a erorii staționare."""
    result = AnalysisResult(
        title=f"Eroarea Staționară — {system.name}",
        theory_intro=(
            "Eroarea staționară măsoară diferența dintre referință și ieșire la regim permanent. "
            "Se calculează folosind Teorema Valorii Finale: "
            r"$$e_{st} = \lim_{s \to 0} \frac{s \cdot R(s)}{1 + H_{des}(s)}$$. "
            "Tipul sistemului (numărul de integratori) determină capacitatea de urmărire."
        ),
    )

    H_expr = system.tf_expr

    # Pas 1: Identificarea tipului sistemului
    sys_type = system.system_type
    result.steps.append(Step(
        description="Identificarea tipului sistemului",
        formulas=[fr"H(s) = {sp.latex(H_expr)}"],
        interpretation=(
            f"Sistemul are **{sys_type} integrator(i)** (pol(i) în $$s=0$$) → "
            f"**Sistem de tip {sys_type}**."
        ),
    ))

    # Pas 2: Constantele de eroare
    kp = sp.limit(H_expr, s, 0)
    kv = sp.limit(s * H_expr, s, 0)
    ka = sp.limit(s**2 * H_expr, s, 0)

    # Pentru reacție unitară negativă, caracteristica buclei închise este
    # D_cl(s) = D(s) + N(s). Teorema valorii finale este validă doar dacă
    # această buclă este stabilă.
    closed_loop_den = sp.Poly(
        sp.expand(system.tf_den.as_expr() + system.tf_num.as_expr()), s
    )
    closed_loop_poles = sp.nroots(closed_loop_den.as_expr())
    closed_loop_stable = all(float(sp.re(pole)) < -1e-10 for pole in closed_loop_poles)
    result.steps.append(Step(
        description="Verificarea stabilității buclei închise",
        formulas=[
            fr"D_{{cl}}(s) = D(s) + N(s) = {sp.latex(closed_loop_den.as_expr())}",
            r"Polii buclei închise: " + ", ".join(sp.latex(pole) for pole in closed_loop_poles),
        ],
        interpretation=(
            "Bucla închisă este stabilă; se poate aplica Teorema Valorii Finale."
            if closed_loop_stable
            else "Bucla închisă este instabilă; eroarea nu converge la o valoare staționară finită."
        ),
    ))

    result.steps.append(Step(
        description="Calculul constantelor de eroare",
        formulas=[
            fr"k_p = \lim_{{s \to 0}} H(s) = {sp.latex(kp)}",
            fr"k_v = \lim_{{s \to 0}} s \cdot H(s) = {sp.latex(kv)}",
            fr"k_a = \lim_{{s \to 0}} s^2 \cdot H(s) = {sp.latex(ka)}",
        ],
    ))

    # Pas 3: Eroarea la treaptă
    if not closed_loop_stable:
        e_step = sp.nan
        e_step_latex = r"\text{nedefinită}"
    elif kp == sp.oo:
        e_step = sp.S.Zero
        e_step_latex = "0"
    else:
        e_step = 1 / (1 + kp)
        e_step_latex = sp.latex(sp.simplify(e_step))

    result.steps.append(Step(
        description="Eroarea staționară la treaptă unitară ($$R(s) = 1/s$$)",
        formulas=[
            fr"e_{{st,treapta}} = \frac{{1}}{{1 + k_p}} = \frac{{1}}{{1 + {sp.latex(kp)}}} = {e_step_latex}",
        ],
        interpretation=(
            fr"Eroarea la treaptă: $$e_{{st}} = {e_step_latex}$$."
            + (" Sistemul urmărește perfect treapta." if e_step == 0 else "")
        ),
    ))

    # Pas 4: Eroarea la rampă
    if not closed_loop_stable:
        e_ramp = sp.oo
        e_ramp_latex = r"\infty\;\text{(divergență)}"
    elif kv == sp.oo:
        e_ramp = sp.S.Zero
        e_ramp_latex = "0"
    elif kv == 0:
        e_ramp = sp.oo
        e_ramp_latex = "\\infty"
    else:
        e_ramp = 1 / kv
        e_ramp_latex = sp.latex(sp.simplify(e_ramp))

    result.steps.append(Step(
        description="Eroarea staționară la rampă unitară ($$R(s) = 1/s^2$$)",
        formulas=[
            fr"e_{{st,rampa}} = \frac{{1}}{{k_v}} = \frac{{1}}{{{sp.latex(kv)}}} = {e_ramp_latex}",
        ],
        interpretation=fr"Eroarea la rampă: $$e_{{st}} = {e_ramp_latex}$$.",
    ))

    # Pas 5: Eroarea la parabolă
    if not closed_loop_stable:
        e_parab = sp.oo
        e_parab_latex = r"\infty\;\text{(divergență)}"
    elif ka == sp.oo:
        e_parab = sp.S.Zero
        e_parab_latex = "0"
    elif ka == 0:
        e_parab = sp.oo
        e_parab_latex = "\\infty"
    else:
        e_parab = 1 / ka
        e_parab_latex = sp.latex(sp.simplify(e_parab))

    result.steps.append(Step(
        description="Eroarea staționară la parabolă ($$R(s) = 1/s^3$$)",
        formulas=[
            fr"e_{{st,parabola}} = \frac{{1}}{{k_a}} = \frac{{1}}{{{sp.latex(ka)}}} = {e_parab_latex}",
        ],
    ))

    # Tabel rezumat
    result.steps.append(Step(
        description="Rezumat erori staționare",
        formulas=[],
        interpretation=(
            fr"| Intrare | Eroare |\n"
            fr"|---------|--------|\n"
            fr"| Treaptă | $${e_step_latex}$$ |\n"
            fr"| Rampă | $${e_ramp_latex}$$ |\n"
            fr"| Parabolă | $${e_parab_latex}$$ |"
        ),
    ))

    if closed_loop_stable:
        result.conclusion = (
            fr"Sistem de **tip {sys_type}**: "
            fr"eroare la treaptă = $${e_step_latex}$$, "
            fr"eroare la rampă = $${e_ramp_latex}$$, "
            fr"eroare la parabolă = $${e_parab_latex}$$."
        )
    else:
        result.conclusion = (
            fr"Bucla închisă este **instabilă**, deci Teorema Valorii Finale nu este aplicabilă: "
            fr"eroarea nu converge la o valoare staționară finită. "
            fr"Valorile formale ale constantelor sunt k_p = $${sp.latex(kp)}$$, "
            fr"k_v = $${sp.latex(kv)}$$ și k_a = $${sp.latex(ka)}$$."
        )

    return result
