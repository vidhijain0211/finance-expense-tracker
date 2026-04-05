from flask import Flask
from flask_cors import CORS
from config import SQLALCHEMY_DATABASE_URI, SQLALCHEMY_TRACK_MODIFICATIONS
from extensions import db
from flask_jwt_extended import JWTManager

app = Flask(__name__)

CORS(app)

# Config
app.config["SQLALCHEMY_DATABASE_URI"] = SQLALCHEMY_DATABASE_URI
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = SQLALCHEMY_TRACK_MODIFICATIONS
app.config["JWT_SECRET_KEY"] = "finance_app_super_secure_jwt_key_2026_very_long"

jwt = JWTManager(app)

# Initialize DB
db.init_app(app)

# Import models
import models

# Import Blueprint
from routes import user_routes

# Register Blueprint
app.register_blueprint(user_routes)

# Create tables
with app.app_context():
    db.create_all()

@app.route("/")
def home():
    return "Finance Backend Running!"

print(app.url_map)
if __name__ == "__main__":
    app.run(debug=True) 