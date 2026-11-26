# VitalCoach — Personal Health & Fitness Coach

## Overview

- **Chosen Vertical:** Health and Fitness
- **Problem Statement:** People need personalized, safe BMI, calorie, workout, and diet guidance rather than generic templates that ignore individual body metrics, dietary preferences, and daily schedules.
- **Target User & Needs:** Everyday individuals (beginners to active adults) looking to lose weight, gain muscle, or stay fit who need clear daily calorie/macro targets, a realistic workout routine that fits their available time, and practical veg or non-veg meal ideas.
- **How the App Makes Dynamic Decisions:**
  - **Age, Weight, Height & Gender:** Computes BMI (WHO categories + healthy weight range) and Basal Metabolic Rate (Mifflin-St Jeor).
  - **Activity Level & Goal:** Scales BMR to TDEE (`1.2`–`1.9` multiplier) and applies goal-based calorie adjustments (`-450` kcal with safe `1200`/`1350`/`1500` kcal floors for weight loss, `0` for stay fit, `+350` for muscle gain) and macro ratios.
  - **Available Workout Time, Activity Level & BMI:** Adapts the 7-day schedule into short (`<30 min`), medium (`30–54 min`), or extended (`55+ min`) sessions with warm-up/cool-down splits and joint-friendly or progressive intensity.
  - **Diet Preference & Goal:** Generates a 5-meal daily plan (`veg` or `non_veg`) scaled to the user's target calories with hydration and nutrition tips.
- **Core Objectives Met:**
  - Modular Flask backend (`app.py`, `coach/`) with no external API keys.
  - Accessible, high-contrast HTML/CSS/JS frontend with client & server input validation and error handling.
  - Unit & API tests (`tests/test_coach.py`), `requirements.txt`, `.gitignore`, and a Cloud Run `Dockerfile` on port `8080`.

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
