"""Input validation and sanitization for the Health and Fitness Coach."""

from dataclasses import dataclass
from typing import Any, Dict

VALID_GENDERS = {"male", "female", "other"}
VALID_GOALS = {"lose_weight", "gain_muscle", "stay_fit"}
VALID_ACTIVITY_LEVELS = {
    "sedentary",
    "light",
    "moderate",
    "active",
    "very_active",
}
VALID_DIET_PREFERENCES = {"veg", "non_veg"}

# Sensible physiological and scheduling bounds
AGE_MIN, AGE_MAX = 13, 100
WEIGHT_MIN_KG, WEIGHT_MAX_KG = 25.0, 300.0
HEIGHT_MIN_CM, HEIGHT_MAX_CM = 100.0, 250.0
WORKOUT_TIME_MIN, WORKOUT_TIME_MAX = 15, 180


class ValidationError(ValueError):
    """Raised when one or more user input fields fail validation."""

    def __init__(self, errors: Dict[str, str]):
        super().__init__("Invalid input provided.")
        self.errors = errors


@dataclass(frozen=True)
class UserProfile:
    """Validated user profile used to compute metrics and personalized plans."""

    age: int
    weight_kg: float
    height_cm: float
    gender: str
    goal: str
    activity_level: str
    diet_preference: str
    workout_time: int


def _parse_int(value: Any, field_name: str, min_val: int, max_val: int, unit: str) -> int:
    """Parse an integer field within inclusive bounds."""
    if value is None or str(value).strip() == "":
        raise ValueError(f"{field_name} is required.")
    try:
        parsed = int(float(str(value).strip()))
        # Reject non-integer floats like 25.5 for integer fields
        if float(str(value).strip()) != parsed:
            raise ValueError(f"{field_name} must be a whole number.")
    except (TypeError, ValueError):
        raise ValueError(f"{field_name} must be a whole number.")
    if parsed < min_val or parsed > max_val:
        raise ValueError(f"{field_name} must be between {min_val} and {max_val}{unit}.")
    return parsed


def _parse_float(value: Any, field_name: str, min_val: float, max_val: float, unit: str) -> float:
    """Parse a numeric field within inclusive bounds."""
    if value is None or str(value).strip() == "":
        raise ValueError(f"{field_name} is required.")
    try:
        parsed = float(str(value).strip())
    except (TypeError, ValueError):
        raise ValueError(f"{field_name} must be a valid number.")
    if parsed < min_val or parsed > max_val:
        raise ValueError(f"{field_name} must be between {min_val:g} and {max_val:g}{unit}.")
    return round(parsed, 1)


def _parse_choice(value: Any, field_name: str, valid_choices: set) -> str:
    """Parse and normalize a string enum choice."""
    if value is None or str(value).strip() == "":
        raise ValueError(f"Please select a {field_name.lower()}.")
    normalized = str(value).strip().lower()
    if normalized not in valid_choices:
        allowed = ", ".join(sorted(valid_choices))
        raise ValueError(f"Invalid {field_name.lower()}. Choose one of: {allowed}.")
    return normalized


def validate_user_input(payload: Any) -> UserProfile:
    """Validate raw request JSON and return a typed UserProfile.

    Collects all field-level errors before raising ValidationError so the
    frontend can highlight every invalid field in a single pass.
    """
    if not isinstance(payload, dict):
        raise ValidationError({"form": "Request body must be a JSON object."})

    errors: Dict[str, str] = {}
    parsed: Dict[str, Any] = {}

    int_specs = [
        ("age", "Age", AGE_MIN, AGE_MAX, " years"),
        ("workout_time", "Available workout time", WORKOUT_TIME_MIN, WORKOUT_TIME_MAX, " minutes"),
    ]
    for key, label, lo, hi, unit in int_specs:
        try:
            parsed[key] = _parse_int(payload.get(key), label, lo, hi, unit)
        except ValueError as exc:
            errors[key] = str(exc)

    float_specs = [
        ("weight_kg", "Weight", WEIGHT_MIN_KG, WEIGHT_MAX_KG, " kg"),
        ("height_cm", "Height", HEIGHT_MIN_CM, HEIGHT_MAX_CM, " cm"),
    ]
    for key, label, lo, hi, unit in float_specs:
        try:
            parsed[key] = _parse_float(payload.get(key), label, lo, hi, unit)
        except ValueError as exc:
            errors[key] = str(exc)

    choice_specs = [
        ("gender", "Gender", VALID_GENDERS),
        ("goal", "Fitness goal", VALID_GOALS),
        ("activity_level", "Activity level", VALID_ACTIVITY_LEVELS),
        ("diet_preference", "Diet preference", VALID_DIET_PREFERENCES),
    ]
    for key, label, allowed in choice_specs:
        try:
            parsed[key] = _parse_choice(payload.get(key), label, allowed)
        except ValueError as exc:
            errors[key] = str(exc)

    if errors:
        raise ValidationError(errors)

    return UserProfile(**parsed)
