"""
User routes for TechYatries Flask Backend.

This module handles user profile management and social features.
"""

from flask import Blueprint, jsonify, request
from app.models.db_models import User, Follow, Post, Collection
from config.database import db
from app.utils.response_formatter import success_response, error_response
import logging

# Create blueprint
user_bp = Blueprint('users', __name__)

@user_bp.route('/', methods=['GET'])
def get_users():
    """Get all users with optional filtering."""
    try:
        # Get query parameters
        page = int(request.args.get('page', 1))
        per_page = min(int(request.args.get('per_page', 20)), 100)
        search = request.args.get('search', '').strip()
        verified_only = request.args.get('verified', 'false').lower() == 'true'
        
        # Build query
        query = User.query.filter_by(is_active=True)
        
        # Apply filters
        if search:
            query = query.filter(
                User.username.ilike(f'%{search}%') |
                User.first_name.ilike(f'%{search}%') |
                User.last_name.ilike(f'%{search}%')
            )
        
        if verified_only:
            query = query.filter_by(is_verified=True)
        
        # Order by username
        query = query.order_by(User.username.asc())
        
        # Paginate results
        pagination = query.paginate(
            page=page, 
            per_page=per_page, 
            error_out=False
        )
        
        users = pagination.items
        
        return success_response({
            'users': [user.to_dict() for user in users],
            'pagination': {
                'page': page,
                'per_page': per_page,
                'total': pagination.total,
                'pages': pagination.pages,
                'has_next': pagination.has_next,
                'has_prev': pagination.has_prev
            }
        })
        
    except Exception as e:
        logging.error(f"Error getting users: {e}")
        return error_response('Error retrieving users', 500)

@user_bp.route('/<int:user_id>', methods=['GET'])
def get_user(user_id):
    """Get a specific user by ID."""
    try:
        user = User.query.get_or_404(user_id)
        
        if not user.is_active:
            return error_response('User not found', 404)
        
        return success_response({
            'user': user.to_dict()
        })
        
    except Exception as e:
        logging.error(f"Error getting user {user_id}: {e}")
        return error_response('Error retrieving user', 500)

