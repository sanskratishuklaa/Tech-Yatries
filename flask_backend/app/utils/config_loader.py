"""
Configuration loader utility for TechYatries Flask Backend.

This module provides utilities for loading and managing configuration.
"""

import os
from dotenv import load_dotenv
from config.settings import config

def load_config():
    """Load configuration from environment variables."""
    # Load .env file if it exists
    load_dotenv()
    
    # Get environment
    env = os.getenv('FLASK_ENV', 'development')
    
    # Return appropriate config class
    return config.get(env, config['default'])

def get_database_url():
    """Get database URL from environment variables."""
    db_user = os.getenv('DB_USER', 'root')
    db_pass = os.getenv('DB_PASS', '')
    db_host = os.getenv('DB_HOST', 'localhost')
    db_name = os.getenv('DB_NAME', 'techyatries_db')
    db_port = os.getenv('DB_PORT', '3306')
    
    return f"mysql+pymysql://{db_user}:{db_pass}@{db_host}:{db_port}/{db_name}"

def get_secret_key():
    """Get secret key from environment variables."""
    return os.getenv('SECRET_KEY', 'dev-secret-key-change-in-production')

def get_jwt_secret():
    """Get JWT secret from environment variables."""
    return os.getenv('JWT_SECRET_KEY', 'jwt-secret-key-change-in-production')

def is_development():
    """Check if running in development mode."""
    return os.getenv('FLASK_ENV', 'development') == 'development'

def is_production():
    """Check if running in production mode."""
    return os.getenv('FLASK_ENV', 'development') == 'production'

def is_testing():
    """Check if running in testing mode."""
    return os.getenv('FLASK_ENV', 'development') == 'testing'
