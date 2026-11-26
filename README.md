# VitalCoach — Personal Health & Fitness Coach

A modular Python Flask web application with an accessible HTML, CSS, and JavaScript frontend that calculates BMI and daily calorie targets and generates a personalized 7-day workout plan and daily diet plan.

## Chosen Vertical: Health and Fitness

**VitalCoach** focuses on everyday personal wellness: helping users translate basic body metrics and lifestyle constraints (available workout time, activity level, and dietary preference) into an actionable weekly exercise routine and daily nutrition blueprint without requiring external API keys or accounts.

---

## Approach and Logic

1. **Input Validation (`coach/validation.py`)**
   - Validates all 8 inputs (`age`, `weight_kg`, `height_cm`, `gender`, `goal`, `activity_level`, `diet_preference`, `workout_time`) on both the client and server.
   - Returns structured field-level error messages so users immediately see what needs to be corrected.

2. **BMI & Healthy Weight Range (`coach/metrics.py`)**
   - Computes Body Mass Index using $\text{BMI} = \frac{\text{weight (kg)}}{\text{height (m)}^2}$ rounded to 1 decimal place.
   - Classifies results into standard WHO categories (`Underweight`, `Normal weight`, `Overweight`, `Obesity`) and calculates the healthy weight range for the user's height (`BMI 18.5–24.9`).

3. **BMR, TDEE & Daily Calorie Target (`coach/metrics.py`)**
   - Uses the **Mifflin-St Jeor** equation for Basal Metabolic Rate (BMR):
     - Male: $10w + 6.25h - 5a + 5$
     - Female: $10w + 6.25h - 5a - 161$
     - Other: midpoint offset ($-78$)
   - Multiplies BMR by standard activity factors (`1.2` sedentary up to `1.9` very active) to obtain Total Daily Energy Expenditure (TDEE).
   - Applies goal adjustments:
     - **Lose Weight**: `-450 kcal/day` (with safe minimum calorie floors: `1200` female, `1350` other, `1500` male)
     - **Stay Fit**: `0 kcal` (maintenance)
     - **Gain Muscle**: `+350 kcal/day`
   - Computes daily **protein, carbohydrate, and fat targets (in grams)** tailored to the selected goal.

4. **Personalized Workout & Diet Plans (`coach/planner.py`)**
   - **Workout Plan**: Builds a 7-day schedule split into warm-up, main workout, and cool-down durations based on the user's available `workout_time` (short `<30 min`, medium `30–54 min`, extended `55+ min`), `goal`, `activity_level`, and `bmi_status` (using joint-friendly intensity for beginners or higher BMI).
   - **Diet Plan**: Distributes daily calories across 5 meals (Breakfast 25%, Mid-Morning Snack 10%, Lunch 30%, Evening Snack 10%, Dinner 25%) tailored to `veg` or `non_veg` preferences and the user's fitness goal.

---

## How It Works

1. The browser loads `templates/index.html` served by Flask (`GET /`).
2. When the user submits the form, `static/js/app.js` runs client-side validation and sends a `POST /api/plan` JSON request.
3. `app.py` validates the payload, computes metrics and plans via the `coach` package, and returns JSON.
4. The frontend dynamically renders the BMI card, calorie/macro breakdown, 7-day workout schedule, and daily diet plan inside an `aria-live="polite"` region.

---

## Assumptions Made

- **Deterministic, No External APIs**: All calculations and recommendations run locally using evidence-based formulas and structured templates—no external LLM or nutrition API keys are required.
- **Gender & BMR**: For users selecting `Other / Prefer not to say`, the Mifflin-St Jeor constant uses `-78` (the midpoint between `+5` and `-161`).
- **Safe Calorie Floors**: Weight-loss targets are clamped to minimum daily floors (`1200` / `1350` / `1500` kcal) to discourage unsafe deficits.
- **Units**: Inputs use metric units (`kg`, `cm`, `minutes/day`) and physiological bounds (`age 13–100`, `weight 25–300 kg`, `height 100–250 cm`, `workout time 15–180 min`).
- **Medical Disclaimer**: Outputs are general wellness estimates and not a substitute for professional medical or dietary advice.

---

## Project Structure

```text
.
├── app.py                  # Flask entry point & API routes
├── coach/
│   ├── __init__.py
│   ├── validation.py       # Input parsing & field-level validation
│   ├── metrics.py          # BMI, BMR, TDEE, and macro calculations
│   └── planner.py          # 7-day workout & daily diet generators
├── static/
│   ├── css/styles.css      # Accessible, high-contrast responsive styles
│   └── js/app.js           # Client validation, fetch API, DOM rendering
├── templates/
│   └── index.html          # Semantic HTML5 UI
├── tests/
│   └── test_coach.py       # Unit & Flask endpoint tests
├── Dockerfile              # Google Cloud Run container (port 8080)
├── requirements.txt
├── .gitignore
└── README.md
```

---

## Running Locally

```bash
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
# macOS/Linux:
# source .venv/bin/activate

pip install -r requirements.txt
python app.py
```

Then open `http://localhost:8080` in your browser.

## Running Tests

```bash
pytest -v
```

## Deploying to Google Cloud Run

The `Dockerfile` listens on `0.0.0.0:${PORT}` (defaulting to `8080`) using `gunicorn`:

```bash
gcloud run deploy vitalcoach --source . --port 8080 --allow-unauthenticated
```
