"""Analiză performanțe temporale (sisteme de ordin I și II)."""

import sympy as sp
from ts_helper.models.system import System, s
from ts_helper.analysis.base import AnalysisResult, Step


def analyze_performance(system: System) -> AnalysisResult:
    """Analiză performanțe temporale cu extragerea parametrilor caracteristici."""
    result = AnalysisResult(
        title=f"Performanțe Temporale — {system.name}",
        theory_intro=(
            r"Performanțele temporale caracterizează comportarea sistemului la intrare treaptă: "
            r"suprareglajul ($$\sigma$$), timpul de vârf ($$t_{max}$$), timpul de stabilizare ($$t_s$$), "
            r"timpul de creștere ($$t_r$$). Pentru sisteme de ordin II standard, aceste mărimi "
            r"depind de factorul de amortizare $$\zeta$$ și pulsația naturală $$\omega_n$$."
        ),
    )

    H_expr = system.tf_expr
    order = system.order

    result.steps.append(Step(
        description="Funcția de transfer",
        formulas=[fr"H(s) = {sp.latex(H_expr)}"],
        interpretation=fr"Sistem de ordin {order}.",
    ))

    if order == 0:
        result.conclusion = (
            f"Sistem static de câștig {sp.latex(H_expr)}: nu are tranziție "
            "și este stabil în sens BIBO."
        )
        return result
    if order == 1 and system.is_strictly_proper:
        return _analyze_first_order(system, result)
    elif order == 2:
        return _analyze_second_order(system, result)
    else:
        return _analyze_general(system, result)


def _analyze_first_order(system: System, result: AnalysisResult) -> AnalysisResult:
    """Performanțe sistem ordin I: H(s) = k / (τs + 1)."""
    coeffs_den = system.den_coeffs
    coeffs_num = system.num_coeffs

    # Normalizare: H(s) = k / (τs + 1)
    a1 = coeffs_den[0]
    a0 = coeffs_den[1]
    tau = a1 / a0
    k = coeffs_num[-1] / a0

    result.steps.append(Step(
        description="Identificarea parametrilor de ordin I",
        formulas=[
            fr"H(s) = \frac{{k}}{{\tau s + 1}}",
            fr"\tau = {sp.latex(tau)} \text{{ s}}",
            fr"k = {sp.latex(k)}",
        ],
    ))

    t_r = 4 * tau
    slope = k / tau

    result.steps.append(Step(
        description="Performanțe temporale",
        formulas=[
            fr"\text{{Static gain: }} k = {sp.latex(k)}",
            fr"\text{{Time constant: }} \tau = {sp.latex(tau)} \text{{ s}}",
            fr"\text{{Rise time (2%): }} t_r = 4\tau = {sp.latex(t_r)} \text{{ s}}",
            fr"\text{{Slope at origin: }} k/\tau = {sp.latex(slope)}",
        ],
        interpretation=(
            fr"Sistemul atinge 63% din valoarea finală la $$t = \tau = {sp.latex(tau)}$$ s "
            fr"și se stabilizează (±2%) la $$t_r = {sp.latex(t_r)}$$ s."
        ),
    ))

    result.conclusion = (
        fr"Sistem de ordin I: $$k = {sp.latex(k)}$$, $$\tau = {sp.latex(tau)}$$ s, "
        fr"$$t_r = {sp.latex(t_r)}$$ s. Fără suprareglaj."
    )
    return result


