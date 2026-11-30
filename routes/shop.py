from flask import Blueprint, render_template, request, redirect
from models import get_db

shop_bp = Blueprint("shop", __name__)

@shop_bp.route("/shop")
def shop():
    db = get_db()
    products = db.execute(
        "SELECT * FROM products"
    ).fetchall()
    db.close()
    return render_template("shop.html", products=products)

@shop_bp.route("/order/<int:id>", methods=["POST"])
def order(id):
    quantity = int(request.form["quantity"])

    if quantity < 1:
        return "Некоректна кількість", 400

    db = get_db()
    db.execute(
        "INSERT INTO orders (product_id, quantity) VALUES (?, ?)",
        (id, quantity)
    )
    db.commit()
    db.close()

    return redirect("/shop")