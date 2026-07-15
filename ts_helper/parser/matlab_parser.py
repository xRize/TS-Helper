"""Parser pentru subsetul MATLAB utilizat în Teoria Sistemelor."""

import re
import sympy as sp
from pathlib import Path

from ts_helper.parser.ast_nodes import (
    NumberLiteral, VectorLiteral, MatrixLiteral, VariableRef, Expression,
    ConvCall, ScalarAssignment, VectorAssignment, MatrixAssignment,
    TFDefinition, TFFromSS, SSDefinition, ZPKDefinition, ZPKFromTF,
    ConnectionCmd, SS2TFCall, TF2SSCall, AnalysisCmd, MinrealCall,
    PoleZeroQuery, IgnoredStatement, ParsedFile,
)
from ts_helper.utils.errors import EroareParsare, EroareSintaxa

# Instrucțiuni ignorate (nu produc date relevante pentru analiză)
IGNORED_COMMANDS = {
    'clear', 'close', 'clc', 'disp', 'fprintf', 'figure', 'grid',
    'title', 'hold', 'plot', 'subplot', 'xlabel', 'ylabel', 'legend',
    'num2str', 'imshow', 'imread', 'im2bw', 'rgb2gray', 'graythresh',
    'bwboundaries', 'regionprops', 'pause', 'if', 'else', 'end', 'for',
    'set', 'get', 'all', 'real',
}

# Comenzi de analiză suportate
ANALYSIS_COMMANDS = {
    'step', 'impulse', 'bode', 'nyquist', 'rlocus', 'pzmap',
    'margin', 'stepinfo', 'lsim', 'rltool',
}

# Comenzi de conexiune
CONNECTION_COMMANDS = {'series', 'parallel', 'feedback'}


def parse_file(filepath: str | Path) -> ParsedFile:
    """Parsează un fișier .m și returnează structura AST."""
    filepath = Path(filepath)
    try:
        text = filepath.read_text(encoding='utf-8', errors='replace')
    except OSError as e:
        from ts_helper.utils.errors import EroareFisier
        raise EroareFisier(str(filepath), f"Nu se poate citi fișierul: {e}")

    return parse_text(text, source=str(filepath))


def parse_text(text: str, source: str = "<string>") -> ParsedFile:
    """Parsează text MATLAB și returnează structura AST."""
    statements = []
    warnings = []

    # Comentariile trebuie eliminate înainte de a uni expresii pe mai multe linii;
    # altfel textul unui comentariu dintr-un literal este interpretat ca date.
    text = "\n".join(_strip_comment(line) for line in text.splitlines())

    # Unește liniile continuate cu ...
    text = re.sub(r'\.\.\.\s*\n', '', text)

    # Unește liniile cu matrice multi-linie (detectează [ fără ] pe aceeași linie)
    text = _join_multiline_brackets(text)

    logical_lines = []
    for raw_line in text.split('\n'):
        logical_lines.extend(_split_statements(raw_line))

    for line_num, raw_line in enumerate(logical_lines, 1):
        line = _strip_comment(raw_line).strip()
        if not line:
            continue
        # Elimină ; de la sfârșit
        line = line.rstrip(';').strip()
        if not line:
            continue

        try:
            result = _parse_line(line, line_num)
            if result is not None:
                statements.append(result)
        except EroareSintaxa as e:
            warnings.append(f"Linia {line_num}: {e}")
        except EroareParsare:
            raise
        except Exception as e:
            warnings.append(f"Linia {line_num}: Nu s-a putut parsa: '{line}' ({e})")

    return ParsedFile(statements=statements, warnings=warnings)


