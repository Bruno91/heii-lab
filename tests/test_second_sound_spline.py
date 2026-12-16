
import pytest

from heii_lab.properties import (
    second_sound_velocity_svp_spline,
)


def test_spline_reference_value_at_0_6K():
    assert second_sound_velocity_svp_spline(0.6) == pytest.approx(
        83.85,
        abs=0.01,
    )


def test_spline_reference_value_at_1K():
    assert second_sound_velocity_svp_spline(1.0) == pytest.approx(
        18.93,
        abs=0.01,
    )


def test_spline_reference_value_at_1_2K():
    assert second_sound_velocity_svp_spline(1.2) == pytest.approx(
        18.51,
        abs=0.01,
    )


def test_spline_reference_value_at_2_15K():
    assert second_sound_velocity_svp_spline(2.15) == pytest.approx(
        8.492,
        abs=0.001,
    )


def test_spline_reference_value_near_lambda_transition():
    assert second_sound_velocity_svp_spline(2.1760) == pytest.approx(
        2.164,
        abs=0.002,
    )


def test_spline_reference_value_at_2_1761K():
    assert second_sound_velocity_svp_spline(2.1761) == pytest.approx(
        2.055,
        abs=0.002,
    )


def test_spline_at_lambda_transition():
    assert second_sound_velocity_svp_spline(2.1768) == 0.0


def test_spline_rejects_temperature_below_range():
    with pytest.raises(ValueError):
        second_sound_velocity_svp_spline(0.5)


def test_spline_rejects_temperature_above_range():
    with pytest.raises(ValueError):
        second_sound_velocity_svp_spline(2.2)


def test_spline_rejects_non_finite_temperature():
    with pytest.raises(ValueError):
        second_sound_velocity_svp_spline(float("nan"))


def test_spline_rejects_infinite_temperature():
    with pytest.raises(ValueError):
        second_sound_velocity_svp_spline(float("inf"))
