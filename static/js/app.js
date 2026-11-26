"use strict";

(function () {
  const form = document.getElementById("coach-form");
  const submitBtn = document.getElementById("submit-btn");
  const resetBtn = document.getElementById("reset-btn");
  const errorSummary = document.getElementById("form-error-summary");
  const emptyState = document.getElementById("empty-state");
  const planResults = document.getElementById("plan-results");

  const FIELD_IDS = [
    "age",
    "gender",
    "weight_kg",
    "height_cm",
    "goal",
    "activity_level",
    "diet_preference",
    "workout_time",
  ];

  function clearErrors() {
    errorSummary.hidden = true;
    errorSummary.textContent = "";

    FIELD_IDS.forEach((id) => {
      const input = document.getElementById(id);
      const errEl = document.getElementById(`${id}-error`);
      if (input) {
        input.removeAttribute("aria-invalid");
      }
      if (errEl) {
        errEl.textContent = "";
      }
    });
  }

  function showErrors(summaryMessage, fieldErrors) {
    errorSummary.textContent = summaryMessage;
    errorSummary.hidden = false;

    let firstInvalid = null;
    Object.entries(fieldErrors || {}).forEach(([field, message]) => {
      const input = document.getElementById(field);
      const errEl = document.getElementById(`${field}-error`);
      if (input) {
        input.setAttribute("aria-invalid", "true");
        if (!firstInvalid) {
          firstInvalid = input;
        }
      }
      if (errEl) {
        errEl.textContent = message;
      }
    });

    if (firstInvalid) {
      firstInvalid.focus();
    }
  }

  function validateClientSide(data) {
    const errors = {};

    const age = Number(data.age);
    if (!data.age || !Number.isInteger(age) || age < 13 || age > 100) {
      errors.age = "Age must be a whole number between 13 and 100 years.";
    }

    if (!data.gender) {
      errors.gender = "Please select a gender.";
    }

    const weight = Number(data.weight_kg);
    if (!data.weight_kg || Number.isNaN(weight) || weight < 25 || weight > 300) {
      errors.weight_kg = "Weight must be between 25 and 300 kg.";
    }

    const height = Number(data.height_cm);
    if (!data.height_cm || Number.isNaN(height) || height < 100 || height > 250) {
      errors.height_cm = "Height must be between 100 and 250 cm.";
    }

    if (!data.goal) {
      errors.goal = "Please select a fitness goal.";
    }

    if (!data.activity_level) {
      errors.activity_level = "Please select an activity level.";
    }

    if (!data.diet_preference) {
      errors.diet_preference = "Please select a diet preference.";
    }

    const workoutTime = Number(data.workout_time);
    if (
      !data.workout_time ||
      !Number.isInteger(workoutTime) ||
      workoutTime < 15 ||
      workoutTime > 180
    ) {
      errors.workout_time = "Available workout time must be a whole number between 15 and 180 minutes.";
    }

    return errors;
  }

  function renderPlan(result) {
    const { bmi, calories, workout_plan, diet_plan } = result;

    // BMI Card
    document.getElementById("bmi-value").textContent = bmi.value.toFixed(1);
    const bmiBadge = document.getElementById("bmi-badge");
    bmiBadge.textContent = bmi.category;
    bmiBadge.className = `badge badge-${bmi.status}`;
    document.getElementById("bmi-range").textContent =
      `Healthy weight range for your height: ${bmi.healthy_weight_range_kg.min} - ${bmi.healthy_weight_range_kg.max} kg`;
    document.getElementById("bmi-rationale").textContent = `Why: ${bmi.rationale}`;

    // Calories Card
    document.getElementById("target-calories").textContent = calories.target_calories.toLocaleString();
    const diff = calories.calorie_adjustment;
    const diffLabel = diff === 0 ? "maintenance" : diff > 0 ? `+${diff} kcal surplus` : `${diff} kcal deficit`;
    const floorNote = calories.floor_applied ? " (safe minimum floor applied)" : "";
    document.getElementById("calorie-breakdown").textContent =
      `BMR: ${calories.bmr} kcal · Maintenance (TDEE): ${calories.tdee} kcal · ${diffLabel}${floorNote}`;
    document.getElementById("calorie-rationale").textContent = `Why: ${calories.rationale}`;

    const macroPills = document.getElementById("macro-pills");
    macroPills.innerHTML = "";
    const macros = calories.macros;
    [
      `Protein: ${macros.protein_g}g (${macros.protein_pct}%)`,
      `Carbs: ${macros.carbs_g}g (${macros.carbs_pct}%)`,
      `Fat: ${macros.fat_g}g (${macros.fat_pct}%)`,
    ].forEach((text) => {
      const span = document.createElement("span");
      span.className = "macro-pill";
      span.textContent = text;
      macroPills.appendChild(span);
    });

    // Workout Plan
    document.getElementById("workout-intensity").textContent = workout_plan.intensity;
    document.getElementById("workout-summary").textContent = workout_plan.summary;
    document.getElementById("workout-rationale").textContent = `Why: ${workout_plan.rationale}`;
    const struct = workout_plan.session_structure;
    document.getElementById("session-structure").textContent =
      `Session Split: ${struct.warmup_min} min warm-up · ${struct.main_workout_min} min main workout · ${struct.cooldown_min} min cool-down`;

    const scheduleContainer = document.getElementById("workout-schedule");
    scheduleContainer.innerHTML = "";
    workout_plan.weekly_schedule.forEach((dayItem) => {
      const card = document.createElement("div");
      card.className = "day-card";

      const header = document.createElement("div");
      header.className = "day-card-header";

      const title = document.createElement("h3");
      title.textContent = dayItem.day;

      const duration = document.createElement("span");
      duration.className = "day-duration";
      duration.textContent = dayItem.duration_min > 0 ? `${dayItem.duration_min} min` : "Rest";

      header.appendChild(title);
      header.appendChild(duration);

      const focus = document.createElement("p");
      focus.className = "day-focus";
      focus.textContent = dayItem.focus;

      const list = document.createElement("ul");
      dayItem.exercises.forEach((ex) => {
        const li = document.createElement("li");
        li.textContent = ex;
        list.appendChild(li);
      });

      card.appendChild(header);
      card.appendChild(focus);
      card.appendChild(list);
      scheduleContainer.appendChild(card);
    });

    // Diet Plan
    document.getElementById("diet-preference-badge").textContent = diet_plan.preference_label;
    document.getElementById("diet-rationale").textContent = `Why: ${diet_plan.rationale}`;
    const mealsContainer = document.getElementById("diet-meals");
    mealsContainer.innerHTML = "";
    diet_plan.meals.forEach((meal) => {
      const item = document.createElement("div");
      item.className = "meal-item";

      const header = document.createElement("div");
      header.className = "meal-item-header";

      const name = document.createElement("h3");
      name.textContent = meal.meal;

      const kcal = document.createElement("span");
      kcal.className = "meal-kcal";
      kcal.textContent = `~${meal.approx_calories} kcal`;

      header.appendChild(name);
      header.appendChild(kcal);

      const desc = document.createElement("p");
      desc.textContent = meal.suggestion;

      item.appendChild(header);
      item.appendChild(desc);
      mealsContainer.appendChild(item);
    });

    const tipsList = document.getElementById("diet-tips");
    tipsList.innerHTML = "";
    diet_plan.tips.forEach((tip) => {
      const li = document.createElement("li");
      li.textContent = tip;
      tipsList.appendChild(li);
    });

    emptyState.hidden = true;
    planResults.hidden = false;
  }

  form.addEventListener("submit", async (event) => {
    event.preventDefault();
    clearErrors();

    const formData = new FormData(form);
    const payload = Object.fromEntries(formData.entries());

    const clientErrors = validateClientSide(payload);
    if (Object.keys(clientErrors).length > 0) {
      showErrors("Please fix the highlighted fields before continuing.", clientErrors);
      return;
    }

    submitBtn.disabled = true;
    submitBtn.textContent = "Generating Plan...";

    try {
      const response = await fetch("/api/plan", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(payload),
      });

      const data = await response.json();
      if (!response.ok) {
        showErrors(data.error || "Unable to generate plan.", data.field_errors || {});
        return;
      }

      renderPlan(data);
    } catch (_err) {
      showErrors("Network error: could not reach the server. Please try again.", {});
    } finally {
      submitBtn.disabled = false;
      submitBtn.textContent = "Generate My Plan";
    }
  });

  resetBtn.addEventListener("click", () => {
    clearErrors();
    planResults.hidden = true;
    emptyState.hidden = false;
  });
})();
