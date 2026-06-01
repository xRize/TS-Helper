"""Operații de conexiune între sisteme: serie, paralel, feedback."""

import sympy as sp
from sympy import Poly, expand, cancel
from ts_helper.models.system import System, s


def series_connection(sys1: System, sys2: System, name: str = "H_serie") -> System:
    """Conexiune serie: H = H1 * H2."""
    num = Poly(expand(sys1.tf_num.as_expr() * sys2.tf_num.as_expr()), s)
    den = Poly(expand(sys1.tf_den.as_expr() * sys2.tf_den.as_expr()), s)
    result = System(name=name)
    result._tf_num = num
    result._tf_den = den
    return result


def parallel_connection(sys1: System, sys2: System, name: str = "H_paralel") -> System:
    """Conexiune paralel: H = H1 + H2."""
    num_expr = expand(
        sys1.tf_num.as_expr() * sys2.tf_den.as_expr() +
        sys2.tf_num.as_expr() * sys1.tf_den.as_expr()
    )
    den_expr = expand(sys1.tf_den.as_expr() * sys2.tf_den.as_expr())
    result = System(name=name)
    result._tf_num = Poly(num_expr, s)
    result._tf_den = Poly(den_expr, s)
    return result


def feedback_connection(sys_forward: System, sys_feedback: System | None = None,
                        sign: int = -1, name: str = "H_fb") -> System:
    """Conexiune feedback.

    H = G / (1 + G*Hf) pentru feedback negativ (sign=-1)
    H = G / (1 - G*Hf) pentru feedback pozitiv (sign=+1)

    Dacă sys_feedback este None sau are TF=1, se folosește feedback unitar.
    """
    G_num = sys_forward.tf_num.as_expr()
    G_den = sys_forward.tf_den.as_expr()

    if sys_feedback is None:
        Hf_num = sp.S.One
        Hf_den = sp.S.One
    else:
        Hf_num = sys_feedback.tf_num.as_expr()
        Hf_den = sys_feedback.tf_den.as_expr()

    # H = (G_num * Hf_den) / (G_den * Hf_den + G_num * Hf_num)  [feedback negativ]
    num_expr = expand(G_num * Hf_den)
    if sign == -1:
        den_expr = expand(G_den * Hf_den + G_num * Hf_num)
    else:
        den_expr = expand(G_den * Hf_den - G_num * Hf_num)

    result = System(name=name)
    result._tf_num = Poly(num_expr, s)
    result._tf_den = Poly(den_expr, s)
    return result
