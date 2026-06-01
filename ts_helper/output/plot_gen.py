"""Generare grafice matplotlib pentru analize."""

import numpy as np
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt


def _get_numeric_tf(system):
    """Extrage coeficienți numerici din System pentru scipy/control."""
    import sympy as sp
    num = [float(c) for c in system.num_coeffs]
    den = [float(c) for c in system.den_coeffs]
    return num, den


def plot_step_response(system, output_dir: Path) -> str:
    """Generează graficul răspunsului la treaptă."""
    from scipy import signal
    num, den = _get_numeric_tf(system)
    sys_tf = signal.TransferFunction(num, den)
    t, y = signal.step(sys_tf)

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.plot(t, y, 'b-', linewidth=1.5)
    ax.set_xlabel('Timp [s]')
    ax.set_ylabel('y(t)')
    ax.set_title(f'Răspunsul la Treaptă — {system.name}')
    ax.grid(True, alpha=0.3)
    ax.axhline(y=y[-1], color='r', linestyle='--', alpha=0.5, label=f'y(∞) = {y[-1]:.4f}')
    ax.legend()

    fname = f"step_{system.name}.png"
    fig.savefig(output_dir / fname, dpi=300, bbox_inches='tight')
    plt.close(fig)
    return fname


def plot_impulse_response(system, output_dir: Path) -> str:
    """Generează graficul răspunsului la impuls."""
    from scipy import signal
    num, den = _get_numeric_tf(system)
    sys_tf = signal.TransferFunction(num, den)
    t, y = signal.impulse(sys_tf)

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.plot(t, y, 'b-', linewidth=1.5)
    ax.set_xlabel('Timp [s]')
    ax.set_ylabel('h(t)')
    ax.set_title(f'Răspunsul la Impuls — {system.name}')
    ax.grid(True, alpha=0.3)

    fname = f"impulse_{system.name}.png"
    fig.savefig(output_dir / fname, dpi=300, bbox_inches='tight')
    plt.close(fig)
    return fname


def plot_bode(system, output_dir: Path) -> str:
    """Generează diagrama Bode."""
    from scipy import signal
    num, den = _get_numeric_tf(system)
    sys_tf = signal.TransferFunction(num, den)
    w, mag, phase = signal.bode(sys_tf)

    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(8, 7), sharex=True)

    ax1.semilogx(w, mag, 'b-', linewidth=1.5)
    ax1.set_ylabel('Modul [dB]')
    ax1.set_title(f'Diagrama Bode — {system.name}')
    ax1.grid(True, which='both', alpha=0.3)
    ax1.axhline(y=0, color='r', linestyle='--', alpha=0.5)

    ax2.semilogx(w, phase, 'b-', linewidth=1.5)
    ax2.set_xlabel('Pulsație [rad/s]')
    ax2.set_ylabel('Fază [°]')
    ax2.grid(True, which='both', alpha=0.3)
    ax2.axhline(y=-180, color='r', linestyle='--', alpha=0.5)

    fname = f"bode_{system.name}.png"
    fig.savefig(output_dir / fname, dpi=300, bbox_inches='tight')
    plt.close(fig)
    return fname


def plot_nyquist(system, output_dir: Path) -> str:
    """Generează diagrama Nyquist."""
    from scipy import signal
    num, den = _get_numeric_tf(system)
    sys_tf = signal.TransferFunction(num, den)
    w = np.logspace(-3, 3, 5000)
    w, H_jw = signal.freqresp(sys_tf, w)

    fig, ax = plt.subplots(figsize=(7, 7))
    ax.plot(H_jw.real, H_jw.imag, 'b-', linewidth=1.5, label='$\\omega: 0 \\to +\\infty$')
    ax.plot(H_jw.real, -H_jw.imag, 'b--', linewidth=1, alpha=0.5, label='$\\omega: 0 \\to -\\infty$')
    ax.plot(-1, 0, 'rx', markersize=10, markeredgewidth=2, label='Punct critic (-1, 0)')
    ax.set_xlabel('Re')
    ax.set_ylabel('Im')
    ax.set_title(f'Diagrama Nyquist — {system.name}')
    ax.grid(True, alpha=0.3)
    ax.legend()
    ax.set_aspect('equal', adjustable='datalim')

    fname = f"nyquist_{system.name}.png"
    fig.savefig(output_dir / fname, dpi=300, bbox_inches='tight')
    plt.close(fig)
    return fname


