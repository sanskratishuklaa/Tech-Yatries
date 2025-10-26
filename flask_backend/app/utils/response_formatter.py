"""
Response formatting utilities for TechYatries Flask Backend.

This module provides standardized response formatting functions.
"""

from flask import jsonify
from datetime import datetime

def success_response(data=None, message="Success", status_code=200, meta=None):
    """
    Create a standardized success response.
    
    Args:
        data: Response data
        message: Success message
        status_code: HTTP status code
        meta: Additional metadata
    
    Returns:
        Flask JSON response
    """
    response = {
        'success': True,
        'message': message,
        'timestamp': datetime.utcnow().isoformat()
    }
    
    if data is not None:
        response['data'] = data
    
    if meta is not None:
        response['meta'] = meta
    
    return jsonify(response), status_code

def error_response(message="Error", status_code=400, error_code=None, details=None):
    """
    Create a standardized error response.
    
    Args:
        message: Error message
        status_code: HTTP status code
        error_code: Custom error code
        details: Additional error details
    
    Returns:
        Flask JSON response
    """
    response = {
        'success': False,
        'message': message,
        'timestamp': datetime.utcnow().isoformat()
    }
    
    if error_code:
        response['error_code'] = error_code
    
    if details:
        response['details'] = details
    
    return jsonify(response), status_code

def validation_error_response(errors, message="Validation failed"):
    """
    Create a standardized validation error response.
    
    Args:
        errors: List of validation errors
        message: Error message
    
    Returns:
        Flask JSON response
    """
    return error_response(
        message=message,
        status_code=422,
        error_code='VALIDATION_ERROR',
        details={'errors': errors}
    )

def not_found_response(resource="Resource", message=None):
    """
    Create a standardized not found response.
    
    Args:
        resource: Name of the resource
        message: Custom message
    
    Returns:
        Flask JSON response
    """
    if not message:
        message = f"{resource} not found"
    
    return error_response(
        message=message,
        status_code=404,
        error_code='NOT_FOUND'
    )

def unauthorized_response(message="Unauthorized"):
    """
    Create a standardized unauthorized response.
    
    Args:
        message: Error message
    
    Returns:
        Flask JSON response
    """
    return error_response(
        message=message,
        status_code=401,
        error_code='UNAUTHORIZED'
    )

def forbidden_response(message="Forbidden"):
    """
    Create a standardized forbidden response.
    
    Args:
        message: Error message
    
    Returns:
        Flask JSON response
    """
    return error_response(
        message=message,
        status_code=403,
        error_code='FORBIDDEN'
    )

def conflict_response(message="Resource already exists"):
    """
    Create a standardized conflict response.
    
    Args:
        message: Error message
    
    Returns:
        Flask JSON response
    """
    return error_response(
        message=message,
        status_code=409,
        error_code='CONFLICT'
    )

def server_error_response(message="Internal server error"):
    """
    Create a standardized server error response.
    
    Args:
        message: Error message
    
    Returns:
        Flask JSON response
    """
    return error_response(
        message=message,
        status_code=500,
        error_code='INTERNAL_ERROR'
    )

def paginated_response(data, pagination_info, message="Success"):
    """
    Create a standardized paginated response.
    
    Args:
        data: List of items
        pagination_info: Pagination metadata
        message: Success message
    
    Returns:
        Flask JSON response
    """
    return success_response(
        data=data,
        message=message,
        meta={
            'pagination': pagination_info
        }
    )

def created_response(data=None, message="Resource created successfully"):
    """
    Create a standardized created response.
    
    Args:
        data: Created resource data
        message: Success message
    
    Returns:
        Flask JSON response
    """
    return success_response(
        data=data,
        message=message,
        status_code=201
    )

def updated_response(data=None, message="Resource updated successfully"):
    """
    Create a standardized updated response.
    
    Args:
        data: Updated resource data
        message: Success message
    
    Returns:
        Flask JSON response
    """
    return success_response(
        data=data,
        message=message,
        status_code=200
    )

def deleted_response(message="Resource deleted successfully"):
    """
    Create a standardized deleted response.
    
    Args:
        message: Success message
    
    Returns:
        Flask JSON response
    """
    return success_response(
        data=None,
        message=message,
        status_code=200
    )

def no_content_response():
    """
    Create a standardized no content response.
    
    Returns:
        Flask JSON response
    """
    return '', 204
