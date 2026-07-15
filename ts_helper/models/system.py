"""Modelul intern al unui sistem de control (TF/SS/ZPK)."""

import sympy as sp
from sympy import Poly, Symbol, Matrix, Rational, simplify, cancel, factor, roots
from ts_helper.utils.errors import EroareSistem

s = Symbol('s')


class System:
    """Reprezentarea unui sistem LTI cu suport pentru TF, SS și ZPK."""

    def __init__(self, name: str = "H"):
        self.name = name
        # Transfer function: num(s)/den(s)
        self._tf_num: Poly | None = None
        self._tf_den: Poly | None = None
        # State-space matrices
        self.ss_A: Matrix | None = None
        self.ss_B: Matrix | None = None
        self.ss_C: Matrix | None = None
        self.ss_D: Matrix | None = None
        # ZPK
        self._zeros: list | None = None
        self._poles: list | None = None
        self._gain: sp.Expr | None = None

    # ── Constructori ──

    @classmethod
    def from_tf(cls, num_coeffs: list, den_coeffs: list, name: str = "H") -> "System":
        """Creează un sistem din coeficienții funcției de transfer.

        Coeficienții sunt în ordine descrescătoare: [a_n, a_{n-1}, ..., a_0].
        """
        if not num_coeffs or not den_coeffs:
            raise EroareSistem(name, "Numărătorul și numitorul trebuie să fie nenuli și nevidi.")
        if any(not isinstance(c, (int, float, sp.Number)) for c in (*num_coeffs, *den_coeffs)):
            raise EroareSistem(name, "Coeficienții funcției de transfer trebuie să fie numerici.")
        sys = cls(name=name)
        # Convertim la Rational pentru precizie simbolică
        num_r = [Rational(c).limit_denominator(10**12) if isinstance(c, float) else c for c in num_coeffs]
        den_r = [Rational(c).limit_denominator(10**12) if isinstance(c, float) else c for c in den_coeffs]
        sys._tf_num = Poly(sum(c * s**i for i, c in enumerate(reversed(num_r))), s)
        sys._tf_den = Poly(sum(c * s**i for i, c in enumerate(reversed(den_r))), s)
        if sys._tf_den.is_zero:
            raise EroareSistem(name, "Numitorul funcției de transfer nu poate fi polinomul nul.")
        return sys

    @classmethod
    def from_ss(cls, A, B, C, D, name: str = "sys") -> "System":
        """Creează un sistem din matricele spațiului stărilor."""
        sys = cls(name=name)
        sys.ss_A = Matrix(A)
        sys.ss_B = Matrix(B) if not isinstance(B, Matrix) else B
        # C trebuie să fie matrice linie (1×n)
        if isinstance(C, Matrix):
            sys.ss_C = C
        else:
            sys.ss_C = Matrix(C)
        # Dacă C a devenit coloană (n×1) dar ar trebui să fie linie (1×n)
        n = sys.ss_A.shape[0]
        if sys.ss_C.shape[0] == n and sys.ss_C.shape[1] == 1:
            sys.ss_C = sys.ss_C.T
        # D scalar → matrice 1×1
        if isinstance(D, (int, float)):
            sys.ss_D = Matrix([[D]])
        elif isinstance(D, Matrix):
            sys.ss_D = D
        else:
            sys.ss_D = Matrix(D)
            if sys.ss_D.shape == (1,):
                sys.ss_D = Matrix([[D]])
        if sys.ss_D.shape == ():
            sys.ss_D = Matrix([[0]])
        n = sys.ss_A.rows
        if sys.ss_A.cols != n:
            raise EroareSistem(name, "Matricea A trebuie să fie pătrată.")
        if sys.ss_B.rows != n or sys.ss_C.cols != n:
            raise EroareSistem(name, "Dimensiunile matricelor B și C nu corespund lui A.")
        if sys.ss_D.shape != (sys.ss_C.rows, sys.ss_B.cols):
            raise EroareSistem(name, "Dimensiunea matricei D nu corespunde ieșirilor și intrărilor.")
        return sys

    @classmethod
    def from_zpk(cls, zeros: list, poles: list, gain, name: str = "H") -> "System":
        """Creează un sistem din zerouri, poli și câștig."""
        sys = cls(name=name)
        sys._zeros = [sp.nsimplify(z) for z in zeros]
        sys._poles = [sp.nsimplify(p) for p in poles]
        sys._gain = sp.nsimplify(gain)
        # Construiește TF din ZPK
        num_expr = sys._gain
        for z in sys._zeros:
            num_expr *= (s - z)
        den_expr = sp.S.One
        for p in sys._poles:
            den_expr *= (s - p)
        num_expanded = sp.expand(num_expr)
        den_expanded = sp.expand(den_expr)
        sys._tf_num = Poly(num_expanded, s)
        sys._tf_den = Poly(den_expanded, s)
        return sys

    # ── Proprietăți TF ──

    @property
    def tf_num(self) -> Poly:
        if self._tf_num is None:
            self._compute_tf_from_ss()
        return self._tf_num

    @property
    def tf_den(self) -> Poly:
        if self._tf_den is None:
            self._compute_tf_from_ss()
        return self._tf_den

    @property
    def tf_expr(self) -> sp.Expr:
        """Funcția de transfer ca expresie simbolică H(s) = num/den."""
        return cancel(self.tf_num.as_expr() / self.tf_den.as_expr())

    @property
    def num_coeffs(self) -> list:
        """Coeficienții numărătorului în ordine descrescătoare."""
        return self.tf_num.all_coeffs()

    @property
    def den_coeffs(self) -> list:
        """Coeficienții numitorului în ordine descrescătoare."""
        return self.tf_den.all_coeffs()

    # ── Poli și zerouri ──

    @property
    def poles(self) -> list:
        if self._poles is None:
            _, den = self._cancelled_num_den()
            self._poles = sorted(
                sp.solve(den, s),
                key=lambda p: (sp.re(p), sp.im(p))
            )
        return self._poles

    @property
    def zeros(self) -> list:
        if self._zeros is None:
            num, _ = self._cancelled_num_den()
            self._zeros = sorted(
                sp.solve(num, s) if num != 0 else [],
                key=lambda z: (sp.re(z), sp.im(z))
            )
        return self._zeros

    @property
    def gain(self) -> sp.Expr:
        """Câștigul static (coeficientul principal)."""
        if self._gain is not None:
            return self._gain
        lc_num = self.tf_num.LC()
        lc_den = self.tf_den.LC()
        return lc_num / lc_den

    # ── Proprietăți sistem ──

    @property
    def order(self) -> int:
        """Ordinul sistemului (gradul numitorului)."""
        return sp.degree(self.tf_den, s)

    @property
    def is_proper(self) -> bool:
        """Verifică dacă sistemul este propriu (grad_num <= grad_den)."""
        return sp.degree(self.tf_num, s) <= sp.degree(self.tf_den, s)

    @property
    def is_strictly_proper(self) -> bool:
        """Verifică dacă sistemul este strict propriu (grad_num < grad_den)."""
        return sp.degree(self.tf_num, s) < sp.degree(self.tf_den, s)

    @property
    def is_stable(self) -> bool:
        """Verifică stabilitatea BIBO (toți polii în semiplanul stâng deschis)."""
        for p in self.poles:
            if sp.re(p) >= 0:
                return False
        return True

    @property
    def is_marginally_stable(self) -> bool:
        """Verifică dacă sistemul este la limita stabilității (poli pe axa imaginară)."""
        for p in self.poles:
            if sp.re(p) == 0:
                return True
        return False

    @property
    def system_type(self) -> int:
        """Tipul sistemului (numărul de integratori — poli în s=0)."""
        count = 0
        for p in self.poles:
            if p == 0:
                count += 1
        return count

    @property
    def dc_gain(self) -> sp.Expr | None:
        """Câștigul static H(0). None dacă sistemul are poli în origine."""
        if self.system_type > 0:
            return sp.oo
        return self.tf_expr.subs(s, 0)

    def _cancelled_num_den(self) -> tuple[sp.Expr, sp.Expr]:
        """Return the numerator and denominator after pole-zero cancellation."""
        num, den = sp.fraction(sp.cancel(self.tf_expr))
        return sp.expand(num), sp.expand(den)

    # ── Conversii ──

    def _compute_tf_from_ss(self):
        """Calculează TF din matricele SS: H(s) = C(sI-A)^{-1}B + D."""
        if self.ss_A is None:
            raise EroareSistem(self.name, "Nu există reprezentare SS sau TF definită.")
        n = self.ss_A.shape[0]
        sI_A = s * sp.eye(n) - self.ss_A
        adj = sI_A.adjugate()
        det = sI_A.det()
        # H(s) = C * adj(sI-A) * B / det(sI-A) + D
        num_matrix = self.ss_C * adj * self.ss_B
        num_expr = sp.expand(num_matrix[0, 0] + self.ss_D[0, 0] * det)
        den_expr = sp.expand(det)
        self._tf_num = Poly(num_expr, s)
        self._tf_den = Poly(den_expr, s)

    def to_ss_fcc(self) -> tuple:
        """Convertește la Forma Canonică de Control (FCC).

        Returnează (A, B, C, D) ca matrici SymPy.
        """
        n = self.order
        if n == 0:
            return sp.zeros(0, 0), sp.zeros(0, 1), sp.zeros(1, 0), Matrix([[self.tf_expr]])
        den_c = self.den_coeffs
        num_c = self.num_coeffs

        # Normalizăm (coeficientul dominant al numitorului = 1)
        lc = den_c[0]
        a = [c / lc for c in den_c[1:]]  # a_{n-1}, ..., a_0
        # Separăm termenul de trecere directă prin împărțire polinomială.
        num_poly = self.tf_num.monic() * self.tf_num.LC()
        den_poly = self.tf_den.monic() * self.tf_den.LC()
        quotient, remainder = sp.div(num_poly, den_poly)
        if sp.degree(quotient, s) > 0:
            raise EroareSistem(self.name, "Sistemul impropriu nu are o realizare FCC standard.")
        d_val = sp.simplify(quotient.as_expr() if quotient else 0)
        num_c = Poly(remainder, s).all_coeffs() if remainder != 0 else [sp.S.Zero]
        b = [sp.S.Zero] * (n - len(num_c)) + [c / lc for c in num_c]  # b_{n-1}, ..., b_0

        # Matricea A (companion)
        A = sp.zeros(n, n)
        for i in range(n - 1):
            A[i, i + 1] = 1
        for i in range(n):
            A[n - 1, i] = -a[n - 1 - i]

        B = sp.zeros(n, 1)
        B[n - 1, 0] = 1

        C = sp.zeros(1, n)
        for i in range(n):
            C[0, i] = b[n - 1 - i]

        D = Matrix([[d_val]])

        return A, B, C, D

    def to_ss_fco(self) -> tuple:
        """Convertește la Forma Canonică de Observare (FCO).

        FCO este duala FCC: A_fco = A_fcc^T, B_fco = C_fcc^T, C_fco = B_fcc^T.
        """
        A_fcc, B_fcc, C_fcc, D_fcc = self.to_ss_fcc()
        return A_fcc.T, C_fcc.T, B_fcc.T, D_fcc

    def __repr__(self):
        if self._tf_num is not None:
            return f"System('{self.name}', H(s) = ({self.tf_num.as_expr()}) / ({self.tf_den.as_expr()}))"
        if self.ss_A is not None:
            return f"System('{self.name}', SS: A={self.ss_A}, B={self.ss_B})"
        return f"System('{self.name}', nedefinit)"
