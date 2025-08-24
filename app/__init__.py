from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from .models import db, User

def create_app():
    app = Flask(__name__)
    app.config.from_object('config.Config')

    # DB init
    db.init_app(app)

    # Login manager
    login_manager = LoginManager()
    login_manager.login_view = "auth.login"
    login_manager.init_app(app)

    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))

    # Blueprints
    from .auth import auth_bp
    from .puestos import puestos_bp
    app.register_blueprint(auth_bp)
    app.register_blueprint(puestos_bp)

    with app.app_context():
        db.create_all()

    return app
