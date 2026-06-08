"""Interfață de bază pentru analizoare și structuri de rezultat."""

from dataclasses import dataclass, field


@dataclass
class Step:
    """Un pas de calcul în derivare."""
    description: str
    formulas: list[str] = field(default_factory=list)  # LaTeX strings
    interpretation: str = ""


@dataclass
class AnalysisResult:
    """Rezultatul unei analize complete."""
    title: str
    theory_intro: str = ""
    steps: list[Step] = field(default_factory=list)
    conclusion: str = ""
    plots: list[str] = field(default_factory=list)  # plot identifiers
