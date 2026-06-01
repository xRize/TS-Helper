"""Noduri AST pentru reprezentarea comenzilor MATLAB parsate."""

from dataclasses import dataclass, field
from typing import Any


@dataclass
class NumberLiteral:
    """Valoare numerică scalară."""
    value: float


@dataclass
class VectorLiteral:
    """Vector de coeficienți, ex: [1 3 2] sau [1, 3, 2]."""
    elements: list[Any]  # list of float or expressions


@dataclass
class MatrixLiteral:
    """Matrice, ex: [0 1; -2 -3]."""
    rows: list[list[Any]]  # list of rows, each row is list of float/expr


@dataclass
class VariableRef:
    """Referință la o variabilă definită anterior."""
    name: str


@dataclass
class Expression:
    """Expresie aritmetică evaluabilă, ex: 2*zeta*wn."""
    text: str


@dataclass
class ConvCall:
    """Apel conv(a, b) — produs de polinoame."""
    arg1: Any  # VectorLiteral, VariableRef, or nested ConvCall
    arg2: Any


@dataclass
class ScalarAssignment:
    """Atribuire de scalar: wn = 5."""
    name: str
    value: Any  # NumberLiteral or Expression


@dataclass
class VectorAssignment:
    """Atribuire de vector: num = [1 2 3]."""
    name: str
    value: Any  # VectorLiteral or ConvCall or Expression


@dataclass
class MatrixAssignment:
    """Atribuire de matrice: A = [0 1; -2 -3]."""
    name: str
    value: MatrixLiteral


@dataclass
class TFDefinition:
    """Definiție funcție de transfer: H = tf(num, den)."""
    name: str
    numerator: Any  # VectorLiteral, VariableRef, ConvCall, NumberLiteral
    denominator: Any  # VectorLiteral, VariableRef, ConvCall


@dataclass
class TFFromSS:
    """Conversie SS → TF: H = tf(sys)."""
    name: str
    ss_var: str


@dataclass
class SSDefinition:
    """Definiție spațiul stărilor: sys = ss(A, B, C, D)."""
    name: str
    A: Any  # MatrixLiteral or VariableRef
    B: Any
    C: Any
    D: Any


@dataclass
class ZPKDefinition:
    """Definiție zero-pol-câștig: H = zpk(z, p, k)."""
    name: str
    zeros: Any  # VectorLiteral or VariableRef
    poles: Any
    gain: Any


@dataclass
class ZPKFromTF:
    """Conversie TF → ZPK: H2 = zpk(H)."""
    name: str
    tf_var: str


@dataclass
class ConnectionCmd:
    """Conexiune de sisteme: series(), parallel(), feedback()."""
    name: str  # variable name for result
    connection_type: str  # 'series', 'parallel', 'feedback'
    args: list[Any]  # VariableRef or NumberLiteral


@dataclass
class SS2TFCall:
    """Apel [num,den] = ss2tf(A,B,C,D)."""
    num_var: str
    den_var: str
    A: Any
    B: Any
    C: Any
    D: Any


@dataclass
class TF2SSCall:
    """Apel [A,B,C,D] = tf2ss(num,den)."""
    A_var: str
    B_var: str
    C_var: str
    D_var: str
    num: Any
    den: Any


@dataclass
class AnalysisCmd:
    """Comandă de analiză: step(H), bode(H), etc."""
    command: str  # 'step', 'impulse', 'bode', 'nyquist', 'rlocus', 'pzmap', 'margin', 'stepinfo'
    system_var: str
    extra_args: list[Any] = field(default_factory=list)


@dataclass
class MinrealCall:
    """Apel minreal: H_min = minreal(H)."""
    name: str
    system_var: str
    tolerance: float | None = None


@dataclass
class PoleZeroQuery:
    """Apel pole(H) sau zero(H)."""
    query_type: str  # 'pole' or 'zero'
    system_var: str


@dataclass
class IgnoredStatement:
    """Instrucțiune recunoscută dar ignorată (clear, close, clc, disp, fprintf, figure, etc.)."""
    text: str


@dataclass
class ParsedFile:
    """Rezultatul parsării unui fișier .m complet."""
    statements: list[Any]
    warnings: list[str] = field(default_factory=list)
