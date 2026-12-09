
from flask import Blueprint, request, jsonify
from models import get_db

api_bp = Blueprint("api", __name__)


# 1. Отримання всіх товарів
@api_bp.route("/api/products", methods=["GET"])
def get_products():
    db = get_db()
    rows = db.execute("SELECT * FROM products").fetchall()
    db.close()
    return jsonify([dict(row) for row in rows]), 200


# 2. Отримання одного товару
@api_bp.route("/api/products/<int:id>", methods=["GET"])
def get_product(id):
    db = get_db()
    row = db.execute(
        "SELECT * FROM products WHERE id = ?", (id,)
    ).fetchone()
    db.close()

    if row is None:
        return jsonify({"error": "Товар не знайдено"}), 404

    return jsonify(dict(row)), 200


# 3. Додавання товару
@api_bp.route("/api/products", methods=["POST"])
def add_product():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "Потрібен JSON"}), 400

    if not isinstance(data.get("name"), str) or not data["name"].strip() or type(data.get("price")) not in (int, float):
        return jsonify({"error": "Вкажіть назву та ціну"}), 400

    db = get_db()
    cursor = db.execute(
        "INSERT INTO products (name, price) VALUES (?, ?)",
        (data["name"], data["price"])
    )
    db.commit()
    product_id = cursor.lastrowid
    db.close()

    return jsonify({"id": product_id, "message": "Товар додано"}), 201


# 4. Оновлення товару
@api_bp.route("/api/products/<int:id>", methods=["PUT"])
def update_product(id):
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "Потрібен JSON"}), 400

    if not isinstance(data.get("name"), str) or not data["name"].strip() or type(data.get("price")) not in (int, float):
        return jsonify({"error": "Вкажіть назву та ціну"}), 400

    db = get_db()
    cursor = db.execute(
        "UPDATE products SET name = ?, price = ? WHERE id = ?",
        (data["name"], data["price"], id)
    )
    db.commit()
    count = cursor.rowcount
    db.close()

    if count == 0:
        return jsonify({"error": "Товар не знайдено"}), 404

    return jsonify({"message": "Товар оновлено"}), 200


# 5. Видалення товару
@api_bp.route("/api/products/<int:id>", methods=["DELETE"])
def delete_product(id):
    db = get_db()

    order = db.execute(
        "SELECT id FROM orders WHERE product_id = ?", (id,)
    ).fetchone()

    if order:
        db.close()
        return jsonify({"error": "Товар має замовлення"}), 409

    cursor = db.execute(
        "DELETE FROM products WHERE id = ?", (id,)
    )
    db.commit()
    count = cursor.rowcount
    db.close()

    if count == 0:
        return jsonify({"error": "Товар не знайдено"}), 404

    return jsonify({"message": "Товар видалено"}), 200


# 6. Отримання всіх замовлень
@api_bp.route("/api/orders", methods=["GET"])
def get_orders():
    db = get_db()
    rows = db.execute("SELECT * FROM orders").fetchall()
    db.close()
    return jsonify([dict(row) for row in rows]), 200
