import sys
from pathlib import Path
sys.path.append(str(Path.cwd()))

from ts_helper.models.system import System
from ts_helper.output.plot_gen import generate_all_plots_data

# Sistemul din exemplu
H = System.from_tf([2, 2], [2, 5, 7], name="H")
data = generate_all_plots_data(H)

print("Keys in data:", data.keys())
if 'bode' in data:
    print("Bode data w length:", len(data['bode']['w']))
else:
    print("Bode data MISSING")

if 'nyquist' in data:
    print("Nyquist data real length:", len(data['nyquist']['real']))
else:
    print("Nyquist data MISSING")
