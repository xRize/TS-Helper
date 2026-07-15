"""Analiza stabilității prin criteriul Routh-Hurwitz."""

import sympy as sp
from ts_helper.models.system import System, s
from ts_helper.analysis.base import AnalysisResult, Step


def build_routh_table(poly_coeffs: list) -> list[list]:
    """Construiește tabelul Routh-Hurwitz.

    Args:
        poly_coeffs: Coeficienții polinomului în ordine descrescătoare [a_n, ..., a_0].

    Returns:
        Lista de rânduri ale tabelului Routh.
    """
    n = len(poly_coeffs) - 1  # gradul polinomului
    if n < 1:
        return [poly_coeffs]

    # Numărul de coloane
    num_cols = (n + 2) // 2

    # Inițializare tabel
    table = []

    # Primele două rânduri
    row1 = [poly_coeffs[i] if i < len(poly_coeffs) else sp.S.Zero
            for i in range(0, len(poly_coeffs), 2)]
    row2 = [poly_coeffs[i] if i < len(poly_coeffs) else sp.S.Zero
            for i in range(1, len(poly_coeffs), 2)]

    # Padding la aceeași lungime
    max_len = max(len(row1), len(row2))
    row1 += [sp.S.Zero] * (max_len - len(row1))
    row2 += [sp.S.Zero] * (max_len - len(row2))

    table.append(row1)
    table.append(row2)

    # Construcție rânduri succesive
    epsilon = sp.Symbol('epsilon', positive=True)

    for i in range(2, n + 1):
        prev_prev = table[i - 2]
        prev = table[i - 1]

        # An entire zero row indicates a symmetric pair of roots. Replace it
        # with the derivative of the auxiliary polynomial from the row above.
        if all(value == 0 for value in prev):
            auxiliary_degree = n - (i - 1)
            derivative = []
            for j, value in enumerate(prev_prev):
                power = auxiliary_degree - 2 * j
                if power > 0:
                    derivative.append(sp.simplify(power * value))
            prev = derivative + [sp.S.Zero] * (max_len - len(derivative))
            table[i - 1] = prev

        new_row = []

        pivot = prev[0]
        # Caz special: element nul pe prima coloană
        if pivot == 0:
            pivot = epsilon

        for j in range(1, len(prev)):
            val = (pivot * prev_prev[j] - prev_prev[0] * prev[j]) / pivot
            val = sp.simplify(val)
            new_row.append(val)

        if not new_row:
            new_row = [sp.S.Zero]

        # Padding
        new_row += [sp.S.Zero] * (max_len - len(new_row))
        table.append(new_row)

    return table


def count_sign_changes(table: list[list]) -> int:
    """Numără schimbările de semn pe prima coloană a tabelului Routh."""
    first_col = [row[0] for row in table]
    changes = 0
    for i in range(1, len(first_col)):
        prev = first_col[i - 1]
        curr = first_col[i]
        if prev == 0 or curr == 0:
            continue
        # Verificăm semnul
        try:
            if (prev * curr).is_negative:
                changes += 1
        except (TypeError, AttributeError):
            pass
    return changes


