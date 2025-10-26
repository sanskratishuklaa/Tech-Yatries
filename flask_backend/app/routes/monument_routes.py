"""
Monument routes for TechYatries Flask Backend.

This module handles monument CRUD operations and related endpoints.
"""

from flask import Blueprint, jsonify, request
from app.models.db_models import Monument, Location, MonumentCategory
from config.database import db
from app.utils.response_formatter import success_response, error_response
import logging

# Create blueprint
monument_bp = Blueprint('monuments', __name__)

@monument_bp.route('/', methods=['GET'])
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

@monument_bp.route('/<int:monument_id>', methods=['GET'])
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

@monument_bp.route('/', methods=['POST'])
def create_monument():
    """Create a new monument (placeholder for future admin implementation)."""
    # This is a placeholder for future admin implementation
    return error_response('Feature not implemented yet', 501)

@monument_bp.route('/<int:monument_id>', methods=['PUT'])
def update_monument(monument_id):
    """Update a monument (placeholder for future admin implementation)."""
    # This is a placeholder for future admin implementation
    return error_response('Feature not implemented yet', 501)

@monument_bp.route('/<int:monument_id>', methods=['DELETE'])
def delete_monument(monument_id):
    """Delete a monument (placeholder for future admin implementation)."""
    # This is a placeholder for future admin implementation
    return error_response('Feature not implemented yet', 501)

@monument_bp.route('/categories/', methods=['GET'])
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

@monument_bp.route('/locations/', methods=['GET'])
def get_locations():
    """Get all unique locations."""
    try:
        locations = Location.query.distinct().all()
        
        return success_response({
            'locations': [location.to_dict() for location in locations]
        })
        
    except Exception as e:
        logging.error(f"Error getting locations: {e}")
        return error_response('Error retrieving locations', 500)

@monument_bp.route('/featured/', methods=['GET'])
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

@monument_bp.route('/nearby/', methods=['GET'])
def get_nearby_monuments():
    """Get monuments near a location (placeholder for future implementation)."""
    # This is a placeholder for future geospatial implementation
    return error_response('Feature not implemented yet', 501)