def _split_statements(line: str) -> list[str]:
    """Split semicolon-separated MATLAB statements outside literals."""
    result = []
    start = 0
    bracket_depth = 0
    paren_depth = 0
    in_string = False
    quote = None
    for i, ch in enumerate(line):
        if ch in ("'", '"'):
            if in_string and ch == quote:
                in_string = False
                quote = None
            elif not in_string:
                in_string = True
                quote = ch
        elif not in_string:
            if ch == '[':
                bracket_depth += 1
            elif ch == ']':
                bracket_depth = max(0, bracket_depth - 1)
            elif ch == '(':
                paren_depth += 1
            elif ch == ')':
                paren_depth = max(0, paren_depth - 1)
            elif ch == ';' and bracket_depth == 0 and paren_depth == 0:
                if line[start:i].strip():
                    result.append(line[start:i])
                start = i + 1
    if line[start:].strip():
        result.append(line[start:])
    return result


def _join_multiline_brackets(text: str) -> str:
    """Unește liniile care conțin matrice/vectori pe mai multe linii."""
    lines = text.split('\n')
    result = []
    buffer = None
    bracket_depth = 0
    for line in lines:
        stripped = line.strip()
        if buffer is not None:
            if not buffer.strip().endswith(';') and not buffer.strip().endswith(',') and not buffer.strip().endswith('['):
                buffer += '; ' + stripped
            else:
                buffer += ' ' + stripped
            bracket_depth += stripped.count('[') - stripped.count(']')
            if bracket_depth <= 0:
                result.append(buffer)
                buffer = None
                bracket_depth = 0
        elif '[' in stripped and stripped.count('[') > stripped.count(']'):
            buffer = stripped
            bracket_depth = stripped.count('[') - stripped.count(']')
        else:
            result.append(line)
    if buffer:
        result.append(buffer)
    return '\n'.join(result)


def _strip_comment(line: str) -> str:
    """Elimină comentariile MATLAB (% ...) dintr-o linie."""
    # Atenție la % în interiorul stringurilor — nu avem stringuri relevante
    in_string = False
    quote = None
    for i, ch in enumerate(line):
        if ch in ("'", '"'):
            if in_string and ch == quote:
                in_string = False
                quote = None
            elif not in_string:
                in_string = True
                quote = ch
        elif ch == '%' and not in_string:
            return line[:i]
    return line


def _parse_line(line: str, line_num: int):
    """Parsează o singură linie MATLAB și returnează nodul AST corespunzător."""

    # Verifică dacă linia începe cu o comandă ignorată
    first_word = re.match(r'^(\w+)', line)
    if first_word:
        cmd = first_word.group(1)
        if cmd in IGNORED_COMMANDS:
            return IgnoredStatement(text=line)

    # Verifică secțiuni %% (ignorate)
    if line.startswith('%%'):
        return None

    # Atribuire cu multiple outputs: [A,B,C,D] = tf2ss(...) sau [num,den] = ss2tf(...)
    m = re.match(r'\[([^\]]+)\]\s*=\s*(\w+)\s*\((.+)\)\s*$', line)
    if m:
        vars_str = m.group(1)
        func = m.group(2)
        args_str = m.group(3)
        var_names = [v.strip() for v in vars_str.split(',')]

        if func == 'tf2ss' and len(var_names) == 4:
            args = _split_top_level_args(args_str)
            if len(args) == 2:
                return TF2SSCall(
                    A_var=var_names[0], B_var=var_names[1],
                    C_var=var_names[2], D_var=var_names[3],
                    num=_parse_arg(args[0]), den=_parse_arg(args[1]),
                )

        if func == 'ss2tf' and len(var_names) == 2:
            args = _split_top_level_args(args_str)
            if len(args) == 4:
                return SS2TFCall(
                    num_var=var_names[0], den_var=var_names[1],
                    A=_parse_arg(args[0]), B=_parse_arg(args[1]),
                    C=_parse_arg(args[2]), D=_parse_arg(args[3]),
                )

        if func == 'step' or func == 'lsim':
            # [y,t] = step(H) or [y,t,x] = lsim(...)
            return IgnoredStatement(text=line)

        if func == 'deconv':
            return IgnoredStatement(text=line)

        return IgnoredStatement(text=line)

    # Atribuire simplă: var = expr
    m = re.match(r'^(\w+)\s*=\s*(.+)$', line)
    if m:
        var_name = m.group(1)
        rhs = m.group(2).strip()
        return _parse_assignment(var_name, rhs, line_num)

    # Comandă de analiză fără atribuire: step(H), bode(H), etc.
    m = re.match(r'^(\w+)\s*\((.+)\)\s*$', line)
    if m:
        func = m.group(1)
        args_str = m.group(2)

        if func in ANALYSIS_COMMANDS:
            args = _split_top_level_args(args_str)
            sys_var = args[0].strip()
            extra = [a.strip() for a in args[1:]] if len(args) > 1 else []
            return AnalysisCmd(command=func, system_var=sys_var, extra_args=extra)

        if func in ('pole', 'zero'):
            return PoleZeroQuery(query_type=func, system_var=args_str.strip())

        if func in IGNORED_COMMANDS or func in ('eig', 'rank', 'det', 'diag',
                                                  'ssdata', 'zpk', 'minreal',
                                                  'angularFunctionDescriptors',
                                                  'ellipticFourierDescriptors'):
            return IgnoredStatement(text=line)

    # Expresii standalone (ex: sqrt(...), atan2(...)) — ignorăm
    if re.match(r'^(sqrt|atan2|abs|angle|exp|log|sin|cos|tan)\s*\(', line):
        return IgnoredStatement(text=line)

    # Alte expresii standalone ignorate
    if re.match(r'^\w+\s*$', line):
        return IgnoredStatement(text=line)

    # Dacă nu am recunoscut nimic, ignorăm cu avertisment
    raise EroareSintaxa(line)


