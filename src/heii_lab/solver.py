from __future__ import annotations
from dataclasses import dataclass
import numpy as np
from numpy.typing import NDArray


@dataclass(frozen=True)
class WaveConfig:
    length_m: float
    points: int
    c2_m_s: float
    gamma_per_s: float
    dt_s: float
    duration_s: float
    amplitude_K: float = 1.0
    mode: int = 1

    @property
    def dx_m(self) -> float:
        return self.length_m / self.points

    @property
    def courant_number(self) -> float:
        return self.c2_m_s * self.dt_s / self.dx_m

    @property
    def steps(self) -> int:
        return int(round(self.duration_s / self.dt_s))

    def validate(self) -> None:
        for name in ("length_m", "points", "c2_m_s", "dt_s", "duration_s", "amplitude_K", "mode"):
            if getattr(self, name) <= 0:
                raise ValueError(f"{name} must be > 0")
        if self.points < 8:
            raise ValueError("points must be >= 8")
        if self.mode >= self.points // 2:
            raise ValueError("mode must be below the spatial Nyquist limit")
        if self.gamma_per_s < 0:
            raise ValueError("gamma_per_s must be >= 0")
        if self.courant_number > 1.0:
            raise ValueError(
                f"Unstable explicit time step: CFL={self.courant_number:.4g} > 1. "
                "Reduce dt_s or increase points."
            )


@dataclass
class SimulationResult:
    x_m: NDArray[np.float64]
    time_s: NDArray[np.float64]
    temperature_K: NDArray[np.float64]
    config: WaveConfig


def initial_mode(config: WaveConfig):
    config.validate()
    x = np.arange(config.points, dtype=float) * config.dx_m
    k = 2.0 * np.pi * config.mode / config.length_m
    return x, config.amplitude_K * np.cos(k * x)


def simulate(config: WaveConfig) -> SimulationResult:
    'Solve the reduced damped wave equation with periodic boundaries.'
    config.validate()
    if config.steps < 1:
        raise ValueError("duration_s must be at least one time step")

    x, current = initial_mode(config)
    dx, dt = config.dx_m, config.dt_s
    c, gamma = config.c2_m_s, config.gamma_per_s

    def laplacian(values):
        return (np.roll(values, -1) - 2.0 * values + np.roll(values, 1)) / dx**2

    # Taylor start-up; initial time derivative is zero.
    previous = current + 0.5 * dt**2 * c**2 * laplacian(current)
    history = [current.copy()]
    times = [0.0]
    denom = 1.0 + gamma * dt

    for n in range(config.steps):
        following = (
            2.0 * current
            - (1.0 - gamma * dt) * previous
            + (c * dt) ** 2 * laplacian(current)
        ) / denom
        previous, current = current, following
        history.append(current.copy())
        times.append((n + 1) * dt)

    return SimulationResult(
        x_m=x,
        time_s=np.asarray(times),
        temperature_K=np.asarray(history),
        config=config,
    )


def analytical_mode(config: WaveConfig, time_s: NDArray[np.float64]):
    'Continuum solution for a sinusoidal mode and zero initial time derivative.'
    config.validate()
    k = 2.0 * np.pi * config.mode / config.length_m
    discriminant = (config.c2_m_s * k) ** 2 - config.gamma_per_s**2
    if discriminant <= 0:
        raise ValueError("Analytical reference requires the underdamped regime gamma < c2*k")
    omega_d = np.sqrt(discriminant)
    temporal = np.exp(-config.gamma_per_s * time_s) * (
        np.cos(omega_d * time_s)
        + (config.gamma_per_s / omega_d) * np.sin(omega_d * time_s)
    )
    x = np.arange(config.points, dtype=float) * config.dx_m
    spatial = np.cos(k * x)
    return config.amplitude_K * temporal[:, None] * spatial[None, :]


def semi_discrete_mode(
    config: WaveConfig,
    time_s: NDArray[np.float64],
):
    """
    Exact solution in time for the spatially discretized
    damped wave equation.
    """
    config.validate()

    k = 2.0 * np.pi * config.mode / config.length_m
    dx = config.dx_m

    eigenvalue = (
        -4.0 / dx**2
        * np.sin(k * dx / 2.0)**2
    )

    omega_squared = (
        -config.c2_m_s**2 * eigenvalue
        - config.gamma_per_s**2
    )

    if omega_squared <= 0:
        raise ValueError("Reference requires the underdamped regime")

    omega = np.sqrt(omega_squared)
    gamma = config.gamma_per_s

    temporal = np.exp(-gamma * time_s) * (
        np.cos(omega * time_s)
        + gamma / omega * np.sin(omega * time_s)
    )

    x = np.arange(config.points) * dx
    spatial = np.cos(k * x)

    return (
        config.amplitude_K
        * temporal[:, None]
        * spatial[None, :]
    )