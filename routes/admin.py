from flask import Blueprint, render_template, redirect, request
from models import get_db

admin_bp = Blueprint("admin", __name__)

@admin_bp.route("/admin")
def admin():
    db = get_db()
    feedbacks = db.execute(
        "SELECT * FROM feedback"
    ).fetchall()
    db.close()

    return render_template("admin.html", feedbacks=feedbacks)

@admin_bp.route("/admin/delete/<int:id>", methods=["POST"])
def delete_feedback(id):
    db = get_db()
    db.execute("DELETE FROM feedback WHERE id = ?", (id,))
    db.commit()
    db.close()

    return redirect("/admin")
@admin_bp.route("/admin/edit/<int:id>", methods=["POST"])
def edit_feedback(id):
    message = request.form["message"]

    db = get_db()
    db.execute(
        "UPDATE feedback SET message = ? WHERE id = ?",
        (message, id)
    )
    db.commit()
    db.close()

    return redirect("/admin")
@admin_bp.route("/admin/orders/status/<int:id>", methods=["POST"])
def update_status(id):
    status = request.form["status"]
    db = get_db()
    db.execute(
        "UPDATE orders SET status = ? WHERE id = ?",
        (status, id)
    )
    db.commit()
    db.close()
    return redirect("/admin/orders")
@admin_bp.route("/admin/orders")
def orders():
    db = get_db()
    orders = db.execute("""
        SELECT orders.*, products.name
        FROM orders
        JOIN products ON orders.product_id = products.id
    """).fetchall()
    db.close()
    return render_template("orders.html", orders=orders)