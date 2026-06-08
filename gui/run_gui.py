#!/usr/bin/env python3
"""Run script for the GUI version of TS-Helper."""

import sys
from pathlib import Path

# Add the project root to Python path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from gui.models.system import System
from gui.analysis.poles_zeros import analyze_poles_zeros
from gui.analysis.stability import analyze_stability
from gui.analysis.time_response import analyze_step_response, analyze_impulse_response
from gui.analysis.steady_state_error import analyze_steady_state_error
from gui.analysis.performance import analyze_performance
from gui.analysis.frequency import analyze_frequency
from gui.analysis.root_locus import analyze_root_locus
from gui.analysis.state_space import analyze_state_space
from gui.output.markdown_gen import generate_report
from gui.output.plot_gen import generate_all_plots


def main():
    """Run a complete analysis pipeline for a test system."""
    # Create a test system: H(s) = 1/(s^2 + 2s + 1)
    system = System.from_tf([1], [1, 2, 1], name="test_system")
    
    print(f"System created: {system}")
    print(f"Order: {system.order}")
    print(f"Poles: {system.poles}")
    print(f"Zeros: {system.zeros}")
    print(f"Stable: {system.is_stable}")
    
    # Run all analyses
    analyses = []
    analyses.append(analyze_poles_zeros(system))
    analyses.append(analyze_stability(system))
    analyses.append(analyze_step_response(system))
    analyses.append(analyze_impulse_response(system))
    analyses.append(analyze_steady_state_error(system))
    analyses.append(analyze_performance(system))
    analyses.append(analyze_frequency(system))
    analyses.append(analyze_root_locus(system))
    analyses.append(analyze_state_space(system))
    
    # Generate plots
    plots = generate_all_plots(system, output_dir="/tmp/gui_plots")
    
    # Prepare report data
    systems_info = [{
        'name': system.name,
        'tf_latex': system.tf_expr,
        'analyses': analyses,
        'plots': plots
    }]
    
    # Generate report
    output_path = "/tmp/gui_report.md"
    report = generate_report(systems_info, output_path)
    
    print(f"\nReport generated: {output_path}")
    print(f"Report length: {len(report)} characters")
    print("\nFirst 1000 characters:")
    print(report[:1000])


if __name__ == "__main__":
    main()
