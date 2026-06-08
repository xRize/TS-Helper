import numpy as np
import sympy as sp
from scipy import signal

def _get_numeric_tf(system):
    num = [float(c) for c in system.num_coeffs]
    den = [float(c) for c in system.den_coeffs]
    return num, den

def get_step_response_data(system):
    num, den = _get_numeric_tf(system)
    sys_tf = signal.TransferFunction(num, den)
    t, y = signal.step(sys_tf)
    return {
        "t": t.tolist(),
        "y": y.tolist(),
        "steady_state": float(y[-1])
    }

def get_impulse_response_data(system):
    num, den = _get_numeric_tf(system)
    sys_tf = signal.TransferFunction(num, den)
    t, y = signal.impulse(sys_tf)
    return {
        "t": t.tolist(),
        "y": y.tolist()
    }

def get_bode_data(system):
    num, den = _get_numeric_tf(system)
    sys_tf = signal.TransferFunction(num, den)
    w, mag, phase = signal.bode(sys_tf)
    return {
        "w": w.tolist(),
        "mag": mag.tolist(),
        "phase": phase.tolist()
    }

def get_nyquist_data(system):
    num, den = _get_numeric_tf(system)
    sys_tf = signal.TransferFunction(num, den)
    w = np.logspace(-3, 3, 2000)
    w, H_jw = signal.freqresp(sys_tf, w)
    return {
        "real": H_jw.real.tolist(),
        "imag": H_jw.imag.tolist(),
        "w": w.tolist()
    }

def get_root_locus_data(system):
    num, den = _get_numeric_tf(system)
    gains = np.logspace(-2, 4, 1000)
    branches_real = []
    branches_imag = []
    
    # Pad num to same length as den
    num_padded = np.zeros_like(den, dtype=float)
    num_padded[-len(num):] = num
    
    for k in gains:
        cl_den = den + k * num_padded
        roots = np.roots(cl_den)
        roots.sort() # Try to maintain branch continuity, though imperfect
        branches_real.append(roots.real.tolist())
        branches_imag.append(roots.imag.tolist())
        
    return {
        "branches_real": branches_real, # List of lists
        "branches_imag": branches_imag,
        "poles": [{"re": float(p.real), "im": float(p.imag)} for p in np.roots(den)],
        "zeros": [{"re": float(z.real), "im": float(z.imag)} for z in np.roots(num)] if len(num) > 1 else []
    }

def get_pzmap_data(system):
    poles = [complex(sp.N(p)) for p in system.poles]
    zeros = [complex(sp.N(z)) for z in system.zeros]
    return {
        "poles": [{"re": p.real, "im": p.imag} for p in poles],
        "zeros": [{"re": z.real, "im": z.imag} for z in zeros]
    }

def get_all_plots_data(system):
    plots_data = {}
    try:
        plots_data['step'] = get_step_response_data(system)
    except: pass
    try:
        plots_data['impulse'] = get_impulse_response_data(system)
    except: pass
    try:
        plots_data['bode'] = get_bode_data(system)
    except: pass
    try:
        plots_data['nyquist'] = get_nyquist_data(system)
    except: pass
    try:
        plots_data['rlocus'] = get_root_locus_data(system)
    except: pass
    try:
        plots_data['pzmap'] = get_pzmap_data(system)
    except: pass
    return plots_data
