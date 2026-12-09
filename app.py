from flask import Flask, jsonify
from models import init_db
from routes.feedback import feedback_bp
from routes.admin import admin_bp
from routes.shop import shop_bp
from routes.api import api_bp
app = Flask(__name__)
app.json.ensure_ascii = False
app.register_blueprint(feedback_bp)
app.register_blueprint(admin_bp)
app.register_blueprint(shop_bp)
app.register_blueprint(api_bp)
@app.route("/")
def index():
    return """
    <h1>Мій магазин</h1>
    <a href="/shop">Товари</a><br>
    <a href="/feedback">Залишити відгук</a><br>
    <a href="/admin">Адмін-панель</a>
    """
@app.errorhandler(404)
def not_found(error):
    return jsonify({"error": "Ресурс не знайдено"}), 404

@app.errorhandler(405)
def method_error(error):
    return jsonify({"error": "Метод не дозволено"}), 405

@app.errorhandler(500)
def server_error(error):
    return jsonify({"error": "Помилка сервера"}), 500
if __name__ == "__main__":
    init_db()
    app.run(debug=True)