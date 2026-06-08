"""Utilitare pentru formatarea LaTeX compatibilă Obsidian."""

import sympy as sp


def to_latex(expr) -> str:
    """Convertește o expresie SymPy la LaTeX."""
    if isinstance(expr, str):
        return expr
    return sp.latex(expr)

def matrix_to_latex(mat: sp.Matrix) -> str:
    """Convertește o matrice SymPy la LaTeX."""
    return sp.latex(mat)


def poly_to_latex(poly: sp.Poly) -> str:
    """Convertește un polinom SymPy la LaTeX."""
    return sp.latex(poly.as_expr())


def tf_to_latex(system) -> str:
    """Generează LaTeX pentru fracția funcției de transfer num/den."""
    num_latex = sp.latex(system.tf_num.as_expr())
    den_latex = sp.latex(system.tf_den.as_expr())
    return fr"\frac{{{num_latex}}}{{{den_latex}}}"


def format_step_formula(formula: str) -> str:
    """Formatează o formulă pentru inserare în Markdown (display math)."""
    return display_math(formula)