def _parse_assignment(var_name: str, rhs: str, line_num: int):
    """Parsează partea dreaptă a unei atribuiri."""

    rhs = rhs.strip().rstrip(';').strip()
    rhs = rhs.replace('^', '**')

    # tf(...) cu 2 argumente
    m = re.match(r'^tf\s*\((.+)\)$', rhs, re.DOTALL)
    if m:
        args_str = m.group(1)
        args = _split_top_level_args(args_str)

        if len(args) == 1:
            # tf(sys) — conversie din SS
            arg = args[0].strip()
            if re.match(r'^\w+$', arg):
                return TFFromSS(name=var_name, ss_var=arg)

        if len(args) >= 2:
            num_arg = _parse_arg(args[0].strip())
            den_arg = _parse_arg(args[1].strip())
            return TFDefinition(name=var_name, numerator=num_arg, denominator=den_arg)

    # ss(A, B, C, D)
    m = re.match(r'^ss\s*\((.+)\)$', rhs, re.DOTALL)
    if m:
        args = _split_top_level_args(m.group(1))
        if len(args) == 4:
            return SSDefinition(
                name=var_name,
                A=_parse_arg(args[0].strip()),
                B=_parse_arg(args[1].strip()),
                C=_parse_arg(args[2].strip()),
                D=_parse_arg(args[3].strip()),
            )

    # zpk(z, p, k) cu 3 args sau zpk(H) cu 1 arg
    m = re.match(r'^zpk\s*\((.+)\)$', rhs, re.DOTALL)
    if m:
        args = _split_top_level_args(m.group(1))
        if len(args) == 1:
            arg = args[0].strip()
            if re.match(r'^\w+$', arg):
                return ZPKFromTF(name=var_name, tf_var=arg)
        if len(args) == 3:
            return ZPKDefinition(
                name=var_name,
                zeros=_parse_arg(args[0].strip()),
                poles=_parse_arg(args[1].strip()),
                gain=_parse_arg(args[2].strip()),
            )

    # Conexiuni: series(), parallel(), feedback()
    m = re.match(r'^(series|parallel|feedback)\s*\((.+)\)$', rhs)
    if m:
        conn_type = m.group(1)
        args = _split_top_level_args(m.group(2))
        parsed_args = [_parse_arg(a.strip()) for a in args]
        return ConnectionCmd(name=var_name, connection_type=conn_type, args=parsed_args)

    # conv(...)
    m = re.match(r'^conv\s*\((.+)\)$', rhs)
    if m:
        conv_node = _parse_conv(rhs)
        return VectorAssignment(name=var_name, value=conv_node)

    # minreal(H) sau minreal(H, tol)
    m = re.match(r'^minreal\s*\((.+)\)$', rhs)
    if m:
        args = _split_top_level_args(m.group(1))
        sys_var = args[0].strip()
        tol = float(args[1].strip()) if len(args) > 1 else None
        return MinrealCall(name=var_name, system_var=sys_var, tolerance=tol)

    # tf2ss sau ss2tf fără multiple outputs
    m = re.match(r'^tf\s*\((.+)\)$', rhs)
    if m:
        pass  # Already handled above

    # Matrice: [... ; ...]
    m = re.match(r'^\[(.+)\]$', rhs, re.DOTALL)
    if m:
        content = m.group(1)
        if ';' in content:
            mat = _parse_matrix(content)
            return MatrixAssignment(name=var_name, value=mat)
        else:
            vec = _parse_vector_content(content)
            return VectorAssignment(name=var_name, value=vec)

    # diag(...) și alte funcții — ignorăm
    m = re.match(r'^(diag|eye|zeros|ones|linspace|logspace)\s*\(', rhs)
    if m:
        return IgnoredStatement(text=f"{var_name} = {rhs}")

    # Scalar sau expresie simplă
    try:
        val = _eval_scalar(rhs)
        return ScalarAssignment(name=var_name, value=NumberLiteral(val))
    except Exception:
        pass

    # Expresie generală (ex: 2*zeta*wn, A', etc.)
    if re.match(r'^[\w\.\+\-\*\/\^\(\)\s\',]+$', rhs):
        return ScalarAssignment(name=var_name, value=Expression(text=rhs))

    # Funcții nerecunoscute — ignorăm
    if re.match(r'^\w+\s*\(', rhs):
        return IgnoredStatement(text=f"{var_name} = {rhs}")

    raise EroareSintaxa(f"{var_name} = {rhs}")


