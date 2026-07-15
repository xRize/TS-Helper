#!/usr/bin/env python3
"""
TS_Helper — Rezolvare automată a exercițiilor de Teoria Sistemelor.

Parsează un fișier MATLAB (.m) cu definiții de sisteme,
efectuează AUTOMAT toate analizele aplicabile și generează
un raport Markdown complet cu derivări pas cu pas și grafice.

Utilizare:
    python main.py fisier_intrare.m [-o director_iesire]
"""

import argparse
import sys
from pathlib import Path

import sympy as sp

from ts_helper.utils.errors import TSHelperError
from ts_helper.parser.matlab_parser import parse_file
from ts_helper.parser.ast_nodes import (
    TFDefinition, TFFromSS, SSDefinition, ZPKDefinition, ZPKFromTF,
    ConnectionCmd, SS2TFCall, TF2SSCall, MinrealCall,
    ScalarAssignment, VectorAssignment, MatrixAssignment,
    NumberLiteral, VectorLiteral, MatrixLiteral, VariableRef,
    Expression, ConvCall, IgnoredStatement,
)
from ts_helper.models.system import System, s
from ts_helper.models.connections import (
    series_connection, parallel_connection, feedback_connection,
)
from ts_helper.analysis.poles_zeros import analyze_poles_zeros
from ts_helper.analysis.stability import analyze_stability
from ts_helper.analysis.time_response import (
    analyze_step_response, analyze_impulse_response, analyze_ramp_response,
)
from ts_helper.analysis.steady_state_error import analyze_steady_state_error
from ts_helper.analysis.performance import analyze_performance
from ts_helper.analysis.frequency import analyze_frequency
from ts_helper.analysis.root_locus import analyze_root_locus
from ts_helper.analysis.state_space import analyze_state_space
from ts_helper.output.plot_gen import generate_all_plots
from ts_helper.output.markdown_gen import generate_report
from ts_helper.output.latex_utils import tf_to_latex


def main():
    parser = argparse.ArgumentParser(
        description="TS_Helper — Rezolvare automată exerciții Teoria Sistemelor",
        epilog="Exemplu: python main.py input_template.m -o output/",
    )
    parser.add_argument(
        "fisier_intrare",
        type=str,
        help="Calea către fișierul MATLAB (.m) de intrare",
    )
    parser.add_argument(
        "-o", "--output",
        type=str,
        default="output",
        help="Directorul de ieșire pentru raport și grafice (implicit: output/)",
    )

    args = parser.parse_args()

    cale_intrare = Path(args.fisier_intrare)
    if not cale_intrare.exists():
        print(f"Eroare: Fișierul '{cale_intrare}' nu există.", file=sys.stderr)
        sys.exit(1)
    if cale_intrare.suffix != ".m":
        print(f"Eroare: Fișierul trebuie să aibă extensia .m (primit: '{cale_intrare.suffix}')", file=sys.stderr)
        sys.exit(1)

    cale_iesire = Path(args.output)
    cale_iesire.mkdir(parents=True, exist_ok=True)

    try:
        print(f"TS_Helper — Procesare: {cale_intrare}")

        # 1. Parsare
        print("  [1/5] Parsare fișier MATLAB...")
        parsed = parse_file(cale_intrare)
        if parsed.warnings:
            for w in parsed.warnings:
                print(f"    ⚠ {w}")

        # 2. Construire sisteme
        print("  [2/5] Construire modele de sistem...")
        systems = _build_systems(parsed.statements)
        print(f"    → {len(systems)} sistem(e) identificat(e): {', '.join(sys.name for sys in systems)}")

        if not systems:
            print("  Nu s-au găsit sisteme de analizat.", file=sys.stderr)
            sys.exit(0)

        # 3. Analize
        print("  [3/5] Executare analize simbolice...")
        systems_info = []
        for system in systems:
            print(f"    → Analiză: {system.name}...")
            info = _analyze_system(system)
            systems_info.append(info)

        # 4. Grafice
        print("  [4/5] Generare grafice...")
        for info in systems_info:
            system = info['system']
            print(f"    → Grafice: {system.name}...")
            try:
                plots = generate_all_plots(system, cale_iesire)
                info['plots'] = plots
            except Exception as e:
                print(f"    ⚠ Eroare grafice {system.name}: {e}")
                info['plots'] = {}

        # 5. Raport
        print("  [5/5] Generare raport Markdown...")
        raport_path = cale_iesire / "Rezolvare_Exercitiu.md"
        generate_report(systems_info, str(raport_path))

        print(f"\n✓ Raport generat: {raport_path}")
        print(f"✓ Grafice salvate în: {cale_iesire}/")

    except TSHelperError as e:
        print(f"Eroare: {e}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Eroare neașteptată: {type(e).__name__}: {e}", file=sys.stderr)
        import traceback
        traceback.print_exc()
        sys.exit(1)


