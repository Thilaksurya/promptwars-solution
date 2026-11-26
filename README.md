# VitalCoach — Personal Health & Fitness Coach

VitalCoach is a smart, dynamic fitness assistant. It uses the user's age, weight, height, goal, and activity level to make logical decisions about calories, workouts, and meals. It is practical for real-world daily use, built with clean, maintainable code, and designed around the fitness coach persona.

## Hackathon Challenge Overview

- **Vertical:** Health and Fitness
- **Persona:** Personal Fitness Coach — supportive, practical, and safety-conscious guidance tailored to real-world constraints.
- **Problem:** People need personalized, safe BMI, calorie, workout, and diet guidance rather than generic templates that ignore individual body metrics, dietary preferences, and daily schedules.
- **Objective:** Deliver an accessible, modular Flask web app that turns user context into actionable calorie/macro targets, a 7-day workout schedule, and a 5-meal diet plan—with a clear, short explanation of *why* each recommendation was made.

## How the App Makes Dynamic Decisions

- **Age, Weight, Height & Gender:** Computes BMI (WHO categories + healthy weight range) and Basal Metabolic Rate (Mifflin-St Jeor), with a short explanation of what the BMI means for the user's plan.
- **Activity Level & Goal:** Scales BMR to TDEE (`1.2`–`1.9` multiplier), applies goal-based calorie adjustments (`-450` kcal with safe `1200`/`1350`/`1500` kcal floors for weight loss, `0` for stay fit, `+350` for muscle gain) and macro ratios, and explains the calorie/macro rationale.
- **Available Workout Time, Activity Level, Age & BMI:** Adapts the 7-day schedule into short (`<30 min`), medium (`30–54 min`), or extended (`55+ min`) sessions with warm-up/cool-down splits, joint-friendly pacing (when age ≥ 40, beginner, or higher BMI), and a workout rationale.
- **Diet Preference & Goal:** Generates a 5-meal daily plan (`veg` or `non_veg`) scaled to target calories with hydration tips and a meal-plan rationale.
- **Core Quality & Deployment:** Modular Flask backend (`app.py`, `coach/`), no external API keys, accessible high-contrast UI, client & server validation, unit/API tests (`tests/test_coach.py`), and a Cloud Run `Dockerfile` on port `8080`.

---

## Assumptions Made

- Deterministic local formulas and templates (no external AI/nutrition APIs).
- Metric units (`kg`, `cm`, `minutes/day`) with physiological bounds (`age 13–100`, `weight 25–300 kg`, `height 100–250 cm`, `workout 15–180 min`).
- Gender `other` uses the `-78` midpoint offset in Mifflin-St Jeor; estimates are informational and not medical advice.

---

## How to Run

### Locally
```bash
python -m venv .venv
.venv\Scripts\Activate.ps1   # Windows PowerShell (or: source .venv/bin/activate)
pip install -r requirements.txt
python app.py
```
Open `http://localhost:8080`.

### Tests
```bash
pytest -v
```

### Docker / Google Cloud Run (Port 8080)
```bash
docker build -t vitalcoach .
docker run -p 8080:8080 vitalcoach
```
