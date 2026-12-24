import pytest

from bmi.calculator import calculate_bmi, classify_bmi, main


def test_calculate_bmi_returns_expected_value():
    assert calculate_bmi(70, 1.75) == pytest.approx(22.857, abs=1e-3)


@pytest.mark.parametrize(
    "weight_kg, height_m",
    [(0, 1.7), (-1, 1.7), (70, 0), (70, -1)],
)
def test_calculate_bmi_rejects_non_positive_values(weight_kg, height_m):
    with pytest.raises(ValueError):
        calculate_bmi(weight_kg, height_m)


@pytest.mark.parametrize(
    "bmi, expected",
    [
        (17.0, "Underweight"),
        (18.5, "Normal weight"),
        (24.9, "Normal weight"),
        (25.0, "Overweight"),
        (29.9, "Overweight"),
        (30.0, "Obesity class I"),
        (35.0, "Obesity class II"),
        (40.0, "Obesity class III"),
    ],
)
def test_classify_bmi_uses_who_boundaries(bmi, expected):
    assert classify_bmi(bmi) == expected


def test_main_prints_bmi_and_category(capsys):
    assert main(["70", "1.75"]) == 0
    assert capsys.readouterr().out == "BMI: 22.9 (Normal weight)\n"


def test_main_exits_on_invalid_input(capsys):
    with pytest.raises(SystemExit):
        main(["0", "1.75"])
