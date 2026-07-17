from flask import Flask
from config import Config
from database.db import db
from routes.user_routes import user_bp

app = Flask(__name__)

app.config.from_object(Config)

print("DATABASE_URL =", app.config["SQLALCHEMY_DATABASE_URI"])

db.init_app(app)
app.register_blueprint(user_bp)

with app.app_context():
    from models.user_model import User
    db.create_all()

@app.route("/")
def home():
    return {
        "success": True,
        "message": "Backend is running successfully"
    }

print(app.url_map)
if __name__ == "__main__":
    app.run(debug=True,port=5001)