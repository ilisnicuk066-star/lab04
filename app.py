from flask import Flask
from models import init_db
from routes.feedback import feedback_bp
from routes.admin import admin_bp
from routes.shop import shop_bp

app = Flask(__name__)

app.register_blueprint(feedback_bp)
app.register_blueprint(admin_bp)
app.register_blueprint(shop_bp)

@app.route("/")
def index():
    return """
    <h1>Мій магазин</h1>
    <a href="/shop">Товари</a><br>
    <a href="/feedback">Залишити відгук</a><br>
    <a href="/admin">Адмін-панель</a>
    """

if __name__ == "__main__":
    init_db()
    app.run(debug=True)