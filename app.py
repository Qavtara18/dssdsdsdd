from flask import Flask
from extensions import db, login_manager

app = Flask(__name__)

app.config["SECRET_KEY"] = "travel123"
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///travel2.db"

db.init_app(app)
login_manager.init_app(app)

print(app.instance_path)
print(app.config["SQLALCHEMY_DATABASE_URI"])

login_manager.login_view = "login"

from routes import *

if __name__ == "__main__":
    with app.app_context():
        db.create_all()

    app.run(debug=True, host="0.0.0.0", port=5000)