def analyze_stability(system: System) -> AnalysisResult:
    """Analiză completă de stabilitate prin Routh-Hurwitz."""
    result = AnalysisResult(
        title=fr"Analiza Stabilității — {system.name}",
        theory_intro=(
            "Criteriul Routh-Hurwitz determină numărul de poli cu parte reală pozitivă "
            "(instabili) fără a calcula explicit polii. Se construiește un tabel din "
            "coeficienții polinomului caracteristic, iar numărul de schimbări de semn "
            "pe prima coloană indică numărul de poli instabili."
        ),
    )

    # Pas 1: Polinomul caracteristic
    den_expr = system.tf_den.as_expr()
    coeffs = system.den_coeffs
    den_latex = sp.latex(den_expr)
    result.steps.append(Step(
        description="Polinomul caracteristic",
        formulas=[fr"P(s) = {den_latex}"],
        interpretation=f"Grad: {system.order}. Coeficienți: {[str(c) for c in coeffs]}.",
    ))

    # Pas 2: Condiție necesară
    all_positive = all(c > 0 for c in coeffs if c != 0)
    all_negative = all(c < 0 for c in coeffs if c != 0)
    any_zero = any(c == 0 for c in coeffs[:-1])  # coeficienți lipsă (nu a_0)

    cond_msg = ""
    if not (all_positive or all_negative):
        cond_msg = ("**Condiție necesară neîndeplinită:** Nu toți coeficienții au același semn. "
                    "Sistemul este **instabil**.")
    elif any_zero:
        cond_msg = ("**Atenție:** Există coeficienți nuli (termeni lipsă). "
                    "Condiția necesară nu este suficientă — se continuă cu tabelul Routh.")
    else:
        cond_msg = ("Condiție necesară îndeplinită: toți coeficienții sunt prezenți și au același semn. "
                    "Se continuă cu verificarea prin tabelul Routh.")

    result.steps.append(Step(
        description="Verificarea condiției necesare",
        formulas=[],
        interpretation=cond_msg,
    ))

    # Pas 3: Tabelul Routh
    # Normalizăm coeficienții la valori numerice dacă posibil
    numeric_coeffs = []
    is_parametric = False
    for c in coeffs:
        if c.free_symbols:
            is_parametric = True
        numeric_coeffs.append(c)

    table = build_routh_table(numeric_coeffs)

    # Formatare tabel ca array LaTeX
    n_cols = max(len(row) for row in table)
    array_lines = [r"\begin{array}{c|" + "c" * n_cols + "}"]
    for i, row in enumerate(table):
        power = system.order - i
        # Filtrăm zerourile de la final, dar păstrăm cel puțin primul element
        entries_list = []
        for e in row:
            entries_list.append(sp.latex(sp.simplify(e)))
        # Completăm cu spații goale dacă rândul e mai scurt
        while len(entries_list) < n_cols:
            entries_list.append("")
        entries_str = " & ".join(entries_list)
        array_lines.append(fr"s^{{{power}}} & {entries_str} \\")
    array_lines.append(r"\end{array}")
    table_formulas = ["\n".join(array_lines)]

    result.steps.append(Step(
        description="Construcția tabelului Routh-Hurwitz",
        formulas=table_formulas,
    ))

    # Pas 4: Interpretare
    if not is_parametric:
        sign_changes = count_sign_changes(table)
        if sign_changes == 0 and system.is_stable:
            interp = "Nu există schimbări de semn pe prima coloană. **Sistemul este stabil.**"
        elif sign_changes == 0:
            interp = ("Nu există poli în semiplanul drept, dar există poli pe axa imaginară. "
                      "**Sistemul este marginal, nu asimptotic stabil.**")
        else:
            interp = (f"Există **{sign_changes} schimbare/schimbări de semn** pe prima coloană. "
                      f"Sistemul are **{sign_changes} pol(i) în semiplanul drept** — **instabil**.")
        result.steps.append(Step(
            description="Interpretarea tabelului",
            formulas=[],
            interpretation=interp,
        ))
        result.conclusion = (
            "Sistemul este **stabil**." if sign_changes == 0 and system.is_stable
            else "Sistemul este **marginal stabil (nu BIBO stabil)**." if sign_changes == 0
            else f"Sistemul este **instabil** cu {sign_changes} pol(i) instabil(i)."
        )
    else:
        # Analiză parametrică — extragem condițiile
        first_col = [sp.simplify(row[0]) for row in table]
        conditions = []
        for i, entry in enumerate(first_col):
            if entry.free_symbols:
                conditions.append(fr"{sp.latex(entry)} > 0")
            elif entry.is_positive:
                pass
            elif entry.is_negative:
                conditions.append(fr"{sp.latex(entry)} > 0 \text{{ (imposibil!)}}")

        result.steps.append(Step(
            description="Condițiile de stabilitate",
            formulas=conditions,
            interpretation="Toate elementele de pe prima coloană trebuie să fie pozitive.",
        ))
        result.conclusion = "Stabilitatea depinde de parametri — vezi condițiile de mai sus."

    return result


def analyze_stability_interval(den_coeffs: list, param: sp.Symbol) -> AnalysisResult:
    """Determină intervalul de stabilitate pentru un parametru."""
    result = AnalysisResult(
        title=fr"Intervalul de stabilitate pentru {sp.latex(param)}",
    )

    table = build_routh_table(den_coeffs)
    first_col = [sp.simplify(row[0]) for row in table]

    conditions = []
    for entry in first_col:
        if entry.free_symbols:
            # Rezolvăm entry > 0
            sol = sp.solve(entry > 0, param)
            conditions.append((entry, sol))

    formulas = []
    for entry, sol in conditions:
        formulas.append(fr"{sp.latex(entry)} > 0 \Rightarrow {sp.latex(sol)}")

    result.steps.append(Step(
        description="Condițiile de stabilitate din tabelul Routh",
        formulas=formulas,
    ))

    return result