def _build_systems(statements, warnings: list[str] | None = None) -> list[System]:
    """Construiește obiectele System din instrucțiunile parsate."""
    env = {}  # variabile definite: name -> value
    systems = []  # sistemele identificate

    for stmt in statements:
        if isinstance(stmt, IgnoredStatement):
            continue

        try:
            if isinstance(stmt, ScalarAssignment):
                val = _resolve_value(stmt.value, env)
                env[stmt.name] = val

            elif isinstance(stmt, VectorAssignment):
                val = _resolve_value(stmt.value, env)
                env[stmt.name] = val

            elif isinstance(stmt, MatrixAssignment):
                val = _resolve_matrix(stmt.value, env)
                env[stmt.name] = val

            elif isinstance(stmt, TFDefinition):
                num = _resolve_to_list(stmt.numerator, env)
                den = _resolve_to_list(stmt.denominator, env)
                sys_obj = System.from_tf(num, den, name=stmt.name)
                env[stmt.name] = sys_obj
                systems.append(sys_obj)

            elif isinstance(stmt, TFFromSS):
                ss_sys = env.get(stmt.ss_var)
                if isinstance(ss_sys, System):
                    # Forțăm calculul TF
                    _ = ss_sys.tf_expr
                    new_sys = System(name=stmt.name)
                    new_sys._tf_num = ss_sys.tf_num
                    new_sys._tf_den = ss_sys.tf_den
                    env[stmt.name] = new_sys
                    systems.append(new_sys)

            elif isinstance(stmt, SSDefinition):
                A = _resolve_matrix_arg(stmt.A, env)
                B = _resolve_matrix_arg(stmt.B, env)
                C = _resolve_matrix_arg(stmt.C, env)
                D = _resolve_matrix_arg(stmt.D, env)
                sys_obj = System.from_ss(A, B, C, D, name=stmt.name)
                env[stmt.name] = sys_obj
                systems.append(sys_obj)

            elif isinstance(stmt, ZPKDefinition):
                z = _resolve_to_list(stmt.zeros, env)
                p = _resolve_to_list(stmt.poles, env)
                k = _resolve_scalar(stmt.gain, env)
                sys_obj = System.from_zpk(z, p, k, name=stmt.name)
                env[stmt.name] = sys_obj
                systems.append(sys_obj)

            elif isinstance(stmt, ZPKFromTF):
                tf_sys = env.get(stmt.tf_var)
                if isinstance(tf_sys, System):
                    new_sys = System.from_tf(tf_sys.num_coeffs, tf_sys.den_coeffs, name=stmt.name)
                    env[stmt.name] = new_sys
                    systems.append(new_sys)

            elif isinstance(stmt, ConnectionCmd):
                result_sys = _handle_connection(stmt, env)
                if result_sys:
                    env[stmt.name] = result_sys
                    systems.append(result_sys)

            elif isinstance(stmt, SS2TFCall):
                A = _resolve_matrix_arg(stmt.A, env)
                B = _resolve_matrix_arg(stmt.B, env)
                C = _resolve_matrix_arg(stmt.C, env)
                D = _resolve_matrix_arg(stmt.D, env)
                tmp = System.from_ss(A, B, C, D, name="_tmp")
                env[stmt.num_var] = list(tmp.num_coeffs)
                env[stmt.den_var] = list(tmp.den_coeffs)

            elif isinstance(stmt, TF2SSCall):
                num = _resolve_to_list(stmt.num, env)
                den = _resolve_to_list(stmt.den, env)
                tmp = System.from_tf(num, den, name="_tmp")
                A, B, C, D = tmp.to_ss_fcc()
                env[stmt.A_var] = A
                env[stmt.B_var] = B
                env[stmt.C_var] = C
                env[stmt.D_var] = D

            elif isinstance(stmt, MinrealCall):
                src = env.get(stmt.system_var)
                if isinstance(src, System):
                    num, den = sp.fraction(sp.cancel(src.tf_expr))
                    new_sys = System.from_tf(
                        sp.Poly(num, sp.Symbol('s')).all_coeffs(),
                        sp.Poly(den, sp.Symbol('s')).all_coeffs(),
                        name=stmt.name,
                    )
                    env[stmt.name] = new_sys
                    systems.append(new_sys)

        except Exception as e:
            message = f"Nu s-a putut procesa {stmt}: {e}"
            print(f"    ⚠ {message}")
            if warnings is not None:
                warnings.append(message)

    return systems


