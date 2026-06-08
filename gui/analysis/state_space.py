"""Analiză în spațiul stărilor: controlabilitate, observabilitate, forme canonice."""

import sympy as sp
from gui.models.system import System, s
from gui.analysis.base import AnalysisResult, Step
from gui.output.latex_utils import tf_to_latex


def controllability_matrix(A: sp.Matrix, B: sp.Matrix) -> sp.Matrix:
    """Calculează matricea de controlabilitate Q_c = [B AB A²B ... A^{n-1}B]."""
    n = A.shape[0]
    cols = [B]
    for i in range(1, n):
        cols.append(A**i * B)
    result = cols[0]
    for c in cols[1:]:
        result = result.row_join(c)
    return result


def observability_matrix(A: sp.Matrix, C: sp.Matrix) -> sp.Matrix:
    """Calculează matricea de observabilitate Q_o = [C; CA; CA²; ... CA^{n-1}]."""
    n = A.shape[0]
    rows = [C]
    for i in range(1, n):
        rows.append(C * A**i)
    result = rows[0]
    for r in rows[1:]:
        result = result.col_join(r)
    return result


def analyze_state_space(system: System) -> AnalysisResult:
    """Analiză completă în spațiul stărilor."""
    result = AnalysisResult(
        title=fr"Analiza în Spațiul Stărilor — {system.name}",
        theory_intro=(
            "Analiza în spațiul stărilor verifică proprietățile structurale ale sistemului: "
            "controlabilitatea (posibilitatea de a duce sistemul în orice stare prin intrare), "
            "observabilitatea (posibilitatea de a determina starea din ieșire) și minimalitatea "
            "(realizare de ordin minim, echivalentă cu controlabilitate + observabilitate simultane)."
        ),
    )

    # Obținem matricele SS (din FCC dacă nu sunt definite)
    if system.ss_A is not None:
        A, B, C, D = system.ss_A, system.ss_B, system.ss_C, system.ss_D
        result.steps.append(Step(
            description="Matricele spațiului stărilor (date)",
            formulas=[
                fr"A = {sp.latex(A)}",
                fr"B = {sp.latex(B)}",
                fr"C = {sp.latex(C)}",
                fr"D = {sp.latex(D)}",
            ],
        ))
    else:
        A, B, C, D = system.to_ss_fcc()
        result.steps.append(Step(
            description="Matricele spațiului stărilor (Forma Canonică de Control)",
            formulas=[
                fr"A = {sp.latex(A)}",
                fr"B = {sp.latex(B)}",
                fr"C = {sp.latex(C)}",
                fr"D = {sp.latex(D)}",
            ],
            interpretation="Matricele au fost obținute prin conversia TF → FCC.",
        ))

    n = A.shape[0]

    # Controlabilitate
    Qc = controllability_matrix(A, B)
    rank_Qc = Qc.rank()
    det_Qc = Qc.det() if Qc.shape[0] == Qc.shape[1] else None

    ctrl_formulas = [fr"Q_c = [B \quad AB \quad \dots \quad A^{{{n-1}}}B] = {sp.latex(Qc)}"]
    if det_Qc is not None:
        ctrl_formulas.append(fr"\det(Q_c) = {sp.latex(sp.simplify(det_Qc))}")
    ctrl_formulas.append(fr"\text{{rang}}(Q_c) = {rank_Qc}")

    is_controllable = rank_Qc == n
    result.steps.append(Step(
        description="Verificarea controlabilității",
        formulas=ctrl_formulas,
        interpretation=(
            f"rang($$Q_c$$) = {rank_Qc} {'=' if is_controllable else '≠'} {n} (ordinul sistemului). "
            f"Sistemul {'**este controlabil**' if is_controllable else '**nu este controlabil**'}."
        ),
    ))

    # Observabilitate
    Qo = observability_matrix(A, C)
    rank_Qo = Qo.rank()
    det_Qo = Qo.det() if Qo.shape[0] == Qo.shape[1] else None

    obs_formulas = [fr"Q_o = \begin{{bmatrix}} C \\ CA \\ \vdots \\ CA^{{{n-1}}} \end{{bmatrix}} = {sp.latex(Qo)}"]
    if det_Qo is not None:
        obs_formulas.append(fr"\det(Q_o) = {sp.latex(sp.simplify(det_Qo))}")
    obs_formulas.append(fr"\text{{rang}}(Q_o) = {rank_Qo}")

    is_observable = rank_Qo == n
    result.steps.append(Step(
        description="Verificarea observabilității",
        formulas=obs_formulas,
        interpretation=(
            f"rang($$Q_o$$) = {rank_Qo} {'=' if is_observable else '≠'} {n} (ordinul sistemului). "
            f"Sistemul {'**este observabil**' if is_observable else '**nu este observabil**'}."
        ),
    ))

    # Minimalitate
    is_minimal = is_controllable and is_observable
    result.steps.append(Step(
        description="Verificarea minimalității",
        formulas=[],
        interpretation=(
            f"Sistemul {'**este minimal**' if is_minimal else '**nu este minimal**'} "
            f"(controlabil: {'da' if is_controllable else 'nu'}, "
            f"observabil: {'da' if is_observable else 'nu'})."
        ),
    ))

    # FCC și FCO
    A_fcc, B_fcc, C_fcc, D_fcc = system.to_ss_fcc()
    result.steps.append(Step(
        description="Forma Canonică de Control (FCC)",
        formulas=[
            fr"A_{{FCC}} = {sp.latex(A_fcc)}",
            fr"B_{{FCC}} = {sp.latex(B_fcc)}",
            fr"C_{{FCC}} = {sp.latex(C_fcc)}",
            fr"D_{{FCC}} = {sp.latex(D_fcc)}",
        ],
    ))

    A_fco, B_fco, C_fco, D_fco = system.to_ss_fco()
    result.steps.append(Step(
        description="Forma Canonică de Observare (FCO)",
        formulas=[
            fr"A_{{FCO}} = A_{{FCC}}^T = {sp.latex(A_fco)}",
            fr"B_{{FCO}} = C_{{FCC}}^T = {sp.latex(B_fco)}",
            fr"C_{{FCO}} = B_{{FCC}}^T = {sp.latex(C_fco)}",
            fr"D_{{FCO}} = {sp.latex(D_fco)}",
        ],
    ))

    result.conclusion = (
        fr"Sistemul de ordin {n} este "
        fr"{'controlabil' if is_controllable else 'necontrolabil'} și "
        fr"{'observabil' if is_observable else 'neobservabil'}"
        fr"{' — realizare minimală' if is_minimal else ' — realizare neminimală'}."
    )

    return result
