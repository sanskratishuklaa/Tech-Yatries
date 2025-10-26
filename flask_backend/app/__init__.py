"""
TechYatries Flask Application Factory

This module creates and configures the Flask application instance.
Uses the application factory pattern for better testability and modularity.
"""

from flask import Flask
from config.database import init_db, db
from app.routes.api_routes import api_bp
from app.utils.logs import setup_logging
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def create_app():
    """
    Create and configure the Flask application.
    
    Returns:
        Flask: Configured Flask application instance
    """
    app = Flask(__name__)
    
    # Load configuration
    app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'dev-secret-key-change-in-production')
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    app.config['JSON_SORT_KEYS'] = False
    
    # Initialize database
    init_db(app)
    
    # Setup logging
    setup_logging(app)
    
    # Register API blueprint
    app.register_blueprint(api_bp, url_prefix='/api')
    
    # Health check endpoint
    @app.route('/health')
    def health_check():
        """Health check endpoint for monitoring."""
        return {
            'status': 'healthy',
            'message': 'TechYatries Flask Backend is running',
            'version': '1.0.0'
        }
    
    # API information endpoint
    @app.route('/')
    def index():
        """Home endpoint with API information."""
        return {
            'message': 'Welcome to TechYatries Flask Backend API',
            'version': '1.0.0',
            'status': 'active',
            'endpoints': {
                'health': '/health',
                'api': '/api/',
                'monuments': '/api/monuments',
                'posts': '/api/posts',
                'users': '/api/users',
                'auth': '/api/auth'
            }
        }
    
    # Create database tables
    with app.app_context():
        try:
            db.create_all()
            app.logger.info("Database tables created successfully")
        except Exception as e:
            app.logger.error(f"Error creating database tables: {e}")
    
    return app
