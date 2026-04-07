from flask import Flask
from flask_sqlalchemy import SQLAlchemy
import logging

# Initialize extensions
db = SQLAlchemy()

def create_app():
    """Application factory for the Flask app."""
    app = Flask(__name__)

    # Load configuration
    app.config.from_object('config.Config')

    # Initialize extensions
    db.init_app(app)

    # Register blueprints (routes)
    from .routes import main_bp
    app.register_blueprint(main_bp)

    # Set up logging
    logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

    return app