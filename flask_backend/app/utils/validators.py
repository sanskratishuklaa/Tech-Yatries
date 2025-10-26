"""
Validation utilities for TechYatries Flask Backend.

This module provides input validation functions.
"""

import re
from datetime import datetime

def validate_email(email):
    """Validate email address format."""
    if not email or not isinstance(email, str):
        return False
    
    # Basic email regex pattern
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email.strip()) is not None

def validate_password(password):
    """Validate password strength."""
    if not password or not isinstance(password, str):
        return False
    
    # Password must be at least 8 characters long
    if len(password) < 8:
        return False
    
    # Password must contain at least one letter and one number
    has_letter = re.search(r'[a-zA-Z]', password)
    has_number = re.search(r'\d', password)
    
    return has_letter is not None and has_number is not None

def validate_username(username):
    """Validate username format."""
    if not username or not isinstance(username, str):
        return False
    
    username = username.strip()
    
    # Username must be 3-30 characters long
    if len(username) < 3 or len(username) > 30:
        return False
    
    # Username can only contain letters, numbers, underscores, and hyphens
    pattern = r'^[a-zA-Z0-9_-]+$'
    return re.match(pattern, username) is not None

def validate_phone(phone):
    """Validate phone number format."""
    if not phone or not isinstance(phone, str):
        return False
    
    # Remove all non-digit characters
    digits_only = re.sub(r'\D', '', phone)
    
    # Phone number should have 10-15 digits
    return 10 <= len(digits_only) <= 15

def validate_url(url):
    """Validate URL format."""
    if not url or not isinstance(url, str):
        return False
    
    # Basic URL regex pattern
    pattern = r'^https?://[^\s/$.?#].[^\s]*$'
    return re.match(pattern, url.strip()) is not None

def validate_date(date_string, format='%Y-%m-%d'):
    """Validate date string format."""
    if not date_string or not isinstance(date_string, str):
        return False
    
    try:
        datetime.strptime(date_string.strip(), format)
        return True
    except ValueError:
        return False

def validate_datetime(datetime_string, format='%Y-%m-%d %H:%M:%S'):
    """Validate datetime string format."""
    if not datetime_string or not isinstance(datetime_string, str):
        return False
    
    try:
        datetime.strptime(datetime_string.strip(), format)
        return True
    except ValueError:
        return False

def validate_coordinates(latitude, longitude):
    """Validate latitude and longitude coordinates."""
    try:
        lat = float(latitude)
        lon = float(longitude)
        
        return -90 <= lat <= 90 and -180 <= lon <= 180
    except (ValueError, TypeError):
        return False

def validate_file_extension(filename, allowed_extensions):
    """Validate file extension."""
    if not filename or not isinstance(filename, str):
        return False
    
    if not allowed_extensions:
        return True
    
    # Get file extension
    if '.' not in filename:
        return False
    
    extension = filename.rsplit('.', 1)[1].lower()
    return extension in allowed_extensions

def validate_file_size(file_size, max_size_bytes):
    """Validate file size."""
    if not isinstance(file_size, (int, float)):
        return False
    
    return 0 <= file_size <= max_size_bytes

def validate_pagination_params(page, per_page, max_per_page=100):
    """Validate pagination parameters."""
    try:
        page = int(page)
        per_page = int(per_page)
        
        return page >= 1 and 1 <= per_page <= max_per_page
    except (ValueError, TypeError):
        return False

def validate_search_query(query, min_length=1, max_length=100):
    """Validate search query."""
    if not query or not isinstance(query, str):
        return False
    
    query = query.strip()
    return min_length <= len(query) <= max_length

def sanitize_input(text):
    """Sanitize user input by removing potentially harmful characters."""
    if not text or not isinstance(text, str):
        return ''
    
    # Remove HTML tags
    text = re.sub(r'<[^>]+>', '', text)
    
    # Remove script tags and their content
    text = re.sub(r'<script.*?</script>', '', text, flags=re.IGNORECASE | re.DOTALL)
    
    # Remove potentially harmful characters
    text = re.sub(r'[<>"\']', '', text)
    
    return text.strip()

def validate_json_structure(data, required_fields, optional_fields=None):
    """Validate JSON data structure."""
    if not isinstance(data, dict):
        return False, "Data must be a dictionary"
    
    # Check required fields
    for field in required_fields:
        if field not in data:
            return False, f"Missing required field: {field}"
    
    # Check for unexpected fields
    all_fields = set(required_fields)
    if optional_fields:
        all_fields.update(optional_fields)
    
    unexpected_fields = set(data.keys()) - all_fields
    if unexpected_fields:
        return False, f"Unexpected fields: {', '.join(unexpected_fields)}"
    
    return True, "Valid structure"

def validate_enum_value(value, enum_class):
    """Validate if value is a valid enum value."""
    if not value:
        return False
    
    try:
        if isinstance(value, str):
            # Try to get enum by value
            return any(e.value == value for e in enum_class)
        else:
            # Check if value is an enum instance
            return isinstance(value, enum_class)
    except (ValueError, TypeError):
        return False
