
# Experiment 001 — One-Dimensional Damped Wave

## Objective

Implement and verify a one-dimensional damped-wave solver with periodic boundary conditions and a single sinusoidal initial mode.

The purpose is to validate the basic numerical machinery against analytical references.

This is a reduced mathematical model inspired by second-sound propagation. It is not yet a quantitative simulation of a particular He II state.

## Model

\[
\frac{\partial^2 T}{\partial t^2}
+2\gamma\frac{\partial T}{\partial t}
=c_2^2\frac{\partial^2 T}{\partial x^2}
\]

Initial conditions:

\[
T(x,0)=A\cos(kx)
\]

\[
T_t(x,0)=0
\]

Periodic boundary condition:

\[
T(x+L,t)=T(x,t)
\]

## Implementation

The solver is implemented in:

```text
src/heii_lab/solver.py
```

Main components:

- `WaveConfig`: simulation configuration.
- `initial_mode`: constructs the spatial grid and initial cosine mode.
- `simulate`: advances the damped wave equation.
- `analytical_mode`: evaluates the continuous analytical solution.
- `semi_discrete_mode`: evaluates the exact-in-time solution for the discrete spatial operator.

## Verification

The current automated test suite includes six tests:

| Test | Purpose |
|---|---|
| Initial condition | Verify the initial cosine mode. |
| Finite solution | Verify finite numerical values. |
| CFL rejection | Reject an excessive Courant number. |
| Analytical initial condition | Verify the analytical solution at t = 0. |
| Temporal convergence | Compare against the semi-discrete reference. |
| Spatial refinement | Verify decreasing RMS error under joint space-time refinement. |

## Spatial Refinement Configuration

The refinement test uses:

| Parameter | Value |
|---|---:|
| Domain length | 1 m |
| Wave speed parameter | 1 m/s |
| Damping coefficient | 0.1 1/s |
| Amplitude | 1 K |
| Mode | 1 |
| Duration | 0.1 s |
| Courant number | 0.2 |
| Spatial resolutions | 50, 100, 200 points |

The time step is reduced proportionally to the spatial grid spacing, keeping the Courant number constant.

The test checks that the RMS error against the continuous analytical solution decreases at every refinement level.

It also checks that the error ratios exceed 3.5.

Because both space and time are refined together, this is a joint space-time convergence check, not an isolated measurement of spatial error.

## Test Results

The project has successfully completed all six automated tests inside Docker.

Environment:

- Linux container.
- Python 3.11.18.
- pytest 9.2.0.

Result:

```text
6 passed
```

This confirms the tested numerical and software properties. It does not establish experimental accuracy for He II.

## Reproduction

Local execution:

```bash
python -m pytest -v
```

Docker execution:

```bash
docker compose build
docker compose run --rm heii-lab
```

## Acceptance Criteria

1. Initial condition matches the configured cosine mode.
2. Numerical solution remains finite in the tested case.
3. Excessive Courant number is rejected.
4. Analytical solution reproduces the initial condition.
5. Temporal error decreases under the tested time-step refinement.
6. RMS error decreases under joint space-time refinement.

## Next Steps

1. Isolate spatial convergence using the semi-discrete reference.
2. Identify literature-derived He II parameters.
3. Record temperature, pressure, units, uncertainty, and source.
4. Compare against published experimental or independently validated results.
5. Extend the model toward more complete He II hydrodynamics.