def _resolve_value(val, env):
    """Rezolvă o valoare (scalar, vector, expresie) folosind mediul curent."""
    if isinstance(val, NumberLiteral):
        return val.value
    if isinstance(val, VectorLiteral):
        return [_resolve_element(e, env) for e in val.elements]
    if isinstance(val, VariableRef):
        if val.name not in env:
            raise ValueError(f"Variabilă nedefinită: {val.name}")
        return env[val.name]
    if isinstance(val, ConvCall):
        return _resolve_conv(val, env)
    if isinstance(val, Expression):
        return _eval_expression(val.text, env)
    return val


def _resolve_element(elem, env):
    """Rezolvă un element individual (număr sau expresie)."""
    if isinstance(elem, (int, float)):
        return float(elem)
    if isinstance(elem, str):
        # Încearcă evaluare ca expresie
        return _eval_expression(elem, env)
    if isinstance(elem, sp.Expr):
        substitutions = {
            sp.Symbol(name): value
            for name, value in env.items()
            if isinstance(value, (int, float, sp.Number))
        }
        resolved = sp.simplify(elem.subs(substitutions))
        if resolved.free_symbols:
            raise ValueError(f"Variabilă nedefinită în expresie: {resolved}")
        return float(resolved) if resolved.is_number else resolved
    return elem


def _eval_expression(text: str, env: dict):
    """Evaluează o expresie MATLAB simplă folosind variabilele din env."""
    text = text.strip().replace('^', '**')
    # Construim un namespace cu variabilele scalare
    ns = {k: v for k, v in env.items() if isinstance(v, (int, float, sp.Number))}
    try:
        expr = sp.sympify(text, locals=ns)
        if expr.free_symbols:
            raise ValueError(f"Variabilă nedefinită în expresie: {expr}")
        value = sp.simplify(expr)
        return float(value) if value.is_number else value
    except Exception as exc:
        raise ValueError(f"Expresie invalidă '{text}': {exc}") from exc


def _resolve_to_list(val, env) -> list:
    """Rezolvă o valoare la o listă de coeficienți numerici."""
    if isinstance(val, NumberLiteral):
        return [val.value]
    if isinstance(val, VectorLiteral):
        return [_resolve_element(e, env) for e in val.elements]
    if isinstance(val, MatrixLiteral):
        if any(len(row) != 1 for row in val.rows):
            raise ValueError("Coeficienții polinomului trebuie să fie un vector, nu o matrice")
        return [_resolve_element(row[0], env) for row in val.rows]
    if isinstance(val, VariableRef):
        resolved = env.get(val.name)
        if isinstance(resolved, list):
            return resolved
        if isinstance(resolved, (int, float)):
            return [resolved]
        if resolved is None:
            raise ValueError(f"Variabilă nedefinită: {val.name}")
        return [resolved]
    if isinstance(val, ConvCall):
        return _resolve_conv(val, env)
    if isinstance(val, Expression):
        v = _eval_expression(val.text, env)
        if isinstance(v, list):
            return v
        return [v]
    return [val]


def _resolve_conv(conv: ConvCall, env) -> list:
    """Rezolvă un apel conv() la lista de coeficienți rezultată."""
    import numpy as np
    a = _resolve_to_list(conv.arg1, env)
    b = _resolve_to_list(conv.arg2, env)
    return list(np.convolve(a, b))


def _resolve_scalar(val, env):
    """Rezolvă o valoare la un scalar."""
    if isinstance(val, NumberLiteral):
        return val.value
    if isinstance(val, VariableRef):
        if val.name not in env:
            raise ValueError(f"Variabilă nedefinită: {val.name}")
        return env[val.name]
    if isinstance(val, Expression):
        return _eval_expression(val.text, env)
    if isinstance(val, sp.Expr):
        return _resolve_element(val, env)
    return val


def _resolve_matrix(mat: MatrixLiteral, env) -> list[list]:
    """Rezolvă o matrice la lista de liste."""
    return [[_resolve_element(e, env) for e in row] for row in mat.rows]


