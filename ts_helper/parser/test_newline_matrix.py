from ts_helper.parser.matlab_parser import parse_text

def test():
    code = """
A = [
  1 2
  3 4
]
"""
    parsed = parse_text(code)
    for stmt in parsed.statements:
        print(f"Statement: {stmt}")

if __name__ == "__main__":
    test()
