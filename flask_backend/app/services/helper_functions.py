"""
Helper functions and services for TechYatries Flask Backend.

This module contains utility functions and business logic services.
"""

import os
import hashlib
import secrets
from datetime import datetime, timedelta
from werkzeug.utils import secure_filename
from flask import current_app
import logging

def generate_api_key():
    """Generate a secure API key."""
    return secrets.token_urlsafe(32)

def generate_secure_token():
    """Generate a secure token for password reset, etc."""
    return secrets.token_urlsafe(32)

def hash_file_content(file_content):
    """Generate hash for file content to detect duplicates."""
    return hashlib.sha256(file_content).hexdigest()

def allowed_file(filename):
    """Check if file extension is allowed."""
    if not filename:
        return False
    
    allowed_extensions = current_app.config.get('ALLOWED_EXTENSIONS', {'png', 'jpg', 'jpeg', 'gif', 'webp'})
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in allowed_extensions

def save_uploaded_file(file, folder='uploads'):
    """Save uploaded file to the specified folder."""
    try:
        if file and allowed_file(file.filename):
            # Generate secure filename
            filename = secure_filename(file.filename)
            timestamp = datetime.utcnow().strftime('%Y%m%d_%H%M%S')
            name, ext = os.path.splitext(filename)
            filename = f"{name}_{timestamp}{ext}"
            
            # Create folder if it doesn't exist
            upload_folder = os.path.join(current_app.root_path, folder)
            os.makedirs(upload_folder, exist_ok=True)
            
            # Save file
            file_path = os.path.join(upload_folder, filename)
            file.save(file_path)
            
            return {
                'success': True,
                'filename': filename,
                'file_path': file_path,
                'url': f"/{folder}/{filename}"
            }
        else:
            return {
                'success': False,
                'error': 'Invalid file type or no file provided'
            }
    except Exception as e:
        logging.error(f"Error saving file: {e}")
        return {
            'success': False,
            'error': 'Error saving file'
        }

def delete_file(file_path):
    """Delete a file from the filesystem."""
    try:
        if os.path.exists(file_path):
            os.remove(file_path)
            return True
        return False
    except Exception as e:
        logging.error(f"Error deleting file {file_path}: {e}")
        return False

def format_file_size(size_bytes):
    """Format file size in human readable format."""
    if size_bytes == 0:
        return "0 B"
    
    size_names = ["B", "KB", "MB", "GB", "TB"]
    i = 0
    while size_bytes >= 1024 and i < len(size_names) - 1:
        size_bytes /= 1024.0
        i += 1
    
    return f"{size_bytes:.1f} {size_names[i]}"

def validate_image_dimensions(file_path, max_width=4000, max_height=4000):
    """Validate image dimensions."""
    try:
        from PIL import Image
        
        with Image.open(file_path) as img:
            width, height = img.size
            
            if width > max_width or height > max_height:
                return {
                    'valid': False,
                    'error': f'Image dimensions {width}x{height} exceed maximum allowed {max_width}x{max_height}'
                }
            
            return {
                'valid': True,
                'dimensions': {'width': width, 'height': height}
            }
    except Exception as e:
        logging.error(f"Error validating image dimensions: {e}")
        return {
            'valid': False,
            'error': 'Error validating image dimensions'
        }

def generate_thumbnail(file_path, thumbnail_size=(300, 300)):
    """Generate thumbnail for an image."""
    try:
        from PIL import Image
        
        with Image.open(file_path) as img:
            # Convert to RGB if necessary
            if img.mode in ('RGBA', 'LA', 'P'):
                img = img.convert('RGB')
            
            # Create thumbnail
            img.thumbnail(thumbnail_size, Image.Resampling.LANCZOS)
            
            # Generate thumbnail filename
            name, ext = os.path.splitext(file_path)
            thumbnail_path = f"{name}_thumb{ext}"
            
            # Save thumbnail
            img.save(thumbnail_path, 'JPEG', quality=85)
            
            return {
                'success': True,
                'thumbnail_path': thumbnail_path
            }
    except Exception as e:
        logging.error(f"Error generating thumbnail: {e}")
        return {
            'success': False,
            'error': 'Error generating thumbnail'
        }

