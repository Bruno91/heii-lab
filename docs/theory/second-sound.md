
# Reduced Model: Damped Wave Equation

## 1. Purpose

This document describes the reduced one-dimensional equation implemented in Experiment 001.

The model is intended to develop and verify the numerical solver. It is not a complete formulation of Landau's two-fluid hydrodynamics, a microscopic model of He II, or an experimentally validated prediction for a particular helium state.

## 2. Physical Context

In superfluid helium (He II), second sound is a propagating hydrodynamic mode associated with coupled thermal and normal/superfluid-fluid dynamics.

Its quantitative behavior depends on the thermodynamic state and relevant transport and dissipative processes.

Experiment 001 does not solve the complete coupled equations. Instead, it studies the generic propagation and damping of a scalar temperature perturbation.

## 3. Governing Equation

The reduced model is:

\[
\frac{\partial^2 T}{\partial t^2}
+ 2\gamma\frac{\partial T}{\partial t}
= c_2^2\frac{\partial^2 T}{\partial x^2}
\]

Where:

- \(T(x,t)\): temperature perturbation relative to equilibrium, in K.
- \(x\): spatial coordinate, in m.
- \(t\): time, in s.
- \(c_2\): wave-speed parameter, in m/s.
- \(\gamma\): damping coefficient, in 1/s.

The equation is linear, homogeneous, and has constant coefficients.

## 4. Domain and Boundary Conditions

The domain has length \(L\) and periodic boundary conditions:

\[
T(x+L,t)=T(x,t)
\]

The numerical grid contains \(N\) points:

\[
\Delta x = \frac{L}{N}
\]

\[
x_j=j\Delta x,\qquad j=0,\ldots,N-1
\]

The endpoint \(x=L\) is not duplicated.

## 5. Initial Conditions

The initial temperature perturbation is a single cosine mode:

\[
T(x,0)=A\cos(kx)
\]

The initial time derivative is zero:

\[
\left.\frac{\partial T}{\partial t}\right|_{t=0}=0
\]

The wavenumber is:

\[
k=\frac{2\pi m}{L}
\]

Where \(m\) is the spatial mode number.

## 6. Continuous Analytical Solution

For the underdamped regime:

\[
\gamma<c_2k
\]

The damped angular frequency is:

\[
\omega_d=\sqrt{c_2^2k^2-\gamma^2}
\]

The analytical solution is:

\[
T(x,t)=Ae^{-\gamma t}
\left[
\cos(\omega_dt)
+\frac{\gamma}{\omega_d}\sin(\omega_dt)
\right]\cos(kx)
\]

This solution is used as a reference for the reduced mathematical model.

It is not an experimental He II reference dataset.

## 7. Numerical Discretization

The spatial second derivative is approximated using centered finite differences:

\[
(\partial_{xx}T)_j \approx
\frac{T_{j+1}-2T_j+T_{j-1}}{\Delta x^2}
\]

Periodic wrapping is applied at the domain boundaries.

The time recurrence is:

\[
(1+\gamma\Delta t)T_j^{n+1}
=
2T_j^n
-(1-\gamma\Delta t)T_j^{n-1}
+c_2^2\Delta t^2(\Delta_hT^n)_j
\]

The initial previous-time level is constructed using a Taylor expansion:

\[
T^{-1}=T^0+
\frac{1}{2}c_2^2\Delta t^2\Delta_hT^0
\]

## 8. Courant Number

The implementation calculates:

\[
C=\frac{c_2\Delta t}{\Delta x}
\]

The current implementation rejects configurations where:

\[
C>1
\]

This is the explicit-step restriction enforced by the current software. It should not be interpreted as a complete stability analysis for every possible model extension.

## 9. Semi-Discrete Analytical Reference

The eigenvalue of the periodic centered finite-difference Laplacian for a Fourier mode is:

\[
\lambda_h=
-\frac{4}{\Delta x^2}
\sin^2\left(\frac{k\Delta x}{2}\right)
\]

The corresponding semi-discrete angular frequency is:

\[
\omega_h=
\sqrt{-c_2^2\lambda_h-\gamma^2}
\]

The semi-discrete reference is exact in continuous time for the spatially discretized system.

It allows the temporal integration error to be evaluated independently of the spatial discretization error.

## 10. Limitations

The current model does not include:

- Separate normal-fluid and superfluid velocity fields.
- Entropy and density evolution.
- Temperature-dependent thermodynamic properties.
- Mutual friction.
- Quantized vortex dynamics.
- Nonlinear Gorter-Mellink effects.
- Complex geometries.
- Boundary heat-flux models.
- Experimental calibration.

Therefore, this implementation should be described as a reduced damped-wave model, not a complete He II simulator.

## 11. Reference Physical Data: Second Sound Velocity

### 11.1 Source

The reference values for second sound velocity are taken from:

Donnelly, R. J., & Barenghi, C. F. (1998).

*The Observed Properties of Liquid Helium at the Saturated Vapor Pressure.*

Journal of Physical and Chemical Reference Data, 27, 1217–1274.

DOI: https://doi.org/10.1063/1.556028

Source: https://srd.nist.gov/jpcrdreprint/1.556028.pdf

### 11.2 Dataset

The implementation uses the recommended second sound velocity values published in Table 4.3.

Dataset characteristics:

- Pressure condition: Saturated Vapor Pressure (SVP).
- Temperature scale: ITS-90 (`T90` in the publication).
- Temperature unit: kelvin (K).
- Velocity unit: meters per second (m/s).
- Published temperature range: 0.6000 K to 2.1768 K.

These values represent a reference dataset for a specific thermodynamic pressure condition. They do not describe the complete temperature-pressure dependence of second sound velocity.

### 11.3 Numerical Implementation

The current implementation provides the function:

`second_sound_velocity_svp(temperature_K)`

It estimates second sound velocity using linear interpolation between the published reference points.

The implementation:

- Rejects temperatures outside the tabulated range.
- Rejects non-finite temperature inputs.
- Does not perform extrapolation.
- Uses the published tabulated values rather than a fitted or experimentally calibrated model.

Linear interpolation is the current numerical approximation. It does not reproduce the spline interpolation method described in the original publication.

### 11.4 Limitations

The published values are rounded reference values. Interpolation between them introduces an additional numerical approximation.

The current implementation does not account for pressure variations away from saturated vapor pressure, nor does it calculate other thermodynamic properties.

A future implementation should reproduce and verify the original spline method described by Donnelly and Barenghi before replacing the current interpolation approach.

## 12. Future Work

Future physical models should incorporate:

- Thermodynamic properties of He II with traceable sources.
- Temperature and pressure dependence.
- More complete two-fluid equations.
- Experimental benchmark datasets.
- Quantified numerical and physical uncertainties.
