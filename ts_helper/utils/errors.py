"""Excepții personalizate pentru TS_Helper cu mesaje în limba română."""


class TSHelperError(Exception):
    """Clasa de bază pentru toate excepțiile TS_Helper."""
    pass


class EroareParsare(TSHelperError):
    """Eroare la parsarea fișierului MATLAB de intrare."""

    def __init__(self, linie, mesaj, numar_linie=None):
        self.linie = linie
        self.numar_linie = numar_linie
        loc = f" (linia {numar_linie})" if numar_linie else ""
        super().__init__(f"Eroare de parsare{loc}: {mesaj}\n  → {linie}")


class EroareSintaxa(TSHelperError):
    """Sintaxă MATLAB nesuportată sau invalidă."""

    def __init__(self, constructie, mesaj="Construcție MATLAB nesuportată"):
        self.constructie = constructie
        super().__init__(f"{mesaj}: '{constructie}'")


class EroareSistem(TSHelperError):
    """Eroare legată de definirea sau manipularea unui sistem."""

    def __init__(self, nume_sistem, mesaj):
        self.nume_sistem = nume_sistem
        super().__init__(f"Eroare sistem '{nume_sistem}': {mesaj}")


class EroareAnaliza(TSHelperError):
    """Eroare la efectuarea unei analize (condiții neîndeplinite, etc.)."""

    def __init__(self, tip_analiza, mesaj):
        self.tip_analiza = tip_analiza
        super().__init__(f"Eroare analiză '{tip_analiza}': {mesaj}")


class EroareConditie(TSHelperError):
    """Condiție de aplicare neîndeplinită pentru o teoremă sau metodă."""

    def __init__(self, teorema, conditie, explicatie):
        self.teorema = teorema
        self.conditie = conditie
        super().__init__(
            f"Condiția de aplicare pentru '{teorema}' nu este îndeplinită.\n"
            f"  Condiție: {conditie}\n"
            f"  Explicație: {explicatie}"
        )


class EroareFisier(TSHelperError):
    """Eroare la citirea sau scrierea fișierelor."""

    def __init__(self, cale_fisier, mesaj):
        self.cale_fisier = cale_fisier
        super().__init__(f"Eroare fișier '{cale_fisier}': {mesaj}")
