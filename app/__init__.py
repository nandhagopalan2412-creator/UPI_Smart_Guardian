from flask import Flask
from config import SECRET_KEY, DATABASE_URL
from app.extensions import db, migrate, login_manager, csrf


def create_app():
    app = Flask(__name__)

    app.config["SECRET_KEY"] = SECRET_KEY
    app.config["SQLALCHEMY_DATABASE_URI"] = DATABASE_URL

    db.init_app(app)
    migrate.init_app(app, db)
    login_manager.init_app(app)
    csrf.init_app(app)

    @login_manager.user_loader
    def load_user(user_id):
       return None

    from app.main import main
    app.register_blueprint(main)

    return app