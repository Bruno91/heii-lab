
import pytest

from heii_lab.properties import second_sound_velocity_svp


def test_second_sound_reference_value():
    assert second_sound_velocity_svp(1.0) == pytest.approx(
        18.93
    )


def test_second_sound_interpolates_between_points():
    velocity = second_sound_velocity_svp(1.025)

    assert velocity == pytest.approx(18.71)


def test_second_sound_at_lambda_transition():
    assert second_sound_velocity_svp(2.1768) == pytest.approx(
        0.0
    )


def test_second_sound_rejects_temperature_below_range():
    with pytest.raises(ValueError):
        second_sound_velocity_svp(0.5)


def test_second_sound_rejects_temperature_above_range():
    with pytest.raises(ValueError):
        second_sound_velocity_svp(2.2)


def test_second_sound_rejects_non_finite_temperature():
    with pytest.raises(ValueError):
        second_sound_velocity_svp(float("nan"))

def test_second_sound_reference_value_at_1_2K():
    assert second_sound_velocity_svp(1.2) == pytest.approx(
        18.51
    )