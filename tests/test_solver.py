import numpy as np
import pytest
from heii_lab.solver import WaveConfig, simulate, analytical_mode, semi_discrete_mode


def test_solver_matches_initial_condition():
    cfg = WaveConfig(1.0, 64, 1.0, 0.1, 0.005, 0.02)
    result = simulate(cfg)
    expected = np.cos(2.0 * np.pi * result.x_m / cfg.length_m)
    np.testing.assert_allclose(result.temperature_K[0], expected, atol=1e-14)


def test_solver_remains_finite():
    cfg = WaveConfig(1.0, 64, 1.0, 0.2, 0.005, 0.1)
    assert np.isfinite(simulate(cfg).temperature_K).all()


def test_cfl_violation_is_rejected():
    cfg = WaveConfig(1.0, 100, 1.0, 0.0, 0.02, 0.1)
    with pytest.raises(ValueError, match="CFL"):
        simulate(cfg)


def test_analytical_initial_condition():
    cfg = WaveConfig(1.0, 64, 2.0, 0.1, 0.002, 0.02)
    result = simulate(cfg)
    analytic = analytical_mode(cfg, np.array([0.0]))
    np.testing.assert_allclose(analytic[0], result.temperature_K[0], atol=1e-14)


def test_temporal_error_decreases_when_dt_is_reduced():
    errors = []

    for dt in (0.004, 0.002):
        cfg = WaveConfig(
            length_m=1.0,
            points=128,
            c2_m_s=1.0,
            gamma_per_s=0.1,
            dt_s=dt,
            duration_s=0.04,
        )

        result = simulate(cfg)

        reference = semi_discrete_mode(
            cfg,
            result.time_s,
        )

        error = result.temperature_K - reference

        rmse = np.sqrt(np.mean(error**2))
        errors.append(rmse)

    assert errors[1] < errors[0]


def test_spatial_convergence():
    errors = []
    resolutions = (50, 100, 200)

    courant = 0.2
    duration = 0.1

    for points in resolutions:
        length = 1.0
        c2 = 1.0

        dx = length / points
        dt = courant * dx / c2

        cfg = WaveConfig(
            length_m=length,
            points=points,
            c2_m_s=c2,
            gamma_per_s=0.1,
            dt_s=dt,
            duration_s=duration,
            amplitude_K=1.0,
            mode=1,
        )

        result = simulate(cfg)

        reference = analytical_mode(
            cfg,
            result.time_s,
        )

        error = result.temperature_K - reference
        rmse = np.sqrt(np.mean(error**2))

        errors.append(rmse)

    # The error should decrease as the spatial resolution increases.
    assert errors[1] < errors[0]
    assert errors[2] < errors[1]

    # Check approximately second-order convergence.
    assert errors[0] / errors[1] > 3.5
    assert errors[1] / errors[2] > 3.5


def test_spatial_discretization_converges_to_continuous_solution():
    resolutions = [50, 100, 200]
    errors = []

    evaluation_time = np.array([0.1], dtype=np.float64)

    for points in resolutions:
        config = WaveConfig(
            length_m=1.0,
            points=points,
            c2_m_s=1.0,
            gamma_per_s=0.1,
            dt_s=0.0005,
            duration_s=0.1,
            amplitude_K=1.0,
            mode=1,
        )

        continuous_solution = analytical_mode(
            config,
            evaluation_time,
        )[0]

        spatial_solution = semi_discrete_mode(
            config,
            evaluation_time,
        )[0]

        error = np.sqrt(np.mean((spatial_solution - continuous_solution) ** 2))

        errors.append(error)

    assert all(error > 0.0 for error in errors)

    assert errors[1] < errors[0]
    assert errors[2] < errors[1]

    convergence_ratios = [errors[i] / errors[i + 1] for i in range(len(errors) - 1)]

    assert all(ratio > 3.5 for ratio in convergence_ratios)