def plot_root_locus(system, output_dir: Path) -> str:
    """Generează graficul locului rădăcinilor."""
    from scipy import signal
    num, den = _get_numeric_tf(system)

    # Calculăm root locus manual
    sys_tf = signal.TransferFunction(num, den)
    gains = np.logspace(-2, 4, 2000)
    all_roots = []
    for k in gains:
        cl_den = np.polyadd(den, k * np.array(num + [0] * (len(den) - len(num))))
        roots = np.roots(cl_den)
        all_roots.append(roots)

    fig, ax = plt.subplots(figsize=(7, 7))

    # Plotăm fiecare ramură
    all_roots = np.array(all_roots)
    for i in range(all_roots.shape[1]):
        ax.plot(all_roots[:, i].real, all_roots[:, i].imag, 'b.', markersize=0.5)

    # Polii și zerourile
    poles_num = np.roots(den)
    zeros_num = np.roots(num) if len(num) > 1 else []
    ax.plot(poles_num.real, poles_num.imag, 'rx', markersize=10, markeredgewidth=2, label='Poli')
    if len(zeros_num) > 0:
        ax.plot(zeros_num.real, zeros_num.imag, 'go', markersize=10, markeredgewidth=2,
                fillstyle='none', label='Zerouri')

    ax.set_xlabel('Re')
    ax.set_ylabel('Im')
    ax.set_title(f'Locul Rădăcinilor — {system.name}')
    ax.grid(True, alpha=0.3)
    ax.legend()
    ax.axhline(y=0, color='k', linewidth=0.5)
    ax.axvline(x=0, color='k', linewidth=0.5)

    fname = f"rlocus_{system.name}.png"
    fig.savefig(output_dir / fname, dpi=300, bbox_inches='tight')
    plt.close(fig)
    return fname


def plot_pzmap(system, output_dir: Path) -> str:
    """Generează harta poli-zerouri."""
    import sympy as sp

    fig, ax = plt.subplots(figsize=(7, 7))

    poles = [(complex(sp.N(p)).real, complex(sp.N(p)).imag) for p in system.poles]
    zeros = [(complex(sp.N(z)).real, complex(sp.N(z)).imag) for z in system.zeros]

    if poles:
        px, py = zip(*poles)
        ax.plot(px, py, 'rx', markersize=12, markeredgewidth=2, label='Poli')
    if zeros:
        zx, zy = zip(*zeros)
        ax.plot(zx, zy, 'go', markersize=12, markeredgewidth=2, fillstyle='none', label='Zerouri')

    ax.set_xlabel('Re')
    ax.set_ylabel('Im')
    ax.set_title(f'Harta Poli-Zerouri — {system.name}')
    ax.grid(True, alpha=0.3)
    ax.legend()
    ax.axhline(y=0, color='k', linewidth=0.5)
    ax.axvline(x=0, color='k', linewidth=0.5)

    fname = f"pzmap_{system.name}.png"
    fig.savefig(output_dir / fname, dpi=300, bbox_inches='tight')
    plt.close(fig)
    return fname


def generate_all_plots(system, output_dir: Path) -> dict[str, str]:
    """Generează toate graficele pentru un sistem. Returnează dict {tip: filename}."""
    output_dir.mkdir(parents=True, exist_ok=True)
    plots = {}

    try:
        plots['step'] = plot_step_response(system, output_dir)
    except Exception as e:
        plots['step'] = f"EROARE: {e}"

    try:
        plots['impulse'] = plot_impulse_response(system, output_dir)
    except Exception as e:
        plots['impulse'] = f"EROARE: {e}"

    try:
        plots['bode'] = plot_bode(system, output_dir)
    except Exception as e:
        plots['bode'] = f"EROARE: {e}"

    try:
        plots['nyquist'] = plot_nyquist(system, output_dir)
    except Exception as e:
        plots['nyquist'] = f"EROARE: {e}"

    try:
        plots['rlocus'] = plot_root_locus(system, output_dir)
    except Exception as e:
        plots['rlocus'] = f"EROARE: {e}"

    try:
        plots['pzmap'] = plot_pzmap(system, output_dir)
    except Exception as e:
        plots['pzmap'] = f"EROARE: {e}"

    return plots
