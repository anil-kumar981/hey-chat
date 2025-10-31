from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from app.config import Config

db = SQLAlchemy()

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    from app.routes.api_login import login_bp
    from app.routes.api_user import user_bp
    app.register_blueprint(user_bp)
    app.register_blueprint(login_bp)
    with app.app_context():
        db.create_all()

    return app