def _analyze_second_order(system: System, result: AnalysisResult) -> AnalysisResult:
    """Performanțe sistem ordin II: H(s) = kωn² / (s² + 2ζωns + ωn²)."""
    coeffs_den = system.den_coeffs
    coeffs_num = system.num_coeffs

    # Normalizare numitor: s² + 2ζωn·s + ωn²
    a2 = coeffs_den[0]
    a1 = coeffs_den[1]
    a0 = coeffs_den[2]

    wn_sq = a0 / a2
    wn = sp.sqrt(wn_sq)
    zeta = a1 / (2 * sp.sqrt(a0 * a2))

    # Câștig static
    k_static = (coeffs_num[-1] / a2) / wn_sq if wn_sq != 0 else sp.S.Zero

    result.steps.append(Step(
        description=r"Comparare cu forma standard $$s^2 + 2\zeta\omega_n s + \omega_n^2$$",
        formulas=[
            fr"\omega_n^2 = {sp.latex(wn_sq)} \Rightarrow \omega_n = {sp.latex(sp.simplify(wn))} \text{{ rad/s}}",
            fr"2\zeta\omega_n = {sp.latex(a1/a2)} \Rightarrow \zeta = {sp.latex(sp.simplify(zeta))}",
            fr"k = {sp.latex(sp.simplify(k_static))}",
        ],
    ))

    # Clasificare regim
    zeta_val = sp.nsimplify(zeta)
    if zeta_val > 1:
        regime = "supraamortizat (2 poli reali distincți)"
    elif zeta_val == 1:
        regime = "amortizat critic (2 poli reali identici)"
    elif zeta_val > 0:
        regime = "subamortizat / oscilant amortizat (poli complex conjugați)"
    elif zeta_val == 0:
        regime = "oscilant neamortizat (poli pur imaginari)"
    else:
        regime = "instabil (ζ < 0)"

    result.steps.append(Step(
        description="Clasificarea regimului",
        formulas=[fr"\zeta = {sp.latex(sp.simplify(zeta))}"],
        interpretation=f"Regim: **{regime}**.",
    ))

    # Performanțe pentru 0 < ζ < 1
    zeta_s = sp.simplify(zeta)
    wn_s = sp.simplify(wn)

    if zeta_val > 0 and zeta_val < 1:
        wd = wn_s * sp.sqrt(1 - zeta_s**2)
        sigma = sp.exp(-sp.pi * zeta_s / sp.sqrt(1 - zeta_s**2))
        t_peak = sp.pi / wd
        t_settle = 4 / (zeta_s * wn_s)
        t_rise = sp.pi / wd  # aproximare simplificată

        perf_formulas = [
            fr"\omega_d = \omega_n\sqrt{{1-\zeta^2}} = {sp.latex(sp.simplify(wd))} \text{{ rad/s}}",
            fr"\sigma = e^{{-\pi\zeta/\sqrt{{1-\zeta^2}}}} = {sp.latex(sp.simplify(sigma))} \approx {sp.latex(sp.N(sigma, 4) * 100)}\%",
            fr"t_{{max}} = \frac{{\pi}}{{\omega_d}} = {sp.latex(sp.simplify(t_peak))} \text{{ s}}",
            fr"t_s \approx \frac{{4}}{{\zeta\omega_n}} = {sp.latex(sp.simplify(t_settle))} \text{{ s}}",
        ]

        result.steps.append(Step(
            description="Performanțe temporale (sistem subamortizat)",
            formulas=perf_formulas,
        ))

        result.conclusion = (
            fr"Sistem de ordin II subamortizat: $$\zeta = {sp.latex(zeta_s)}$$, "
            fr"$$\omega_n = {sp.latex(wn_s)}$$ rad/s, "
            fr"suprareglaj $$\sigma = {sp.latex(sp.N(sigma * 100, 4))}\%$$, "
            fr"$$t_s \approx {sp.latex(sp.simplify(t_settle))}$$ s."
        )
    else:
        result.conclusion = (
            fr"Sistem de ordin II ({regime}): $$\zeta = {sp.latex(zeta_s)}$$, "
            fr"$$\omega_n = {sp.latex(wn_s)}$$ rad/s."
        )

    return result


def _analyze_general(system: System, result: AnalysisResult) -> AnalysisResult:
    """Performanțe pentru sisteme de ordin superior — analiză prin poli dominanți."""
    poles = system.poles

    # Identificăm polii dominanți (cei mai apropiați de axa imaginară)
    stable_poles = [p for p in poles if sp.re(p) < 0]
    if not poles:
        result.conclusion = "Sistem static: nu există poli dominanți sau tranziție temporală."
        return result
    if not stable_poles:
        result.steps.append(Step(
            description="Analiza polilor dominanți",
            formulas=[],
            interpretation="Sistemul este instabil — performanțele temporale nu au sens fizic.",
        ))
        result.conclusion = "Sistemul este instabil — analiza performanțelor nu se aplică."
        return result

    dominant = max(stable_poles, key=lambda p: sp.re(p))
    sigma_d = sp.Abs(sp.re(dominant))

    result.steps.append(Step(
        description="Polul dominant",
        formulas=[fr"p_{{dom}} = {sp.latex(dominant)}"],
        interpretation=(
            fr"Polul dominant determină aproximativ comportarea tranzitorie. "
            fr"Timp de stabilizare estimat: $t_s \approx 4/|\text{{Re}}(p_{{dom}})| = "
            fr"{sp.latex(sp.simplify(4/sigma_d))}$ s."
        ),
    ))

    result.conclusion = (
        fr"Sistem de ordin {system.order}. Polul dominant: $${sp.latex(dominant)}$$. "
        fr"Timp de stabilizare estimat: $$\approx {sp.latex(sp.simplify(4/sigma_d))}$$ s."
    )
    return result
