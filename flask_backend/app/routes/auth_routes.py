"""
Authentication routes for TechYatries Flask Backend.

This module handles user authentication, registration, and session management.
"""

from flask import Blueprint, jsonify, request
from app.models.db_models import User, UserRole
from config.database import db
from app.utils.validators import validate_email, validate_password, validate_username
from app.utils.response_formatter import success_response, error_response
import logging
from datetime import datetime

# Create blueprint
auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/register', methods=['POST'])
def register():
    """Register a new user."""
    try:
        data = request.get_json()
        
        # Validate required fields
        required_fields = ['username', 'email', 'password']
        for field in required_fields:
            if not data.get(field):
                return error_response(f'{field} is required', 400)
        
        username = data['username'].strip()
        email = data['email'].strip().lower()
        password = data['password']
        first_name = data.get('first_name', '').strip()
        last_name = data.get('last_name', '').strip()
        
        # Validate input
        if not validate_username(username):
            return error_response('Invalid username format', 400)
        
        if not validate_email(email):
            return error_response('Invalid email format', 400)
        
        if not validate_password(password):
            return error_response('Password must be at least 8 characters long', 400)
        
        # Check if user already exists
        if User.query.filter_by(username=username).first():
            return error_response('Username already exists', 409)
        
        if User.query.filter_by(email=email).first():
            return error_response('Email already exists', 409)
        
        # Create new user
        user = User(
            username=username,
            email=email,
            first_name=first_name,
            last_name=last_name,
            role=UserRole.USER,
            is_active=True,
            is_verified=False
        )
        user.set_password(password)
        
        db.session.add(user)
        db.session.commit()
        
        logging.info(f"New user registered: {username}")
        
        return success_response({
            'user': user.to_dict(),
            'message': 'User registered successfully'
        }, 201)
        
    except Exception as e:
        db.session.rollback()
        logging.error(f"Error in user registration: {e}")
        return error_response('Registration failed', 500)

@auth_bp.route('/login', methods=['POST'])
def login():
    """Authenticate user and return session info."""
    try:
        data = request.get_json()
        
        # Validate required fields
        if not data.get('username') or not data.get('password'):
            return error_response('Username and password are required', 400)
        
        username = data['username'].strip()
        password = data['password']
        
        # Find user by username or email
        user = User.query.filter(
            (User.username == username) | (User.email == username)
        ).first()
        
        if not user or not user.check_password(password):
            return error_response('Invalid credentials', 401)
        
        if not user.is_active:
            return error_response('Account is deactivated', 401)
        
        # Update last login
        user.last_login = datetime.utcnow()
        db.session.commit()
        
        logging.info(f"User logged in: {user.username}")
        
        return success_response({
            'user': user.to_dict(),
            'message': 'Login successful'
        })
        
    except Exception as e:
        logging.error(f"Error in user login: {e}")
        return error_response('Login failed', 500)

@auth_bp.route('/profile', methods=['GET'])
def get_profile():
    """Get current user profile (placeholder for future JWT implementation)."""
    # This is a placeholder for future JWT implementation
    # For now, we'll return a message indicating authentication is required
    return error_response('Authentication required', 401)

@auth_bp.route('/profile', methods=['PUT'])
def update_profile():
    """Update user profile (placeholder for future JWT implementation)."""
    # This is a placeholder for future JWT implementation
    return error_response('Authentication required', 401)

@auth_bp.route('/logout', methods=['POST'])
def logout():
    """Logout user (placeholder for future JWT implementation)."""
    # This is a placeholder for future JWT implementation
    return success_response({'message': 'Logout successful'})

@auth_bp.route('/change-password', methods=['POST'])
def change_password():
    """Change user password (placeholder for future JWT implementation)."""
    # This is a placeholder for future JWT implementation
    return error_response('Authentication required', 401)

@auth_bp.route('/forgot-password', methods=['POST'])
def forgot_password():
    """Request password reset (placeholder for future implementation)."""
    # This is a placeholder for future implementation
    return error_response('Feature not implemented yet', 501)

@auth_bp.route('/reset-password', methods=['POST'])
def reset_password():
    """Reset password with token (placeholder for future implementation)."""
    # This is a placeholder for future implementation
    return error_response('Feature not implemented yet', 501)
