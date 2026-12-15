
from __future__ import annotations

import numpy as np


# Reference:
# Donnelly, R. J., & Barenghi, C. F. (1998).
# The Observed Properties of Liquid Helium
# at the Saturated Vapor Pressure.
# Journal of Physical and Chemical Reference Data, 27, 1217-1274.
# Table 4.3.
#
# DOI: https://doi.org/10.1063/1.556028

REFERENCE = {
    "authors": "Donnelly and Barenghi",
    "year": 1998,
    "table": "Table 4.3",
    "doi": "10.1063/1.556028",
    "pressure_condition": "Saturated vapor pressure (SVP)",
    "temperature_scale": "ITS-90",
    "interpolation": "Linear",
}

TEMPERATURE_K = np.array(
    [
        0.6000, 0.6500, 0.7000, 0.7500,
        0.8000, 0.8500, 0.9000, 0.9500,
        1.0000, 1.0500, 1.1000, 1.1500,
        1.2000, 1.2500, 1.3000, 1.3500,
        1.4000, 1.4500, 1.5000, 1.5500,
        1.6000, 1.6500, 1.7000, 1.7500,
        1.8000, 1.8500, 1.9000, 1.9500,
        2.0000, 2.0500, 2.1000, 2.1500,
        2.1760, 2.1761, 2.1762, 2.1763,
        2.1764, 2.1765, 2.1766, 2.1767,
        2.1768,
    ],
    dtype=np.float64,
)

SECOND_SOUND_M_S = np.array(
    [
        83.85, 62.73, 47.07, 36.35,
        29.28, 24.61, 21.66, 19.90,
        18.93, 18.49, 18.35, 18.37,
        18.51, 18.74, 19.00, 19.28,
        19.56, 19.81, 20.03, 20.21,
        20.33, 20.37, 20.33, 20.18,
        19.90, 19.46, 18.83, 17.96,
        16.78, 15.11, 12.69, 8.492,
        2.164, 2.055, 1.937, 1.806,
        1.660, 1.489, 1.275, 0.9809,
        0.0,
    ],
    dtype=np.float64,
)


def second_sound_velocity_svp(
    temperature_K: float,
) -> float:
    """
    Return the recommended second-sound velocity
    at saturated vapor pressure.

    Linear interpolation is used between reference
    table points.

    The function does not extrapolate outside the
    published temperature range.
    """

    temperature = float(temperature_K)

    if not np.isfinite(temperature):
        raise ValueError("Temperature must be finite.")

    if not TEMPERATURE_K[0] <= temperature <= TEMPERATURE_K[-1]:
        raise ValueError(
            f"Temperature must be between "
            f"{TEMPERATURE_K[0]} K and "
            f"{TEMPERATURE_K[-1]} K."
        )

    return float(
        np.interp(
            temperature,
            TEMPERATURE_K,
            SECOND_SOUND_M_S,
        )
    )
