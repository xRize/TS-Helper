"""Verificări de precondiții pentru analize."""

import sympy as sp
from ts_helper.models.system import System


def check_proper(system: System) -> tuple[bool, str]:
    """Verifică dacă sistemul este propriu."""
    if system.is_proper:
        return True, "Sistemul este propriu."
    return False, (
        f"Sistemul '{system.name}' este impropriu "
        f"(grad numărător = {sp.degree(system.tf_num, sp.Symbol('s'))}, "
        f"grad numitor = {sp.degree(system.tf_den, sp.Symbol('s'))})."
    )


def check_stable(system: System) -> tuple[bool, str]:
    """Verifică stabilitatea BIBO."""
    if system.is_stable:
        return True, "Sistemul este stabil (toți polii au parte reală negativă)."
    unstable = [p for p in system.poles if sp.re(p) >= 0]
    return False, (
        f"Sistemul '{system.name}' este instabil. "
        f"Poli cu parte reală ≥ 0: {unstable}."
    )


def check_fvt_applicable(system: System) -> tuple[bool, str]:
    """Verifică dacă Teorema Valorii Finale este aplicabilă.

    TVF se aplică doar dacă toți polii lui s*F(s) au parte reală negativă
    (sau sunt în origine cu multiplicitate 1 pentru F(s) = H(s)/s).
    """
    stable, msg = check_stable(system)
    if not stable:
        # Verificăm dacă polii instabili sunt doar pe axa imaginară
        for p in system.poles:
            if sp.re(p) > 0:
                return False, (
                    "Teorema Valorii Finale nu se poate aplica: "
                    f"sistemul are poli în semiplanul drept ({p})."
                )
        return False, (
            "Teorema Valorii Finale necesită verificare suplimentară: "
            "sistemul are poli pe axa imaginară."
        )
    return True, "TVF este aplicabilă (sistemul este stabil)."