@user_bp.route('/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    """Update user profile (placeholder for future authentication implementation)."""
    # This is a placeholder for future authentication implementation
    return error_response('Authentication required', 401)

@user_bp.route('/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    """Delete user account (placeholder for future authentication implementation)."""
    # This is a placeholder for future authentication implementation
    return error_response('Authentication required', 401)

@user_bp.route('/<int:user_id>/posts/', methods=['GET'])
def get_user_posts(user_id):
    """Get posts by a specific user."""
    try:
        user = User.query.get_or_404(user_id)
        
        if not user.is_active:
            return error_response('User not found', 404)
        
        # Get query parameters
        page = int(request.args.get('page', 1))
        per_page = min(int(request.args.get('per_page', 20)), 100)
        public_only = request.args.get('public', 'true').lower() == 'true'
        
        # Build query
        query = Post.query.filter_by(user_id=user_id)
        
        if public_only:
            query = query.filter_by(is_public=True)
        
        # Order by creation date (newest first)
        query = query.order_by(Post.created_at.desc())
        
        # Paginate results
        pagination = query.paginate(
            page=page, 
            per_page=per_page, 
            error_out=False
        )
        
        posts = pagination.items
        
        return success_response({
            'posts': [post.to_dict() for post in posts],
            'user': user.to_dict(),
            'pagination': {
                'page': page,
                'per_page': per_page,
                'total': pagination.total,
                'pages': pagination.pages,
                'has_next': pagination.has_next,
                'has_prev': pagination.has_prev
            }
        })
        
    except Exception as e:
        logging.error(f"Error getting posts for user {user_id}: {e}")
        return error_response('Error retrieving user posts', 500)

@user_bp.route('/<int:user_id>/collections/', methods=['GET'])
def get_user_collections(user_id):
    """Get collections by a specific user."""
    try:
        user = User.query.get_or_404(user_id)
        
        if not user.is_active:
            return error_response('User not found', 404)
        
        # Get query parameters
        page = int(request.args.get('page', 1))
        per_page = min(int(request.args.get('per_page', 20)), 100)
        public_only = request.args.get('public', 'true').lower() == 'true'
        
        # Build query
        query = Collection.query.filter_by(user_id=user_id)
        
        if public_only:
            query = query.filter_by(is_public=True)
        
        # Order by creation date (newest first)
        query = query.order_by(Collection.created_at.desc())
        
        # Paginate results
        pagination = query.paginate(
            page=page, 
            per_page=per_page, 
            error_out=False
        )
        
        collections = pagination.items
        
        return success_response({
            'collections': [collection.to_dict() for collection in collections],
            'user': user.to_dict(),
            'pagination': {
                'page': page,
                'per_page': per_page,
                'total': pagination.total,
                'pages': pagination.pages,
                'has_next': pagination.has_next,
                'has_prev': pagination.has_prev
            }
        })
        
    except Exception as e:
        logging.error(f"Error getting collections for user {user_id}: {e}")
        return error_response('Error retrieving user collections', 500)

@user_bp.route('/<int:user_id>/follow', methods=['POST'])
def follow_user(user_id):
    """Follow a user (placeholder for future authentication implementation)."""
    # This is a placeholder for future authentication implementation
    return error_response('Authentication required', 401)

@user_bp.route('/<int:user_id>/follow', methods=['DELETE'])
def unfollow_user(user_id):
    """Unfollow a user (placeholder for future authentication implementation)."""
    # This is a placeholder for future authentication implementation
    return error_response('Authentication required', 401)

@user_bp.route('/<int:user_id>/followers/', methods=['GET'])
def get_user_followers(user_id):
    """Get followers of a specific user."""
    try:
        user = User.query.get_or_404(user_id)
        
        if not user.is_active:
            return error_response('User not found', 404)
        
        # Get query parameters
        page = int(request.args.get('page', 1))
        per_page = min(int(request.args.get('per_page', 20)), 100)
        
        # Get followers
        query = Follow.query.filter_by(followed_id=user_id)
        query = query.order_by(Follow.created_at.desc())
        
        # Paginate results
        pagination = query.paginate(
            page=page, 
            per_page=per_page, 
            error_out=False
        )
        
        followers = pagination.items
        
        return success_response({
            'followers': [follow.to_dict() for follow in followers],
            'user': user.to_dict(),
            'pagination': {
                'page': page,
                'per_page': per_page,
                'total': pagination.total,
                'pages': pagination.pages,
                'has_next': pagination.has_next,
                'has_prev': pagination.has_prev
            }
        })
        
    except Exception as e:
        logging.error(f"Error getting followers for user {user_id}: {e}")
        return error_response('Error retrieving user followers', 500)

@user_bp.route('/<int:user_id>/following/', methods=['GET'])
def get_user_following(user_id):
    """Get users that a specific user is following."""
    try:
        user = User.query.get_or_404(user_id)
        
        if not user.is_active:
            return error_response('User not found', 404)
        
        # Get query parameters
        page = int(request.args.get('page', 1))
        per_page = min(int(request.args.get('per_page', 20)), 100)
        
        # Get following
        query = Follow.query.filter_by(follower_id=user_id)
        query = query.order_by(Follow.created_at.desc())
        
        # Paginate results
        pagination = query.paginate(
            page=page, 
            per_page=per_page, 
            error_out=False
        )
        
        following = pagination.items
        
        return success_response({
            'following': [follow.to_dict() for follow in following],
            'user': user.to_dict(),
            'pagination': {
                'page': page,
                'per_page': per_page,
                'total': pagination.total,
                'pages': pagination.pages,
                'has_next': pagination.has_next,
                'has_prev': pagination.has_prev
            }
        })
        
    except Exception as e:
        logging.error(f"Error getting following for user {user_id}: {e}")
        return error_response('Error retrieving user following', 500)

@user_bp.route('/<int:user_id>/stats/', methods=['GET'])
def get_user_stats(user_id):
    """Get user statistics."""
    try:
        user = User.query.get_or_404(user_id)
        
        if not user.is_active:
            return error_response('User not found', 404)
        
        # Get user statistics
        stats = {
            'posts_count': Post.query.filter_by(user_id=user_id, is_public=True).count(),
            'collections_count': Collection.query.filter_by(user_id=user_id, is_public=True).count(),
            'followers_count': Follow.query.filter_by(followed_id=user_id).count(),
            'following_count': Follow.query.filter_by(follower_id=user_id).count(),
            'total_likes': sum(post.likes.count() for post in user.posts.filter_by(is_public=True)),
            'total_comments': sum(post.comments.count() for post in user.posts.filter_by(is_public=True))
        }
        
        return success_response({
            'user': user.to_dict(),
            'stats': stats
        })
        
    except Exception as e:
        logging.error(f"Error getting stats for user {user_id}: {e}")
        return error_response('Error retrieving user stats', 500)
