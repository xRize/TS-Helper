from ts_helper.parser.matlab_parser import parse_text
from main import _build_systems, _analyze_system
import json

code = "H = tf([1], [1 2 10]);"
parsed = parse_text(code)
systems = _build_systems(parsed.statements)
info = _analyze_system(systems[0])

# Gasim analiza de frecventa
freq_analysis = next(a for a in info['analyses'] if 'Frecven' in a.title)

for step in freq_analysis.steps:
    print(f"Step: {step.description}")
    for formula in step.formulas:
        print(f"  Formula: {formula}")
    if step.interpretation:
        print(f"  Interpretation: {step.interpretation}")
