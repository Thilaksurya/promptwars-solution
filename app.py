"""Flask web application for the Health and Fitness Coach."""

import os
from typing import Tuple

from flask import Flask, Response, jsonify, render_template, request

from coach import (
    ValidationError,
    calculate_bmi,
    calculate_bmr,
    calculate_daily_calories,
    generate_diet_plan,
    generate_workout_plan,
    validate_user_input,
)


def create_app() -> Flask:
    """Create and configure the Flask application."""
    app = Flask(__name__)

    @app.get("/")
    def index() -> str:
        """Render the main Health and Fitness Coach UI."""
        return render_template("index.html")

    @app.get("/health")
    def health() -> Tuple[Response, int]:
        """Lightweight health-check endpoint for Cloud Run."""
        return jsonify({"status": "ok"}), 200

    @app.post("/api/plan")
    def create_plan() -> Tuple[Response, int]:
        """Validate user inputs and return BMI, calories, workout, and diet plans."""
        payload = request.get_json(silent=True)
        if payload is None:
            return (
                jsonify(
                    {
                        "error": "Invalid or missing JSON payload.",
                        "field_errors": {"form": "Please submit valid JSON data."},
                    }
                ),
                400,
            )

        try:
            profile = validate_user_input(payload)
        except ValidationError as exc:
            return (
                jsonify(
                    {
                        "error": "Please fix the highlighted fields.",
                        "field_errors": exc.errors,
                    }
                ),
                400,
            )

        bmi_info = calculate_bmi(profile.weight_kg, profile.height_cm)
        bmr = calculate_bmr(
            age=profile.age,
            weight_kg=profile.weight_kg,
            height_cm=profile.height_cm,
            gender=profile.gender,
        )
        calorie_info = calculate_daily_calories(
            bmr=bmr,
            activity_level=profile.activity_level,
            goal=profile.goal,
            gender=profile.gender,
        )
        workout_plan = generate_workout_plan(
            goal=profile.goal,
            activity_level=profile.activity_level,
            workout_time=profile.workout_time,
            bmi_status=bmi_info["status"],
            age=profile.age,
        )
        diet_plan = generate_diet_plan(
            diet_preference=profile.diet_preference,
            goal=profile.goal,
            target_calories=calorie_info["target_calories"],
            macros=calorie_info["macros"],
        )

        return (
            jsonify(
                {
                    "profile": {
                        "age": profile.age,
                        "weight_kg": profile.weight_kg,
                        "height_cm": profile.height_cm,
                        "gender": profile.gender,
                        "goal": profile.goal,
                        "activity_level": profile.activity_level,
                        "diet_preference": profile.diet_preference,
                        "workout_time": profile.workout_time,
                    },
                    "bmi": bmi_info,
                    "calories": calorie_info,
                    "workout_plan": workout_plan,
                    "diet_plan": diet_plan,
                }
            ),
            200,
        )

    @app.errorhandler(404)
    def not_found(_err) -> Tuple[Response, int]:
        if request.path.startswith("/api/"):
            return jsonify({"error": "Endpoint not found."}), 404
        return render_template("index.html"), 404

    @app.errorhandler(405)
    def method_not_allowed(_err) -> Tuple[Response, int]:
        return jsonify({"error": "Method not allowed."}), 405

    @app.errorhandler(500)
    def internal_error(_err) -> Tuple[Response, int]:
        return jsonify({"error": "An unexpected server error occurred."}), 500

    return app


app = create_app()

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8080))
    app.run(host="0.0.0.0", port=port, debug=False)
