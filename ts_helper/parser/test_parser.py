from ts_helper.parser.matlab_parser import _parse_matrix, _parse_vector_content
import sympy as sp

def test():
    content = "0 1; -2 -3"
    mat = _parse_matrix(content)
    print(f"Matrix: {mat}")

    content_vec = "1 2 3"
    vec = _parse_vector_content(content_vec)
    print(f"Vector: {vec}")

    content_vec2 = "1, 2, 3"
    vec2 = _parse_vector_content(content_vec2)
    print(f"Vector with commas: {vec2}")

    content_vec3 = "1 -2 3"
    vec3 = _parse_vector_content(content_vec3)
    print(f"Vector with negative: {vec3}")

if __name__ == "__main__":
    test()
