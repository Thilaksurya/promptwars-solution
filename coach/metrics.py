"""Health and nutrition calculations (BMI, BMR, TDEE, and macronutrients)."""

from typing import Any, Dict

ACTIVITY_MULTIPLIERS: Dict[str, float] = {
    "sedentary": 1.2,
    "light": 1.375,
    "moderate": 1.55,
    "active": 1.725,
    "very_active": 1.9,
}

# Daily calorie adjustments relative to TDEE
GOAL_CALORIE_ADJUSTMENTS: Dict[str, int] = {
    "lose_weight": -450,
    "stay_fit": 0,
    "gain_muscle": 350,
}

# Safe minimum daily calorie floors to avoid overly aggressive deficits
MIN_CALORIE_FLOORS: Dict[str, int] = {
    "female": 1200,
    "other": 1350,
    "male": 1500,
}

# Macro calorie splits (protein, carbs, fat) summing to 1.0
GOAL_MACRO_RATIOS: Dict[str, Dict[str, float]] = {
    "lose_weight": {"protein": 0.35, "carbs": 0.35, "fat": 0.30},
    "gain_muscle": {"protein": 0.30, "carbs": 0.45, "fat": 0.25},
    "stay_fit": {"protein": 0.25, "carbs": 0.45, "fat": 0.30},
}


def calculate_bmi(weight_kg: float, height_cm: float) -> Dict[str, Any]:
    """Calculate Body Mass Index, classification, and healthy weight range."""
    height_m = height_cm / 100.0
    bmi = round(weight_kg / (height_m ** 2), 1)

    if bmi < 18.5:
        category = "Underweight"
        status = "below_normal"
    elif bmi < 25.0:
        category = "Normal weight"
        status = "normal"
    elif bmi < 30.0:
        category = "Overweight"
        status = "above_normal"
    else:
        category = "Obesity"
        status = "high"

    healthy_min_kg = round(18.5 * (height_m ** 2), 1)
    healthy_max_kg = round(24.9 * (height_m ** 2), 1)

    rationale_map = {
        "below_normal": (
            f"At {bmi} BMI ({category}), prioritizing nutrient-dense calories and "
            "strength work helps build healthy lean mass safely."
        ),
        "normal": (
            f"At {bmi} BMI ({category}), you are within the standard healthy range "
            f"({healthy_min_kg}-{healthy_max_kg} kg), giving flexibility for your goal."
        ),
        "above_normal": (
            f"At {bmi} BMI ({category}), pairing sustainable calorie control with "
            "progressive resistance and cardio supports steady body-composition progress."
        ),
        "high": (
            f"At {bmi} BMI ({category}), we emphasize joint-friendly movement and "
            "a gradual, sustainable calorie deficit."
        ),
    }

    return {
        "value": bmi,
        "category": category,
        "status": status,
        "healthy_weight_range_kg": {
            "min": healthy_min_kg,
            "max": healthy_max_kg,
        },
        "rationale": rationale_map[status],
    }


def calculate_bmr(age: int, weight_kg: float, height_cm: float, gender: str) -> int:
    """Calculate Basal Metabolic Rate using the Mifflin-St Jeor equation.

    For 'other', uses the midpoint (-78) between the male (+5) and female (-161) constants.
    """
    base = (10.0 * weight_kg) + (6.25 * height_cm) - (5.0 * age)
    if gender == "male":
        offset = 5.0
    elif gender == "female":
        offset = -161.0
    else:
        offset = -78.0
    return round(base + offset)


def calculate_daily_calories(
    bmr: int,
    activity_level: str,
    goal: str,
    gender: str,
) -> Dict[str, Any]:
    """Compute maintenance calories (TDEE), goal-adjusted target calories, and macros."""
    multiplier = ACTIVITY_MULTIPLIERS[activity_level]
    tdee = round(bmr * multiplier)

    adjustment = GOAL_CALORIE_ADJUSTMENTS[goal]
    raw_target = tdee + adjustment
    floor = MIN_CALORIE_FLOORS.get(gender, 1350)

    floor_applied = False
    if goal == "lose_weight" and raw_target < floor:
        target_calories = floor
        floor_applied = True
    else:
        target_calories = max(raw_target, floor)

    ratios = GOAL_MACRO_RATIOS[goal]
    # 4 kcal/g for protein & carbs, 9 kcal/g for fat
    protein_g = round((target_calories * ratios["protein"]) / 4.0)
    carbs_g = round((target_calories * ratios["carbs"]) / 4.0)
    fat_g = round((target_calories * ratios["fat"]) / 9.0)

    activity_label = activity_level.replace("_", " ")
    if goal == "lose_weight":
        goal_note = (
            f"a safe {floor} kcal minimum floor was applied to protect energy and nutrition"
            if floor_applied
            else "a moderate 450 kcal deficit supports steady fat loss while preserving muscle (35% protein)"
        )
    elif goal == "gain_muscle":
        goal_note = "a 350 kcal surplus with 30% protein and 45% carbs fuels hypertrophy and recovery"
    else:
        goal_note = "maintenance calories with balanced macros (25% protein, 45% carbs, 30% fat) sustain energy"

    rationale = (
        f"Your {bmr} kcal BMR scaled by your {activity_label} lifestyle gives {tdee} kcal maintenance; "
        f"{goal_note}."
    )

    return {
        "bmr": bmr,
        "tdee": tdee,
        "target_calories": target_calories,
        "calorie_adjustment": target_calories - tdee,
        "floor_applied": floor_applied,
        "rationale": rationale,
        "macros": {
            "protein_g": protein_g,
            "carbs_g": carbs_g,
            "fat_g": fat_g,
            "protein_pct": round(ratios["protein"] * 100),
            "carbs_pct": round(ratios["carbs"] * 100),
            "fat_pct": round(ratios["fat"] * 100),
        },
    }
