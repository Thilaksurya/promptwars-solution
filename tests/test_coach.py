"""Unit and API integration tests for the Health and Fitness Coach app."""

import pytest

from app import create_app
from coach.metrics import calculate_bmi, calculate_bmr, calculate_daily_calories
from coach.planner import generate_diet_plan, generate_workout_plan
from coach.validation import ValidationError, validate_user_input


def test_calculate_bmi_categories():
    normal = calculate_bmi(70.0, 175.0)
    assert normal["value"] == 22.9
    assert normal["category"] == "Normal weight"
    assert normal["status"] == "normal"

    underweight = calculate_bmi(48.0, 175.0)
    assert underweight["category"] == "Underweight"

    overweight = calculate_bmi(82.0, 175.0)
    assert overweight["category"] == "Overweight"

    obese = calculate_bmi(105.0, 175.0)
    assert obese["category"] == "Obesity"


def test_calculate_bmr_and_daily_calories_with_floor():
    bmr_male = calculate_bmr(age=30, weight_kg=75.0, height_cm=178.0, gender="male")
    bmr_female = calculate_bmr(age=30, weight_kg=60.0, height_cm=165.0, gender="female")
    assert bmr_male > bmr_female

    # Very light female with lose_weight should trigger the 1200 kcal floor
    low_cal = calculate_daily_calories(
        bmr=1150,
        activity_level="sedentary",
        goal="lose_weight",
        gender="female",
    )
    assert low_cal["target_calories"] == 1200
    assert low_cal["floor_applied"] is True
    assert low_cal["macros"]["protein_g"] > 0


def test_validate_user_input_success_and_errors():
    valid = validate_user_input(
        {
            "age": "28",
            "weight_kg": "72.5",
            "height_cm": "175",
            "gender": "male",
            "goal": "gain_muscle",
            "activity_level": "moderate",
            "diet_preference": "veg",
            "workout_time": "45",
        }
    )
    assert valid.age == 28
    assert valid.weight_kg == 72.5
    assert valid.diet_preference == "veg"

    with pytest.raises(ValidationError) as exc_info:
        validate_user_input(
            {
                "age": 8,
                "weight_kg": 10,
                "height_cm": 300,
                "gender": "invalid",
                "goal": "",
                "activity_level": "moderate",
                "diet_preference": "veg",
                "workout_time": 5,
            }
        )
    errors = exc_info.value.errors
    assert "age" in errors
    assert "weight_kg" in errors
    assert "height_cm" in errors
    assert "gender" in errors
    assert "goal" in errors
    assert "workout_time" in errors


def test_workout_and_diet_plan_generation():
    workout = generate_workout_plan(
        goal="stay_fit",
        activity_level="light",
        workout_time=30,
        bmi_status="normal",
        age=45,
    )
    assert len(workout["weekly_schedule"]) == 7
    assert workout["session_structure"]["warmup_min"] > 0
    assert "rationale" in workout and "recovery" in workout["rationale"]

    diet = generate_diet_plan(
        diet_preference="non_veg",
        goal="lose_weight",
        target_calories=1800,
        macros={"protein_g": 158, "carbs_g": 158, "fat_g": 60},
    )
    assert diet["preference_label"] == "Non-Vegetarian"
    assert len(diet["meals"]) == 5
    assert "rationale" in diet and "1800" in diet["rationale"]


def test_flask_endpoints():
    app = create_app()
    client = app.test_client()

    health_res = client.get("/health")
    assert health_res.status_code == 200
    assert health_res.get_json() == {"status": "ok"}

    page_res = client.get("/")
    assert page_res.status_code == 200
    assert b"VitalCoach" in page_res.data

    bad_res = client.post("/api/plan", json={"age": 5})
    assert bad_res.status_code == 400
    assert "field_errors" in bad_res.get_json()

    good_res = client.post(
        "/api/plan",
        json={
            "age": 29,
            "weight_kg": 68,
            "height_cm": 170,
            "gender": "female",
            "goal": "stay_fit",
            "activity_level": "moderate",
            "diet_preference": "veg",
            "workout_time": 40,
        },
    )
    assert good_res.status_code == 200
    data = good_res.get_json()
    assert "bmi" in data
    assert "calories" in data
    assert "workout_plan" in data
    assert "diet_plan" in data
