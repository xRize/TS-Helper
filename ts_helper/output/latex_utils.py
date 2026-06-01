"""Utilitare pentru formatarea LaTeX compatibilă Obsidian."""

import sympy as sp


def to_latex(expr) -> str:
    """Convertește o expresie SymPy la LaTeX."""
    if isinstance(expr, str):
        return expr
    return sp.latex(expr)


def inline_math(latex_str: str) -> str:
    """Înconjoară cu delimitatori inline $...$."""
    return f"${latex_str}$"


def display_math(latex_str: str) -> str:
    """Înconjoară cu delimitatori display $$...$$."""
    return f"$${latex_str}$$"


def matrix_to_latex(mat: sp.Matrix) -> str:
    """Convertește o matrice SymPy la LaTeX."""
    return sp.latex(mat)


def poly_to_latex(poly: sp.Poly) -> str:
    """Convertește un polinom SymPy la LaTeX."""
    return sp.latex(poly.as_expr())


def tf_to_latex(system) -> str:
    """Generează LaTeX pentru funcția de transfer H(s) = num/den."""
    num_latex = sp.latex(system.tf_num.as_expr())
    den_latex = sp.latex(system.tf_den.as_expr())
    return f"H(s) = \\frac{{{num_latex}}}{{{den_latex}}}"


def format_step_formula(formula: str) -> str:
    """Formatează o formulă pentru inserare în Markdown (display math)."""
    if formula.startswith("$") or formula.startswith("\\text"):
        return display_math(formula)
    return display_math(formula)
