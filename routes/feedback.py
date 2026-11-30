from flask import Blueprint, render_template, request
from models import get_db

feedback_bp = Blueprint("feedback", __name__)

@feedback_bp.route("/feedback", methods=["GET", "POST"])
def feedback():
    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]
        message = request.form["message"]

        db = get_db()
        db.execute(
            "INSERT INTO feedback (name, email, message) VALUES (?, ?, ?)",
            (name, email, message)
        )
        db.commit()
        db.close()

        return "Дякуємо за відгук!"

    return render_template("feedback.html")