def _resolve_matrix_arg(val, env):
    """Rezolvă un argument matrice (poate fi MatrixLiteral, VariableRef, etc.)."""
    if isinstance(val, MatrixLiteral):
        return _resolve_matrix(val, env)
    if isinstance(val, VectorLiteral):
        # Vector coloană sau linie
        elems = [_resolve_element(e, env) for e in val.elements]
        return [[e] for e in elems]  # coloană
    if isinstance(val, VariableRef):
        resolved = env.get(val.name)
        if resolved is not None:
            # If it's a flat list (vector), keep as-is — SymPy Matrix handles it
            if isinstance(resolved, list) and resolved and not isinstance(resolved[0], list):
                return resolved
            return resolved
        return val.name
    if isinstance(val, NumberLiteral):
        return [[val.value]]
    if isinstance(val, Expression):
        v = _eval_expression(val.text, env)
        if isinstance(v, (int, float)):
            return [[v]]
        return v
    return val


def _handle_connection(stmt: ConnectionCmd, env) -> System | None:
    """Procesează o comandă de conexiune."""
    args = stmt.args
    feedback_sign = -1
    if stmt.connection_type == 'feedback' and len(args) == 3:
        sign_arg = args[2]
        if not isinstance(sign_arg, NumberLiteral) or sign_arg.value not in (-1, 1):
            return None
        feedback_sign = int(sign_arg.value)
        args = args[:2]
    sys_args = []
    for arg in args:
        if isinstance(arg, VariableRef):
            resolved = env.get(arg.name)
            if isinstance(resolved, System):
                sys_args.append(resolved)
            else:
                return None
        elif isinstance(arg, NumberLiteral):
            # Scalar ca sistem (ex: feedback(H, 1) → feedback unitar)
            sys_args.append(System.from_tf([arg.value], [1], name=f"_{arg.value}"))
        else:
            return None

    if stmt.connection_type == 'feedback' and len(sys_args) == 1:
        return feedback_connection(sys_args[0], None, name=stmt.name)
    if len(sys_args) < 2:
        return None

    if stmt.connection_type == 'series':
        result = sys_args[0]
        for other in sys_args[1:]:
            result = series_connection(result, other, name=stmt.name)
        return result
    elif stmt.connection_type == 'parallel':
        result = sys_args[0]
        for other in sys_args[1:]:
            result = parallel_connection(result, other, name=stmt.name)
        return result
    elif stmt.connection_type == 'feedback':
        return feedback_connection(sys_args[0], sys_args[1], sign=feedback_sign, name=stmt.name)

    return None


def _analyze_system(system: System) -> dict:
    """Rulează TOATE analizele aplicabile pe un sistem."""
    analyses = []

    # 1. Poli-zerouri (întotdeauna)
    try:
        analyses.append(analyze_poles_zeros(system))
    except Exception as e:
        print(f"      ⚠ Eroare poli-zerouri: {e}")

    # 2. Stabilitate (întotdeauna)
    try:
        analyses.append(analyze_stability(system))
    except Exception as e:
        print(f"      ⚠ Eroare stabilitate: {e}")

    # 3. Răspuns la treaptă (doar sisteme proprii)
    if system.is_proper:
        try:
            analyses.append(analyze_step_response(system))
        except Exception as e:
            print(f"      ⚠ Eroare răspuns treaptă: {e}")

    # 4. Răspuns la impuls (doar sisteme proprii)
    if system.is_proper:
        try:
            analyses.append(analyze_impulse_response(system))
        except Exception as e:
            print(f"      ⚠ Eroare răspuns impuls: {e}")

    # 5. Eroare staționară
    try:
        analyses.append(analyze_steady_state_error(system))
    except Exception as e:
        print(f"      ⚠ Eroare eroare staționară: {e}")

    # 6. Performanțe temporale
    try:
        analyses.append(analyze_performance(system))
    except Exception as e:
        print(f"      ⚠ Eroare performanțe: {e}")

    # 7. Analiză frecvență
    try:
        analyses.append(analyze_frequency(system))
    except Exception as e:
        print(f"      ⚠ Eroare frecvență: {e}")

    # 8. Root Locus
    try:
        analyses.append(analyze_root_locus(system))
    except Exception as e:
        print(f"      ⚠ Eroare root locus: {e}")

    # 9. Spațiul stărilor
    try:
        analyses.append(analyze_state_space(system))
    except Exception as e:
        print(f"      ⚠ Eroare spațiul stărilor: {e}")

    return {
        'name': system.name,
        'system': system,
        'tf_latex': tf_to_latex(system),
        'analyses': analyses,
        'plots': {},
    }


if __name__ == "__main__":
    main()
