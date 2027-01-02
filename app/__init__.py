from flask import Flask
from config import SECRET_KEY, DATABASE_URL
from app.extensions import db, migrate, login_manager, csrf
from sqlalchemy import event

def enable_sqlite_foreign_keys(dbapi_connection, connection_record):
    cursor = dbapi_connection.cursor()
    cursor.execute("PRAGMA foreign_keys=ON")
    cursor.close()

def create_app():
    app = Flask(__name__)

    app.config["SECRET_KEY"] = SECRET_KEY
    app.config["SQLALCHEMY_DATABASE_URI"] = DATABASE_URL

    from app import models

    db.init_app(app)
    migrate.init_app(app, db)
    login_manager.init_app(app)
    csrf.init_app(app)

    with app.app_context():
        if db.engine.dialect.name == "sqlite":
            event.listen(
                db.engine,
                "connect",
                enable_sqlite_foreign_keys
            )

    @login_manager.user_loader
    def load_user(user_id):
       return None

    from app.main import main
    app.register_blueprint(main)

    return app