import os

from flask import Flask
from app.config import Config

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # Chave de sessão vinda do ambiente; sem ela, gera uma aleatória (sessões não sobrevivem a reinícios)
    app.secret_key = os.getenv('FLASK_SECRET_KEY') or os.urandom(32)

    from app.routes import main_bp
    app.register_blueprint(main_bp)

    return app