def _parse_arg(arg: str):
    """Parsează un argument de funcție (vector, scalar, variabilă, conv, expresie)."""
    arg = arg.strip()

    # conv(...)
    if arg.startswith('conv('):
        return _parse_conv(arg)

    # Vector/matrice literal
    m = re.match(r'^\[(.*)\]$', arg, re.DOTALL)
    if m:
        content = m.group(1)
        if ';' in content:
            return _parse_matrix(content)
        return _parse_vector_content(content)

    # Scalar numeric
    try:
        val = _eval_scalar(arg)
        return NumberLiteral(val)
    except Exception:
        pass

    # Referință variabilă simplă
    if re.match(r'^[a-zA-Z_]\w*$', arg):
        return VariableRef(name=arg)

    # Expresie
    return Expression(text=arg)


def _parse_conv(text: str):
    """Parsează un apel conv(...) posibil imbricat."""
    m = re.match(r'^conv\s*\((.+)\)$', text)
    if not m:
        raise EroareSintaxa(text, "Apel conv() invalid")
    inner = m.group(1)
    args = _split_top_level_args(inner)
    if len(args) != 2:
        raise EroareSintaxa(text, "conv() necesită exact 2 argumente")
    return ConvCall(arg1=_parse_arg(args[0]), arg2=_parse_arg(args[1]))


