import requests
import json

url = "http://localhost:8000/analyze"
payload = {
    "code": "H = tf([2 2], [2 5 7]);"
}
response = requests.post(url, json=payload)
data = response.json()

# Verificăm primul sistem
system = data['systems'][0]
print(f"System: {system['name']}")
print(f"TF Latex: {system['tf_latex']}")

# Căutăm analiza de poli
poles_analysis = next(a for a in system['analyses'] if 'Poli' in a['title'])
print(f"\nAnalysis: {poles_analysis['title']}")
for i, step in enumerate(poles_analysis['steps']):
    print(f"Step {i+1}: {step['description']}")
    for f in step['formulas']:
        print(f"  Formula: {f}")
    if step['interpretation']:
        print(f"  Interpretation: {step['interpretation']}")

print(f"\nConclusion: {poles_analysis['conclusion']}")
