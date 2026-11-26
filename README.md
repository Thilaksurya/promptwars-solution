# VitalCoach — Personal Health & Fitness Coach

A modular Python Flask web application with an accessible HTML, CSS, and JavaScript frontend that calculates BMI and daily calorie targets and generates a personalized 7-day workout plan and daily diet plan.

---

## Chosen Vertical: Health and Fitness

**VitalCoach** addresses the **Health and Fitness** vertical—specifically everyday personal wellness, weight management, and structured exercise & nutrition planning.

---

## Problem Statement

People starting or maintaining a fitness routine often struggle to translate general health advice into concrete daily numbers and schedules. Generic workout templates and one-size-fits-all meal plans ignore individual body metrics, activity levels, dietary preferences, and real-world time constraints. Users need a fast, transparent, and accessible tool that turns their personal context into an immediately actionable calorie target, weekly workout split, and daily meal plan—without requiring sign-ups or external API keys.

---

## Approach and Logic

VitalCoach uses a deterministic, rule-based coaching engine (`coach/`) backed by established physiological formulas and structured templates:

1. **Input Validation (`coach/validation.py`)**
   - Validates all 8 user inputs (`age`, `weight_kg`, `height_cm`, `gender`, `goal`, `activity_level`, `diet_preference`, `workout_time`) on both the client (`static/js/app.js`) and server (`POST /api/plan`).
   - Enforces physiological and practical bounds (e.g., age `13–100`, weight `25–300 kg`, height `100–250 cm`, workout time `15–180 min/day`) and returns structured field-level error messages.

2. **Body Composition (`coach/metrics.py`)**
   - Calculates **BMI** using $\text{BMI} = \frac{\text{weight (kg)}}{\text{height (m)}^2}$ rounded to 1 decimal place.
   - Maps BMI to WHO classifications (`Underweight`, `Normal weight`, `Overweight`, `Obesity`) and computes the healthy weight range for the user's height (`BMI 18.5–24.9`).

3. **Modular Architecture (`app.py`, `coach/`, `templates/`, `static/`)**
   - Clean separation between HTTP routing (`app.py`), validation (`coach/validation.py`), metabolic math (`coach/metrics.py`), plan generation (`coach/planner.py`), and accessible UI (`templates/index.html`, `static/css/styles.css`, `static/js/app.js`).

---

## How the App Decides Calories, Workout, and Diet from User Context

### 1. Daily Calories & Macronutrients
- **BMR (Basal Metabolic Rate)** is calculated with the **Mifflin-St Jeor** equation using `age`, `weight_kg`, `height_cm`, and `gender`:
  - Male: $10w + 6.25h - 5a + 5$
  - Female: $10w + 6.25h - 5a - 161$
  - Other / Prefer not to say: midpoint offset ($-78$)
- **TDEE (Maintenance Calories)** multiplies BMR by `activity_level`:
  - `sedentary`: `1.2`
  - `light`: `1.375`
  - `moderate`: `1.55`
  - `active`: `1.725`
  - `very_active`: `1.9`
- **Goal Calorie Adjustment**:
  - `lose_weight`: `-450 kcal/day` (clamped to safe minimum floors: `1200` female, `1350` other, `1500` male)
  - `stay_fit`: `0 kcal/day` (maintenance)
  - `gain_muscle`: `+350 kcal/day`
- **Macronutrient Split** (grams/day from target calories):
  - `lose_weight`: 35% protein / 35% carbs / 30% fat
  - `gain_muscle`: 30% protein / 45% carbs / 25% fat
  - `stay_fit`: 25% protein / 45% carbs / 30% fat

### 2. Personalized 7-Day Workout Plan
- **Session Duration (`workout_time`)** buckets sessions into **short** (`<30 min`), **medium** (`30–54 min`), or **extended** (`55+ min`), allocating warm-up (`5–7 min`), main workout, and cool-down (`3–5 min`) accordingly.
- **Fitness Goal (`goal`)** selects the training split:
  - `lose_weight`: metabolic resistance circuits, cardio intervals, and active recovery
  - `gain_muscle`: upper/lower hypertrophy split with progressive overload schemes
  - `stay_fit`: balanced functional strength, cardio endurance, and mobility
- **Activity Level & BMI Status** calibrate starting intensity (`Low-to-Moderate (Joint-Friendly)`, `Moderate`, or `Moderate-to-High`) so beginners and higher-BMI users receive joint-friendly programming.

### 3. Personalized Daily Diet Plan
- **Diet Preference (`veg` vs. `non_veg`)** and **Fitness Goal** select tailored whole-food meal suggestions across 5 daily eating occasions:
  - Breakfast (25% of calories)
  - Mid-Morning Snack (10%)
  - Lunch (30%)
  - Evening Snack (10%)
  - Dinner (25%)
- Includes a daily hydration target (`2.5L` below `2200 kcal`, `3.0L` at or above `2200 kcal`) and protein/vegetable guidance.

---

## Assumptions Made

- **Deterministic Local Logic**: All calculations and plans run locally without external APIs or API keys.
- **Metric Units**: Inputs use metric units (`kg`, `cm`, `minutes/day`).
- **Gender Midpoint for BMR**: Selecting `Other / Prefer not to say` uses `-78` (the midpoint between the male `+5` and female `-161` Mifflin-St Jeor constants).
- **Safe Calorie Floors**: Weight-loss targets never drop below `1200` / `1350` / `1500` kcal/day to avoid overly aggressive deficits.
- **Informational Use Only**: Recommendations are general fitness and nutrition estimates, not medical advice.

---

## How to Run

### Run Locally

```bash
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
# macOS/Linux:
# source .venv/bin/activate

pip install -r requirements.txt
python app.py
```

Open `http://localhost:8080` in your browser.

### Run Unit Tests

```bash
pytest -v
```

### Run with Docker (Google Cloud Run — Port 8080)

```bash
docker build -t vitalcoach .
docker run -p 8080:8080 vitalcoach
```

Or deploy directly to Google Cloud Run:

```bash
gcloud run deploy vitalcoach --source . --port 8080 --allow-unauthenticated
```
