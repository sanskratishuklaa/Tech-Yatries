"""
Post routes for TechYatries Flask Backend.

This module handles post CRUD operations and social feed functionality.
"""

from flask import Blueprint, jsonify, request
from app.models.db_models import Post, Like, Comment, User
from config.database import db
from app.utils.response_formatter import success_response, error_response
import logging

# Create blueprint
post_bp = Blueprint('posts', __name__)

@post_bp.route('/', methods=['GET'])
def get_posts():
    """Get all public posts with optional filtering."""
    try:
        # Get query parameters
        page = int(request.args.get('page', 1))
        per_page = min(int(request.args.get('per_page', 20)), 100)
        user_id = request.args.get('user_id', type=int)
        monument_id = request.args.get('monument_id', type=int)
        search = request.args.get('search', '').strip()
        featured_only = request.args.get('featured', 'false').lower() == 'true'
        
        # Build query
        query = Post.query.filter_by(is_public=True)
        
        # Apply filters
        if user_id:
            query = query.filter_by(user_id=user_id)
        
        if monument_id:
            query = query.filter_by(monument_id=monument_id)
        
        if search:
            query = query.filter(
                Post.title.ilike(f'%{search}%') |
                Post.content.ilike(f'%{search}%')
            )
        
        if featured_only:
            query = query.filter_by(is_featured=True)
        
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
        logging.error(f"Error getting posts: {e}")
        return error_response('Error retrieving posts', 500)

@post_bp.route('/<int:post_id>', methods=['GET'])
def get_post(post_id):
    """Get a specific post by ID."""
    try:
        post = Post.query.get_or_404(post_id)
        
        if not post.is_public:
            return error_response('Post not found', 404)
        
        return success_response({
            'post': post.to_dict()
        })
        
    except Exception as e:
        logging.error(f"Error getting post {post_id}: {e}")
        return error_response('Error retrieving post', 500)

@post_bp.route('/', methods=['POST'])
def create_post():
    """Create a new post (placeholder for future authentication implementation)."""
    # This is a placeholder for future authentication implementation
    return error_response('Authentication required', 401)

@post_bp.route('/<int:post_id>', methods=['PUT'])
def update_post(post_id):
    """Update a post (placeholder for future authentication implementation)."""
    # This is a placeholder for future authentication implementation
    return error_response('Authentication required', 401)

@post_bp.route('/<int:post_id>', methods=['DELETE'])
def delete_post(post_id):
    """Delete a post (placeholder for future authentication implementation)."""
    # This is a placeholder for future authentication implementation
    return error_response('Authentication required', 401)

@post_bp.route('/<int:post_id>/like', methods=['POST'])
def like_post(post_id):
    """Like a post (placeholder for future authentication implementation)."""
    # This is a placeholder for future authentication implementation
    return error_response('Authentication required', 401)

@post_bp.route('/<int:post_id>/like', methods=['DELETE'])
def unlike_post(post_id):
    """Unlike a post (placeholder for future authentication implementation)."""
    # This is a placeholder for future authentication implementation
    return error_response('Authentication required', 401)

@post_bp.route('/<int:post_id>/comments/', methods=['GET'])
def get_post_comments(post_id):
    """Get comments for a specific post."""
    try:
        post = Post.query.get_or_404(post_id)
        
        if not post.is_public:
            return error_response('Post not found', 404)
        
        # Get query parameters
        page = int(request.args.get('page', 1))
        per_page = min(int(request.args.get('per_page', 20)), 100)
        
        # Get top-level comments (no parent)
        query = Comment.query.filter_by(post_id=post_id, parent_id=None)
        query = query.order_by(Comment.created_at.desc())
        
        # Paginate results
        pagination = query.paginate(
            page=page, 
            per_page=per_page, 
            error_out=False
        )
        
        comments = pagination.items
        
        return success_response({
            'comments': [comment.to_dict() for comment in comments],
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
        logging.error(f"Error getting comments for post {post_id}: {e}")
        return error_response('Error retrieving comments', 500)

@post_bp.route('/<int:post_id>/comments/', methods=['POST'])
def create_comment():
    """Create a comment on a post (placeholder for future authentication implementation)."""
    # This is a placeholder for future authentication implementation
    return error_response('Authentication required', 401)

@post_bp.route('/<int:post_id>/comments/<int:comment_id>', methods=['PUT'])
def update_comment(post_id, comment_id):
    """Update a comment (placeholder for future authentication implementation)."""
    # This is a placeholder for future authentication implementation
    return error_response('Authentication required', 401)

@post_bp.route('/<int:post_id>/comments/<int:comment_id>', methods=['DELETE'])
def delete_comment(post_id, comment_id):
    """Delete a comment (placeholder for future authentication implementation)."""
    # This is a placeholder for future authentication implementation
    return error_response('Authentication required', 401)

@post_bp.route('/featured/', methods=['GET'])
def get_featured_posts():
    """Get featured posts."""
    try:
        posts = Post.query.filter_by(
            is_featured=True, 
            is_public=True
        ).order_by(Post.created_at.desc()).limit(10).all()
        
        return success_response({
            'posts': [post.to_dict() for post in posts]
        })
        
    except Exception as e:
        logging.error(f"Error getting featured posts: {e}")
        return error_response('Error retrieving featured posts', 500)

@post_bp.route('/feed/', methods=['GET'])
def get_feed():
    """Get social feed (placeholder for future implementation)."""
    # This is a placeholder for future feed algorithm implementation
    return error_response('Feature not implemented yet', 501)
