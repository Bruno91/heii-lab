import csv
import json
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from heii_lab.solver import WaveConfig, simulate, analytical_mode


def run(output_dir="outputs"):
    # Illustrative numerical-test values, NOT He II material-property data.
    config = WaveConfig(
        length_m=0.10, points=200, c2_m_s=20.0,
        gamma_per_s=15.0, dt_s=2.0e-5, duration_s=0.004,
        amplitude_K=1.0e-3, mode=1,
    )
    result = simulate(config)
    reference = analytical_mode(config, result.time_s)
    error = result.temperature_K - reference
    rmse = float(np.sqrt(np.mean(error**2)))
    max_error = float(np.max(np.abs(error)))
    ref_rms = float(np.sqrt(np.mean(reference**2)))
    relative_rmse = rmse / ref_rms if ref_rms else float("nan")

    out = Path(output_dir)
    out.mkdir(parents=True, exist_ok=True)

    with (out / "experiment_001.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["time_s", "x_m", "temperature_numeric_K", "temperature_analytic_K"])
        for ti, t in enumerate(result.time_s):
            for xi, x in enumerate(result.x_m):
                writer.writerow([t, x, result.temperature_K[ti, xi], reference[ti, xi]])

    fig, axes = plt.subplots(1, 2, figsize=(12, 4.5), constrained_layout=True)
    mesh = axes[0].pcolormesh(
        result.x_m, result.time_s, result.temperature_K,
        shading="auto", cmap="coolwarm"
    )
    axes[0].set(title="Numerical temperature perturbation", xlabel="Position x (m)", ylabel="Time (s)")
    fig.colorbar(mesh, ax=axes[0], label="Temperature perturbation (K)")
    axes[1].plot(result.x_m, result.temperature_K[-1], label="Finite difference")
    axes[1].plot(result.x_m, reference[-1], "--", label="Analytical continuum")
    axes[1].set(title="Final-time spatial profile", xlabel="Position x (m)", ylabel="Temperature perturbation (K)")
    axes[1].legend()
    fig.savefig(out / "experiment_001.png", dpi=160)
    plt.close(fig)

    metadata = {
        "experiment": "001-second-sound-1d",
        "model": "reduced damped wave equation; periodic boundary conditions",
        "scientific_status": "numerical prototype; not validated against He II measurements",
        "parameter_status": "illustrative test values; not physical He II properties",
        "parameters": {
            "length_m": config.length_m, "points": config.points,
            "c2_m_s": config.c2_m_s, "gamma_per_s": config.gamma_per_s,
            "dt_s": config.dt_s, "duration_s": config.duration_s,
            "amplitude_K": config.amplitude_K, "mode": config.mode,
            "dx_m": config.dx_m, "courant_number": config.courant_number,
        },
        "validation_against_continuum_mode": {
            "rmse_K": rmse, "max_abs_error_K": max_error,
            "relative_rmse": relative_rmse,
        },
        "outputs": ["experiment_001.csv", "experiment_001.png"],
    }
    (out / "experiment_001_metadata.json").write_text(json.dumps(metadata, indent=2), encoding="utf-8")
    return metadata


def main():
    metadata = run()
    metrics = metadata["validation_against_continuum_mode"]
    print("Experiment 001 completed.")
    print(f"CFL: {metadata['parameters']['courant_number']:.4f}")
    print(f"RMSE: {metrics['rmse_K']:.6e} K")
    print(f"Relative RMSE: {metrics['relative_rmse']:.6e}")
    print("Outputs written to ./outputs/")


if __name__ == "__main__":
    main()
