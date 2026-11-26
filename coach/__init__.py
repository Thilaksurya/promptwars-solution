"""Health and Fitness Coach core package."""

from coach.metrics import calculate_bmi, calculate_bmr, calculate_daily_calories
from coach.planner import generate_diet_plan, generate_workout_plan
from coach.validation import ValidationError, validate_user_input

__all__ = [
    "ValidationError",
    "validate_user_input",
    "calculate_bmi",
    "calculate_bmr",
    "calculate_daily_calories",
    "generate_workout_plan",
    "generate_diet_plan",
]
