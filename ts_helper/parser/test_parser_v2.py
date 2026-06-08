from ts_helper.parser.matlab_parser import _parse_vector_content

def test():
    v = _parse_vector_content("1 - 2")
    print(f"Vector '1 - 2': {v}")
    
    v2 = _parse_vector_content("1 -2")
    print(f"Vector '1 -2': {v2}")

if __name__ == "__main__":
    test()
