"""Personalized workout and diet plan generators."""

from typing import Any, Dict, List


def _determine_intensity(activity_level: str, bmi_status: str, age: int = 30) -> str:
    """Select an appropriate starting intensity based on activity, BMI, and age."""
    if activity_level in {"sedentary", "light"} or bmi_status == "high" or age >= 50:
        return "Low-to-Moderate (Joint-Friendly)"
    if activity_level == "moderate" or age >= 40:
        return "Moderate"
    return "Moderate-to-High"


def _time_bucket(workout_time: int) -> str:
    """Group available workout duration into short, medium, or extended sessions."""
    if workout_time < 30:
        return "short"
    if workout_time < 55:
        return "medium"
    return "extended"


def generate_workout_plan(
    goal: str,
    activity_level: str,
    workout_time: int,
    bmi_status: str,
    age: int = 30,
) -> Dict[str, Any]:
    """Generate a 7-day personalized workout schedule."""
    intensity = _determine_intensity(activity_level, bmi_status, age=age)
    bucket = _time_bucket(workout_time)

    warmup_mins = 5 if bucket == "short" else 7
    cooldown_mins = 3 if bucket == "short" else 5
    main_mins = max(7, workout_time - warmup_mins - cooldown_mins)

    # Adjust sets/reps label by session length and goal
    if bucket == "short":
        strength_scheme = "3 rounds, 40s work / 20s rest"
        hypertrophy_scheme = "3 sets x 10-12 reps (60s rest)"
    elif bucket == "medium":
        strength_scheme = "3-4 sets x 12-15 reps (45-60s rest)"
        hypertrophy_scheme = "4 sets x 8-12 reps (75s rest)"
    else:
        strength_scheme = "4 sets x 12-15 reps + 15 min finisher"
        hypertrophy_scheme = "4-5 sets x 8-12 reps (90s rest)"

    if goal == "lose_weight":
        summary = (
            f"Fat-loss focused {workout_time}-minute sessions blending metabolic "
            f"resistance circuits and cardio intervals at {intensity.lower()} intensity."
        )
        schedule: List[Dict[str, Any]] = [
            {
                "day": "Monday",
                "focus": "Full-Body Metabolic Circuit",
                "duration_min": workout_time,
                "exercises": [
                    f"Goblet Squats or Bodyweight Squats ({strength_scheme})",
                    f"Incline Push-ups or Standard Push-ups ({strength_scheme})",
                    f"Dumbbell or Resistance-Band Rows ({strength_scheme})",
                    f"Mountain Climbers or Marching High Knees ({main_mins // 4} min)",
                ],
            },
            {
                "day": "Tuesday",
                "focus": "Steady-State Cardio & Core",
                "duration_min": workout_time,
                "exercises": [
                    f"Brisk Walking, Cycling, or Elliptical ({main_mins - 8} min)",
                    "Plank Hold (3 x 30-45s)",
                    "Dead Bugs (3 x 10 each side)",
                ],
            },
            {
                "day": "Wednesday",
                "focus": "Lower Body & Glutes",
                "duration_min": workout_time,
                "exercises": [
                    f"Reverse Lunges or Step-Ups ({strength_scheme})",
                    f"Glute Bridges or Hip Thrusts ({strength_scheme})",
                    f"Romanian Deadlifts (Dumbbells) ({strength_scheme})",
                    "Calf Raises (3 x 15 reps)",
                ],
            },
            {
                "day": "Thursday",
                "focus": "Active Recovery & Mobility",
                "duration_min": min(30, workout_time),
                "exercises": [
                    "Easy Walk or Gentle Cycling (15-20 min)",
                    "Hip Flexor, Hamstring & Thoracic Mobility Flow (10 min)",
                ],
            },
            {
                "day": "Friday",
                "focus": "Upper Body & Intervals",
                "duration_min": workout_time,
                "exercises": [
                    f"Overhead Dumbbell Press ({strength_scheme})",
                    f"Bent-Over Rows ({strength_scheme})",
                    f"Chest Press or Push-ups ({strength_scheme})",
                    f"Interval Finishers: 30s fast / 30s easy ({max(5, main_mins // 4)} min)",
                ],
            },
            {
                "day": "Saturday",
                "focus": "Cardio Endurance Session",
                "duration_min": workout_time,
                "exercises": [
                    f"Brisk Outdoor Walk, Jog, Swim, or Bike ({main_mins} min)",
                    "Light Core: Bird-Dogs (3 x 10 each side)",
                ],
            },
            {
                "day": "Sunday",
                "focus": "Rest & Recovery",
                "duration_min": 0,
                "exercises": [
                    "Full rest day to support recovery, sleep, and muscle repair.",
                ],
            },
        ]
    elif goal == "gain_muscle":
        summary = (
            f"Hypertrophy-focused {workout_time}-minute sessions emphasizing progressive "
            f"overload across major muscle groups at {intensity.lower()} intensity."
        )
        schedule = [
            {
                "day": "Monday",
                "focus": "Upper Body Push (Chest, Shoulders, Triceps)",
                "duration_min": workout_time,
                "exercises": [
                    f"Dumbbell or Barbell Bench Press ({hypertrophy_scheme})",
                    f"Seated Overhead Shoulder Press ({hypertrophy_scheme})",
                    f"Incline Dumbbell Press or Push-ups ({hypertrophy_scheme})",
                    "Tricep Dips or Overhead Extensions (3 x 12 reps)",
                ],
            },
            {
                "day": "Tuesday",
                "focus": "Lower Body (Quads, Hamstrings, Glutes)",
                "duration_min": workout_time,
                "exercises": [
                    f"Goblet or Barbell Squats ({hypertrophy_scheme})",
                    f"Romanian Deadlifts ({hypertrophy_scheme})",
                    f"Walking Lunges or Split Squats ({hypertrophy_scheme})",
                    "Standing Calf Raises (3 x 15 reps)",
                ],
            },
            {
                "day": "Wednesday",
                "focus": "Active Recovery & Mobility",
                "duration_min": min(25, workout_time),
                "exercises": [
                    "Light Walk (15 min)",
                    "Shoulder & Hip Mobility Stretching (10 min)",
                ],
            },
            {
                "day": "Thursday",
                "focus": "Upper Body Pull (Back, Biceps, Rear Delts)",
                "duration_min": workout_time,
                "exercises": [
                    f"Lat Pulldowns or Assisted Pull-ups ({hypertrophy_scheme})",
                    f"One-Arm Dumbbell Rows ({hypertrophy_scheme})",
                    "Face Pulls or Rear Delt Flyes (3 x 12-15 reps)",
                    "Dumbbell Bicep Curls (3 x 10-12 reps)",
                ],
            },
            {
                "day": "Friday",
                "focus": "Full-Body Strength & Core",
                "duration_min": workout_time,
                "exercises": [
                    f"Trap-Bar or Dumbbell Deadlifts ({hypertrophy_scheme})",
                    f"Incline Chest Press ({hypertrophy_scheme})",
                    f"Bulgarian Split Squats ({hypertrophy_scheme})",
                    "Hanging Knee Raises or Plank (3 x 30-45s)",
                ],
            },
            {
                "day": "Saturday",
                "focus": "Weak-Point Accessories & Light Cardio",
                "duration_min": workout_time,
                "exercises": [
                    "Lateral Raises (3 x 12-15 reps)",
                    "Hammer Curls & Tricep Pushdowns (3 x 12 reps)",
                    f"Low-Intensity Incline Walk or Cycle ({max(10, main_mins // 3)} min)",
                ],
            },
            {
                "day": "Sunday",
                "focus": "Rest & Recovery",
                "duration_min": 0,
                "exercises": [
                    "Full rest day — prioritize 7-9 hours of sleep and protein intake.",
                ],
            },
        ]
    else:
        summary = (
            f"Balanced {workout_time}-minute fitness plan combining functional strength, "
            f"cardiovascular health, and mobility at {intensity.lower()} intensity."
        )
        schedule = [
            {
                "day": "Monday",
                "focus": "Full-Body Functional Strength",
                "duration_min": workout_time,
                "exercises": [
                    f"Squats ({strength_scheme})",
                    f"Push-ups or Chest Press ({strength_scheme})",
                    f"Dumbbell Rows ({strength_scheme})",
                    "Plank Hold (3 x 30-45s)",
                ],
            },
            {
                "day": "Tuesday",
                "focus": "Cardio & Endurance",
                "duration_min": workout_time,
                "exercises": [
                    f"Jogging, Brisk Walking, Cycling, or Swimming ({main_mins} min)",
                ],
            },
            {
                "day": "Wednesday",
                "focus": "Mobility, Core & Balance",
                "duration_min": workout_time,
                "exercises": [
                    "Yoga / Dynamic Stretching Flow (15 min)",
                    "Glute Bridges (3 x 15 reps)",
                    "Bird-Dogs & Side Planks (3 rounds)",
                ],
            },
            {
                "day": "Thursday",
                "focus": "Upper Body & Core",
                "duration_min": workout_time,
                "exercises": [
                    f"Overhead Press ({strength_scheme})",
                    f"Lat Pulldowns or Band Pull-Aparts ({strength_scheme})",
                    "Dead Bugs (3 x 10 each side)",
                ],
            },
            {
                "day": "Friday",
                "focus": "Lower Body & Conditioning",
                "duration_min": workout_time,
                "exercises": [
                    f"Lunges or Step-Ups ({strength_scheme})",
                    f"Romanian Deadlifts ({strength_scheme})",
                    f"Brisk Walk or Cycling Finisher ({max(8, main_mins // 3)} min)",
                ],
            },
            {
                "day": "Saturday",
                "focus": "Recreational Activity",
                "duration_min": workout_time,
                "exercises": [
                    "Hiking, Sports, Dancing, or Recreational Cycling",
                ],
            },
            {
                "day": "Sunday",
                "focus": "Rest & Recovery",
                "duration_min": 0,
                "exercises": [
                    "Full rest day or gentle 15-minute stretch.",
                ],
            },
        ]

    activity_label = activity_level.replace("_", " ")
    goal_label = goal.replace("_", " ")
    age_note = " with extra recovery and joint-friendly pacing for your age" if age >= 40 else ""
    rationale = (
        f"Chosen for your {goal_label} goal, {activity_label} baseline, and "
        f"{workout_time}-minute daily window{age_note}—balancing {warmup_mins} min warm-up, "
        f"{main_mins} min focused work, and {cooldown_mins} min cool-down."
    )

    return {
        "summary": summary,
        "rationale": rationale,
        "intensity": intensity,
        "session_structure": {
            "warmup_min": warmup_mins,
            "main_workout_min": main_mins,
            "cooldown_min": cooldown_mins,
        },
        "weekly_schedule": schedule,
    }


