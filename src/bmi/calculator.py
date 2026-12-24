"""Body Mass Index (BMI) calculation and classification.

BMI is calculated as ``weight (kg) / height (m) ** 2``.
Categories follow the WHO classification for adults.
"""

from __future__ import annotations

import argparse


def calculate_bmi(weight_kg: float, height_m: float) -> float:
    """Return the BMI for a weight in kilograms and a height in meters.

    Args:
        weight_kg: Body weight in kilograms. Must be positive.
        height_m: Body height in meters. Must be positive.

    Returns:
        The BMI value.

    Raises:
        ValueError: If ``weight_kg`` or ``height_m`` is not positive.
    """
    if weight_kg <= 0:
        raise ValueError("weight must be positive")
    if height_m <= 0:
        raise ValueError("height must be positive")
    return weight_kg / (height_m**2)


def classify_bmi(bmi: float) -> str:
    """Return the WHO category name for a BMI value.

    Args:
        bmi: A BMI value, as returned by :func:`calculate_bmi`.

    Returns:
        One of ``"Underweight"``, ``"Normal weight"``, ``"Overweight"``,
        ``"Obesity class I"``, ``"Obesity class II"`` or ``"Obesity class III"``.
    """
    if bmi < 18.5:
        return "Underweight"
    if bmi < 25.0:
        return "Normal weight"
    if bmi < 30.0:
        return "Overweight"
    if bmi < 35.0:
        return "Obesity class I"
    if bmi < 40.0:
        return "Obesity class II"
    return "Obesity class III"


def main(argv: list[str] | None = None) -> int:
    """Run the command-line interface.

    Example:
        ``python -m bmi.calculator 70 1.75`` prints ``BMI: 22.9 (Normal weight)``.
    """
    parser = argparse.ArgumentParser(description="Calculate BMI and its WHO category.")
    parser.add_argument("weight", type=float, help="body weight in kilograms")
    parser.add_argument("height", type=float, help="body height in meters")
    args = parser.parse_args(argv)

    try:
        bmi = calculate_bmi(args.weight, args.height)
    except ValueError as error:
        parser.error(str(error))

    print(f"BMI: {bmi:.1f} ({classify_bmi(bmi)})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
