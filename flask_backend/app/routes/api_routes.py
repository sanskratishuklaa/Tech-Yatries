"""
Consolidated API routes for TechYatries Flask Backend.

This module contains all API endpoints in a single, clean file.
"""

from flask import Blueprint, jsonify, request
from app.models.db_models import User, UserRole, Monument, MonumentCategory, Post, Location, Like, Comment, Collection, Follow
from config.database import db
from app.utils.response_formatter import success_response, error_response
from app.utils.validators import validate_email, validate_password, validate_username
import logging
from datetime import datetime

# Create main API blueprint
api_bp = Blueprint('api', __name__)

# ============================================================================
# AUTHENTICATION ROUTES
# ============================================================================

@api_bp.route('/auth/register', methods=['POST'])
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

@api_bp.route('/auth/login', methods=['POST'])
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

@api_bp.route('/auth/logout', methods=['POST'])
def logout():
    """Logout user."""
    return success_response({'message': 'Logout successful'})

# ============================================================================
# USER ROUTES
# ============================================================================

@api_bp.route('/users', methods=['GET'])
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

@api_bp.route('/users/<int:user_id>', methods=['GET'])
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

@api_bp.route('/users/<int:user_id>/posts', methods=['GET'])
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

# ============================================================================
# MONUMENT ROUTES
# ============================================================================

@api_bp.route('/monuments', methods=['GET'])
def get_monuments():
    """Get all monuments with optional filtering."""
    try:
        # Get query parameters
        page = int(request.args.get('page', 1))
        per_page = min(int(request.args.get('per_page', 20)), 100)
        category = request.args.get('category')
        city = request.args.get('city')
        state = request.args.get('state')
        country = request.args.get('country')
        search = request.args.get('search', '').strip()
        featured_only = request.args.get('featured', 'false').lower() == 'true'
        
        # Build query
        query = Monument.query.filter_by(is_active=True)
        
        # Apply filters
        if category:
            try:
                category_enum = MonumentCategory(category)
                query = query.filter_by(category=category_enum)
            except ValueError:
                return error_response('Invalid category', 400)
        
        if city:
            query = query.join(Location).filter(Location.city.ilike(f'%{city}%'))
        
        if state:
            query = query.join(Location).filter(Location.state.ilike(f'%{state}%'))
        
        if country:
            query = query.join(Location).filter(Location.country.ilike(f'%{country}%'))
        
        if search:
            query = query.filter(
                Monument.name.ilike(f'%{search}%') |
                Monument.description.ilike(f'%{search}%')
            )
        
        if featured_only:
            query = query.filter_by(is_featured=True)
        
        # Order by rating and name
        query = query.order_by(Monument.rating.desc(), Monument.name.asc())
        
        # Paginate results
        pagination = query.paginate(
            page=page, 
            per_page=per_page, 
            error_out=False
        )
        
        monuments = pagination.items
        
        return success_response({
            'monuments': [monument.to_dict() for monument in monuments],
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
        logging.error(f"Error getting monuments: {e}")
        return error_response('Error retrieving monuments', 500)

@api_bp.route('/monuments/<int:monument_id>', methods=['GET'])
def get_monument(monument_id):
    """Get a specific monument by ID."""
    try:
        monument = Monument.query.get_or_404(monument_id)
        
        if not monument.is_active:
            return error_response('Monument not found', 404)
        
        return success_response({
            'monument': monument.to_dict()
        })
        
    except Exception as e:
        logging.error(f"Error getting monument {monument_id}: {e}")
        return error_response('Error retrieving monument', 500)

@api_bp.route('/monuments/categories', methods=['GET'])
def get_categories():
    """Get all monument categories."""
    try:
        categories = [category.value for category in MonumentCategory]
        
        return success_response({
            'categories': categories
        })
        
    except Exception as e:
        logging.error(f"Error getting categories: {e}")
        return error_response('Error retrieving categories', 500)

@api_bp.route('/monuments/featured', methods=['GET'])
def get_featured_monuments():
    """Get featured monuments."""
    try:
        monuments = Monument.query.filter_by(
            is_featured=True, 
            is_active=True
        ).order_by(Monument.rating.desc()).limit(10).all()
        
        return success_response({
            'monuments': [monument.to_dict() for monument in monuments]
        })
        
    except Exception as e:
        logging.error(f"Error getting featured monuments: {e}")
        return error_response('Error retrieving featured monuments', 500)

# ============================================================================
# POST ROUTES
# ============================================================================

@api_bp.route('/posts', methods=['GET'])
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

@api_bp.route('/posts/<int:post_id>', methods=['GET'])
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

@api_bp.route('/posts/<int:post_id>/comments', methods=['GET'])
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

@api_bp.route('/posts/featured', methods=['GET'])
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

# ============================================================================
# GENERAL ROUTES
# ============================================================================

@api_bp.route('/stats', methods=['GET'])
def get_stats():
    """Get application statistics."""
    try:
        stats = {
            'total_monuments': Monument.query.count(),
            'total_posts': Post.query.count(),
            'total_users': User.query.count(),
            'total_collections': Collection.query.count(),
            'featured_monuments': Monument.query.filter_by(is_featured=True).count(),
            'featured_posts': Post.query.filter_by(is_featured=True).count()
        }
        
        return success_response({
            'stats': stats
        })
    except Exception as e:
        logging.error(f"Error getting stats: {e}")
        return error_response('Error retrieving statistics', 500)

@api_bp.route('/search', methods=['GET'])
def search():
    """Search across monuments, posts, and users."""
    query = request.args.get('q', '').strip()
    category = request.args.get('category', 'all')
    limit = min(int(request.args.get('limit', 20)), 100)
    
    if not query:
        return error_response('Search query is required', 400)
    
    try:
        results = {
            'monuments': [],
            'posts': [],
            'users': []
        }
        
        if category in ['all', 'monuments']:
            monuments = Monument.query.filter(
                Monument.name.contains(query) | 
                Monument.description.contains(query)
            ).limit(limit).all()
            results['monuments'] = [monument.to_dict() for monument in monuments]
        
        if category in ['all', 'posts']:
            posts = Post.query.filter(
                Post.title.contains(query) | 
                Post.content.contains(query)
            ).limit(limit).all()
            results['posts'] = [post.to_dict() for post in posts]
        
        if category in ['all', 'users']:
            users = User.query.filter(
                User.username.contains(query) | 
                User.first_name.contains(query) |
                User.last_name.contains(query)
            ).limit(limit).all()
            results['users'] = [user.to_dict() for user in users]
        
        return success_response({
            'results': results,
            'query': query,
            'category': category,
            'total_results': sum(len(results[key]) for key in results)
        })
        
    except Exception as e:
        logging.error(f"Error in search: {e}")
        return error_response('Error performing search', 500)

@api_bp.route('/featured', methods=['GET'])
def get_featured():
    """Get featured monuments and posts."""
    try:
        featured_monuments = Monument.query.filter_by(
            is_featured=True, 
            is_active=True
        ).limit(6).all()
        
        featured_posts = Post.query.filter_by(
            is_featured=True, 
            is_public=True
        ).limit(6).all()
        
        return success_response({
            'monuments': [monument.to_dict() for monument in featured_monuments],
            'posts': [post.to_dict() for post in featured_posts]
        })
        
    except Exception as e:
        logging.error(f"Error getting featured content: {e}")
        return error_response('Error retrieving featured content', 500)