def generate_diet_plan(
    diet_preference: str,
    goal: str,
    target_calories: int,
    macros: Dict[str, int],
) -> Dict[str, Any]:
    """Generate a structured daily meal plan tailored to diet preference and calorie target."""
    # Calorie distribution across 5 eating occasions
    meal_splits = {
        "Breakfast": 0.25,
        "Mid-Morning Snack": 0.10,
        "Lunch": 0.30,
        "Evening Snack": 0.10,
        "Dinner": 0.25,
    }

    if diet_preference == "veg":
        if goal == "lose_weight":
            meals_catalog = {
                "Breakfast": "Vegetable oats upma or moong dal chilla with mint chutney + 1 cup green tea",
                "Mid-Morning Snack": "1 medium apple or guava with 8-10 soaked almonds",
                "Lunch": "2 multigrain rotis (or 1 cup brown rice), 1 bowl thick dal, 100g grilled paneer/tofu, and cucumber-tomato salad",
                "Evening Snack": "Roasted makhana (fox nuts) or sprouted moong salad with lemon",
                "Dinner": "Stir-fried mixed vegetables with 120g tofu/paneer + 1 bowl clear vegetable soup",
            }
        elif goal == "gain_muscle":
            meals_catalog = {
                "Breakfast": "Oatmeal cooked in milk/soy milk with 1 tbsp peanut butter, 1 banana, chia seeds + 2 paneer-stuffed besan chillas",
                "Mid-Morning Snack": "Greek yogurt / hung curd (200g) with mixed berries and walnuts",
                "Lunch": "1.5 cups rice or 3 whole-wheat rotis, 1 bowl rajma/chole, 150g paneer bhurji, and side salad",
                "Evening Snack": "Banana-peanut butter smoothie with soy/dairy milk and roasted chickpeas",
                "Dinner": "2 rotis or quinoa bowl, 1 bowl dal tadka, 150g sautéed tofu/soya chunks, and steamed broccoli",
            }
        else:
            meals_catalog = {
                "Breakfast": "2 besan/oats chillas with curd or vegetable poha with peanuts",
                "Mid-Morning Snack": "1 seasonal fruit + a handful of mixed nuts and seeds",
                "Lunch": "2 whole-wheat rotis, 1 cup rice, 1 bowl dal, seasonal sabzi, and fresh salad",
                "Evening Snack": "Sprouts chaat or roasted chana with herbal tea",
                "Dinner": "Khichdi with vegetables or 2 rotis with palak paneer and salad",
            }
    else:  # non_veg
        if goal == "lose_weight":
            meals_catalog = {
                "Breakfast": "3-egg white + 1 whole egg vegetable omelette with 1 slice whole-grain toast",
                "Mid-Morning Snack": "1 medium apple or orange + 8-10 almonds",
                "Lunch": "150g grilled chicken breast or baked fish, 1 cup quinoa/brown rice, and large mixed greens salad",
                "Evening Snack": "150g low-fat Greek yogurt or 2 boiled egg whites with cucumber",
                "Dinner": "150g grilled fish or chicken stir-fry with bell peppers, broccoli, and zucchini",
            }
        elif goal == "gain_muscle":
            meals_catalog = {
                "Breakfast": "3 whole eggs scrambled with spinach, 2 slices whole-grain toast, and 1 banana with peanut butter",
                "Mid-Morning Snack": "Greek yogurt (200g) with honey, oats, and mixed nuts",
                "Lunch": "180g grilled chicken or lean beef/fish, 1.5 cups rice or 3 rotis, 1 bowl dal/lentils, and veggies",
                "Evening Snack": "2 boiled eggs + 1 fruit smoothie or whole-grain tuna/chicken wrap",
                "Dinner": "180g baked salmon or chicken breast, sweet potato or quinoa, and roasted vegetables",
            }
        else:
            meals_catalog = {
                "Breakfast": "2-egg vegetable omelette with 2 whole-wheat toasts and 1 fruit",
                "Mid-Morning Snack": "1 seasonal fruit + a small handful of almonds/walnuts",
                "Lunch": "150g grilled chicken/fish, 1 cup brown rice or 2 rotis, dal, and fresh salad",
                "Evening Snack": "Boiled egg chaat or yogurt with berries",
                "Dinner": "150g lean grilled fish/chicken with sautéed vegetables and 1 roti or soup",
            }

    meals = []
    for meal_name, ratio in meal_splits.items():
        meals.append(
            {
                "meal": meal_name,
                "approx_calories": round(target_calories * ratio),
                "suggestion": meals_catalog[meal_name],
            }
        )

    hydration_liters = 2.5 if target_calories < 2200 else 3.0
    pref_label = "Vegetarian" if diet_preference == "veg" else "Non-Vegetarian"
    goal_label = goal.replace("_", " ")
    rationale = (
        f"Structured around {pref_label.lower()} whole foods split into 5 balanced meals "
        f"to hit ~{target_calories} kcal/day and {macros['protein_g']}g protein for your {goal_label} goal."
    )

    return {
        "preference_label": pref_label,
        "daily_calories": target_calories,
        "rationale": rationale,
        "macros": macros,
        "hydration_target_liters": hydration_liters,
        "meals": meals,
        "tips": [
            f"Aim for ~{hydration_liters}L of water daily, spread evenly across the day.",
            f"Target ~{macros['protein_g']}g of protein daily to support your {goal.replace('_', ' ')} goal.",
            "Fill at least half your lunch and dinner plates with fibrous vegetables.",
        ],
    }