def clean_old_files(folder, days_old=30):
    """Clean old files from a folder."""
    try:
        folder_path = os.path.join(current_app.root_path, folder)
        
        if not os.path.exists(folder_path):
            return {'success': True, 'deleted_count': 0}
        
        cutoff_date = datetime.utcnow() - timedelta(days=days_old)
        deleted_count = 0
        
        for filename in os.listdir(folder_path):
            file_path = os.path.join(folder_path, filename)
            
            if os.path.isfile(file_path):
                file_time = datetime.fromtimestamp(os.path.getctime(file_path))
                
                if file_time < cutoff_date:
                    os.remove(file_path)
                    deleted_count += 1
        
        return {
            'success': True,
            'deleted_count': deleted_count
        }
    except Exception as e:
        logging.error(f"Error cleaning old files: {e}")
        return {
            'success': False,
            'error': 'Error cleaning old files'
        }

def send_email(to_email, subject, body, html_body=None):
    """Send email (placeholder for future implementation)."""
    # This is a placeholder for future email implementation
    logging.info(f"Email would be sent to {to_email}: {subject}")
    return {
        'success': True,
        'message': 'Email sent successfully (placeholder)'
    }

def log_user_activity(user_id, activity, details=None):
    """Log user activity for analytics."""
    try:
        activity_log = {
            'user_id': user_id,
            'activity': activity,
            'details': details or {},
            'timestamp': datetime.utcnow().isoformat(),
            'ip_address': None  # Would be populated from request context
        }
        
        logging.info(f"User activity: {activity_log}")
        return True
    except Exception as e:
        logging.error(f"Error logging user activity: {e}")
        return False

def calculate_distance(lat1, lon1, lat2, lon2):
    """Calculate distance between two coordinates in kilometers."""
    try:
        from math import radians, cos, sin, asin, sqrt
        
        # Convert decimal degrees to radians
        lat1, lon1, lat2, lon2 = map(radians, [lat1, lon1, lat2, lon2])
        
        # Haversine formula
        dlat = lat2 - lat1
        dlon = lon2 - lon1
        a = sin(dlat/2)**2 + cos(lat1) * cos(lat2) * sin(dlon/2)**2
        c = 2 * asin(sqrt(a))
        
        # Radius of earth in kilometers
        r = 6371
        
        return c * r
    except Exception as e:
        logging.error(f"Error calculating distance: {e}")
        return None

def format_currency(amount, currency='USD'):
    """Format currency amount."""
    try:
        if currency == 'USD':
            return f"${amount:.2f}"
        elif currency == 'EUR':
            return f"€{amount:.2f}"
        elif currency == 'INR':
            return f"₹{amount:.2f}"
        else:
            return f"{amount:.2f} {currency}"
    except Exception as e:
        logging.error(f"Error formatting currency: {e}")
        return f"{amount:.2f}"

def generate_slug(text):
    """Generate URL-friendly slug from text."""
    try:
        import re
        
        # Convert to lowercase and replace spaces with hyphens
        slug = text.lower()
        slug = re.sub(r'[^\w\s-]', '', slug)
        slug = re.sub(r'[-\s]+', '-', slug)
        slug = slug.strip('-')
        
        return slug
    except Exception as e:
        logging.error(f"Error generating slug: {e}")
        return text.lower().replace(' ', '-')

def validate_coordinates(latitude, longitude):
    """Validate latitude and longitude coordinates."""
    try:
        lat = float(latitude)
        lon = float(longitude)
        
        if -90 <= lat <= 90 and -180 <= lon <= 180:
            return {
                'valid': True,
                'latitude': lat,
                'longitude': lon
            }
        else:
            return {
                'valid': False,
                'error': 'Invalid coordinates: latitude must be between -90 and 90, longitude between -180 and 180'
            }
    except (ValueError, TypeError):
        return {
            'valid': False,
            'error': 'Invalid coordinate format'
        }
