"""
Database configuration and connection setup for TechYatries Flask Backend.

This module handles MySQL database connection using SQLAlchemy ORM.
"""

from flask_sqlalchemy import SQLAlchemy
from flask import Flask
from dotenv import load_dotenv
import os
import logging

# Load environment variables
load_dotenv()

# Initialize SQLAlchemy
db = SQLAlchemy()

def init_db(app: Flask):
    """
    Initialize database connection with the Flask app.
    
    Args:
        app (Flask): Flask application instance
    """
    try:
        # Get database configuration from environment variables
        db_user = os.getenv('DB_USER', 'root')
        db_pass = os.getenv('DB_PASS', '')
        db_host = os.getenv('DB_HOST', 'localhost')
        db_name = os.getenv('DB_NAME', 'techyatries_db')
        db_port = os.getenv('DB_PORT', '3306')
        
        # Construct database URI
        database_uri = f"mysql+pymysql://{db_user}:{db_pass}@{db_host}:{db_port}/{db_name}"
        
        # Configure database
        app.config['SQLALCHEMY_DATABASE_URI'] = database_uri
        app.config['SQLALCHEMY_ENGINE_OPTIONS'] = {
            'pool_pre_ping': True,
            'pool_recycle': 300,
            'pool_timeout': 20,
            'max_overflow': 0
        }
        
        # Initialize database with app
        db.init_app(app)
        
        app.logger.info(f"Database initialized: {db_host}:{db_port}/{db_name}")
        
    except Exception as e:
        app.logger.error(f"Database initialization failed: {e}")
        raise

def get_db_connection():
    """
    Get database connection for direct queries if needed.
    
    Returns:
        Database connection object
    """
    return db.engine.connect()

def close_db_connection(connection):
    """
    Close database connection.
    
    Args:
        connection: Database connection to close
    """
    if connection:
        connection.close()