def _parse_vector_content(content: str) -> VectorLiteral:
    """Parsează conținutul unui vector [a b c] sau [a, b, c]."""
    # Înlocuiește virgulele cu spații
    content = content.replace(',', ' ')
    if not content.strip():
        return VectorLiteral(elements=[])
    tokens = _tokenize_numbers(content)
    tokens = _merge_operator_tokens(tokens)

    elements = []
    for tok in tokens:
        try:
            elements.append(_eval_scalar(tok))
        except Exception:
            try:
                # Încearcă sympify pentru variabile/expresii
                elements.append(sp.sympify(tok.replace('^', '**'), evaluate=True))
            except Exception:
                elements.append(sp.sympify(tok.replace('^', '**'), evaluate=True))
    return VectorLiteral(elements=elements)


def _parse_matrix(content: str) -> MatrixLiteral:
    """Parsează conținutul unei matrice cu ; ca separator de linii."""
    rows = []
    for row_str in content.split(';'):
        row_str = row_str.strip()
        if not row_str:
            continue
        row_str = row_str.replace(',', ' ')
        tokens = _tokenize_numbers(row_str)
        tokens = _merge_operator_tokens(tokens)
        row = []
        for tok in tokens:
            try:
                row.append(_eval_scalar(tok))
            except Exception:
                try:
                    row.append(sp.sympify(tok.replace('^', '**'), evaluate=True))
                except Exception:
                    row.append(sp.sympify(tok.replace('^', '**'), evaluate=True))
        if row:
            rows.append(row)
    if rows and len({len(row) for row in rows}) != 1:
        raise EroareSintaxa(f"Matrice neregulată: {content}")
    return MatrixLiteral(rows=rows)


def _merge_operator_tokens(tokens: list[str]) -> list[str]:
    """Unește tokenii care sunt operatori solitari cu vecinii lor."""
    if not tokens:
        return []
    
    new_tokens = []
    i = 0
    while i < len(tokens):
        tok = tokens[i]
        # Dacă tokenul este un operator solitar, îl unim cu vecinii
        if tok in ('+', '-', '*', '/', '^') and new_tokens and i + 1 < len(tokens):
            prev = new_tokens.pop()
            nxt = tokens[i+1]
            new_tokens.append(prev + tok + nxt)
            i += 2
        elif tok in ('+', '-') and not new_tokens and i + 1 < len(tokens):
            # Unar la început
            nxt = tokens[i+1]
            new_tokens.append(tok + nxt)
            i += 2
        else:
            new_tokens.append(tok)
            i += 1
    return new_tokens


def _tokenize_numbers(text: str) -> list[str]:
    """Tokenizează un șir de numere separate prin spații, respectând semnul negativ."""
    tokens = []
    # Regex care prinde numere (inclusiv negative, cu punct zecimal, notație științifică)
    pattern = r'[-+]?(?:\d+\.?\d*|\.\d+)(?:[eE][-+]?\d+)?'
    # Dar și expresii ca 2*zeta*wn
    for part in re.findall(r'[^\s,]+', text):
        tokens.append(part)
    return tokens


def _eval_scalar(text: str) -> float:
    """Evaluează o expresie scalară simplă la o valoare float."""
    text = text.strip()
    # Înlocuiește ^ cu **
    text = text.replace('^', '**')
    # Permite doar caractere sigure
    if not re.match(r'^[\d\.\+\-\*\/\(\)\s eE]+$', text):
        raise ValueError(f"Nu se poate evalua: {text}")
    return float(eval(text))


def _split_top_level_args(text: str) -> list[str]:
    """Împarte argumentele la nivel superior (respectând paranteze și paranteze pătrate)."""
    args = []
    depth_paren = 0
    depth_bracket = 0
    current = []

    for ch in text:
        if ch == '(':
            depth_paren += 1
            current.append(ch)
        elif ch == ')':
            depth_paren -= 1
            current.append(ch)
        elif ch == '[':
            depth_bracket += 1
            current.append(ch)
        elif ch == ']':
            depth_bracket -= 1
            current.append(ch)
        elif ch == ',' and depth_paren == 0 and depth_bracket == 0:
            args.append(''.join(current))
            current = []
        else:
            current.append(ch)

    if current:
        args.append(''.join(current))

    return args
