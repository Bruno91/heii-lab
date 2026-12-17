
from __future__ import annotations

from math import isfinite


# Reference:
# Donnelly, R. J., & Barenghi, C. F. (1998).
# The Observed Properties of Liquid Helium
# at the Saturated Vapor Pressure.
# Journal of Physical and Chemical Reference Data, 27, 1217-1274.
# Table 4.2.
#
# DOI: https://doi.org/10.1063/1.556028
#
# Original evaluation algorithm:
# Appendix 23.1.2 (HP BASIC) and 23.1.3 (C).
#
# Index zero is reserved to preserve the original
# one-based indexing used by the published routines.

REFERENCE = {
    "authors": "Donnelly and Barenghi",
    "year": 1998,
    "table": "Table 4.2",
    "doi": "10.1063/1.556028",
    "pressure_condition": "Saturated vapor pressure (SVP)",
    "temperature_scale": "ITS-90",
    "interpolation": "Original cubic spline evaluation routine",
}


KNOTS = (
    0.0,
    0.5517426,
    0.5517426,
    0.5517426,
    0.5517426,
    0.6419700,
    0.8062300,
    0.9297000,
    1.069640,
    1.285500,
    1.720200,
    1.940430,
    2.068850,
    2.126220,
    2.153079,
    2.164207,
    2.169182,
    2.170551,
    2.174832,
    2.175738,
    2.176319,
    2.176600,
    2.176735,
    2.176780,
    2.176787,
    2.176797,
    2.176800,
    2.176800,
    2.176800,
    2.176800,
    2.176800,
)


COEFFICIENTS = (
    0.0,
    105.00000,
    92.87425,
    49.73642,
    27.12778,
    19.31258,
    17.95336,
    19.23863,
    21.15625,
    19.21708,
    15.75245,
    11.92157,
    8.953388,
    6.771458,
    5.506380,
    4.456879,
    3.840343,
    2.542421,
    1.957438,
    1.427086,
    1.001273,
    0.06743104,
    0.04565972,
    0.03519492,
    0.02088277,
    0.01059874,
    0.0,
)


_NUMBER_OF_KNOTS = len(KNOTS) - 1

_MIN_TEMPERATURE_K = KNOTS[4]
_MAX_TEMPERATURE_K = KNOTS[_NUMBER_OF_KNOTS - 3]


def _evaluate_spline(temperature: float) -> float:
    """
    Evaluate the original Donnelly-Barenghi spline.

    This is a Python translation of the HP BASIC/C
    evaluation algorithm, using one-based indexing.
    """

    j1 = 0
    j = _NUMBER_OF_KNOTS - 7

    # Locate the active spline interval.
    while j - j1 > 1:
        middle = (j1 + j) // 2

        if temperature >= KNOTS[middle + 4]:
            j1 = middle
        else:
            j = middle

    k1 = KNOTS[j + 1]
    k2 = KNOTS[j + 2]
    k3 = KNOTS[j + 3]
    k4 = KNOTS[j + 4]
    k5 = KNOTS[j + 5]
    k6 = KNOTS[j + 6]

    e2 = temperature - k2
    e3 = temperature - k3
    e4 = k4 - temperature
    e5 = k5 - temperature

    c11 = (
        (temperature - k1) * COEFFICIENTS[j + 1]
        + e4 * COEFFICIENTS[j]
    ) / (k4 - k1)

    c21 = (
        e2 * COEFFICIENTS[j + 2]
        + e5 * COEFFICIENTS[j + 1]
    ) / (k5 - k2)

    c31 = (
        e3 * COEFFICIENTS[j + 3]
        + (k6 - temperature) * COEFFICIENTS[j + 2]
    ) / (k6 - k3)

    c12 = (
        e2 * c21 + e4 * c11
    ) / (k4 - k2)

    c22 = (
        e3 * c31 + e5 * c21
    ) / (k5 - k3)

    return float(
        (e3 * c22 + e4 * c12) / (k4 - k3)
    )


def second_sound_velocity_svp_spline(
    temperature_K: float,
) -> float:
    """
    Return the second-sound velocity at SVP using
    the original Donnelly-Barenghi spline coefficients.

    Temperature is expressed in kelvin (ITS-90).
    Velocity is returned in m/s.

    No extrapolation is performed.
    """

    temperature = float(temperature_K)

    if not isfinite(temperature):
        raise ValueError("Temperature must be finite.")

    if not (
        _MIN_TEMPERATURE_K
        <= temperature
        <= _MAX_TEMPERATURE_K
    ):
        raise ValueError(
            f"Temperature must be between "
            f"{_MIN_TEMPERATURE_K} K and "
            f"{_MAX_TEMPERATURE_K} K."
        )

    # The published spline evaluator uses a strict
    # upper bound. The lambda endpoint is supplied
    # explicitly by the recommended reference table.
    if temperature == _MAX_TEMPERATURE_K:
        return 0.0

    return _evaluate_spline(temperature)
