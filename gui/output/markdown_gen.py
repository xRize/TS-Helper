"""Generare raport Markdown complet cu YAML frontmatter.

This module is part of the CLI application and generates .md files.
It should NOT be used by the GUI - the GUI should use its own analysis
results directly without parsing markdown.

GUI version: This module is now in gui/ directory and is completely separate.
"""

from datetime import datetime
from gui.analysis.base import AnalysisResult, Step
from gui.output.latex_utils import tf_to_latex


def generate_report(systems_info: list[dict], output_path: str) -> str:
    """Generează raportul Markdown complet.

    Args:
        systems_info: Lista de dicționare cu:
            - 'name': numele sistemului
            - 'tf_latex': LaTeX-ul funcției de transfer
            - 'analyses': lista de AnalysisResult
            - 'plots': dict {tip: filename}
        output_path: calea fișierului de ieșire
    """
    lines = []

    # YAML frontmatter
    lines.append("---")
    lines.append(f"title: Rezolvare Exercițiu — Teoria Sistemelor")
    lines.append("tags: [TS, rezolvare, automatizat]")
    lines.append(f"date: {datetime.now().strftime('%Y-%m-%d %H:%M')}")
    lines.append("---")
    lines.append("")

    # Secțiunea 1: Date de intrare
    lines.append("# Date de intrare")
    lines.append("")
    for sys_info in systems_info:
        lines.append(f"### Sistemul `{sys_info['name']}`")
        lines.append("")
        # Convert sympy expression to LaTeX if needed
        tf_latex = sys_info.get('tf_latex', '')
        if hasattr(tf_latex, 'as_expr'):  # It's a sympy expression
            import sympy as sp
            tf_latex = sp.latex(tf_latex.as_expr())
        lines.append(f"$$H(s) = {tf_latex}$$")
        lines.append("")
        if sys_info.get('ss_info'):
            lines.append(sys_info['ss_info'])
            lines.append("")

    # Secțiunea 2: Obiectivele analizei
    lines.append("# Obiectivele analizei")
    lines.append("")
    lines.append("Pentru fiecare sistem definit, se efectuează automat următoarele analize:")
    lines.append("")
    lines.append("1. Analiza polilor și zerourilor")
    lines.append("2. Analiza stabilității (Routh-Hurwitz)")
    lines.append("3. Răspunsul la treaptă unitară (cu derivare completă)")
    lines.append("4. Răspunsul la impuls (funcția pondere)")
    lines.append("5. Eroarea staționară (tip sistem, constante de eroare)")
    lines.append("6. Performanțe temporale (ζ, ωn, suprareglaj, timpi)")
    lines.append("7. Analiza în frecvență (Bode, Nyquist)")
    lines.append("8. Locul rădăcinilor (Root Locus)")
    lines.append("9. Analiza în spațiul stărilor (controlabilitate, observabilitate, FCC, FCO)")
    lines.append("")

    # Secțiunea 3: Pași de rezolvare
    lines.append("# Pași de rezolvare")
    lines.append("")

    for sys_info in systems_info:
        lines.append(f"---")
        lines.append(f"## Sistemul `{sys_info['name']}`")
        lines.append("")

        for analysis in sys_info['analyses']:
            lines.extend(_render_analysis(analysis))
            lines.append("")

    # Secțiunea 4: Verificări și observații
    lines.append("# Verificări și observații")
    lines.append("")
    for sys_info in systems_info:
        lines.append(f"### {sys_info['name']}")
        lines.append("")
        for analysis in sys_info['analyses']:
            if analysis.conclusion:
                lines.append(f"- **{analysis.title}:** {analysis.conclusion}")
        lines.append("")

    # Secțiunea 5: Grafice
    lines.append("# Grafice")
    lines.append("")
    for sys_info in systems_info:
        plots = sys_info.get('plots', {})
        if plots:
            lines.append(f"### Grafice — {sys_info['name']}")
            lines.append("")
            plot_labels = {
                'pzmap': 'Harta Poli-Zerouri',
                'step': 'Răspunsul la Treaptă',
                'impulse': 'Răspunsul la Impuls',
                'bode': 'Diagrama Bode',
                'nyquist': 'Diagrama Nyquist',
                'rlocus': 'Locul Rădăcinilor',
            }
            for plot_type in ['pzmap', 'step', 'impulse', 'bode', 'nyquist', 'rlocus']:
                fname = plots.get(plot_type)
                if fname and not fname.startswith("EROARE"):
                    label = plot_labels.get(plot_type, plot_type)
                    lines.append(f"#### {label}")
                    lines.append(f"![{label} — {sys_info['name']}]({fname})")
                    lines.append("")

    # Secțiunea 6: Concluzii
    lines.append("# Concluzii")
    lines.append("")
    for sys_info in systems_info:
        lines.append(f"### {sys_info['name']}")
        lines.append("")
        for analysis in sys_info['analyses']:
            if analysis.conclusion:
                lines.append(f"- {analysis.conclusion}")
        lines.append("")

    lines.append("---")
    lines.append(f"*Raport generat automat de TS_Helper la {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}.*")

    content = "\n".join(lines)

    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(content)

    return content


def _render_analysis(analysis: AnalysisResult) -> list[str]:
    """Renderizează o analiză completă în Markdown."""
    lines = []

    lines.append(f"### {analysis.title}")
    lines.append("")

    if analysis.theory_intro:
        lines.append(f"> {analysis.theory_intro}")
        lines.append("")

    for i, step in enumerate(analysis.steps, 1):
        lines.append(f"**Pasul {i}: {step.description}**")
        lines.append("")

        for formula in step.formulas:
            print("FORMULA RAW:", repr(formula))
            lines.append(f"$${formula}$$")
            lines.append("")

        if step.interpretation:
            lines.append(step.interpretation)
            lines.append("")

    if analysis.conclusion:
        lines.append(f"**Concluzie:** {analysis.conclusion}")
        lines.append("")

    return lines
