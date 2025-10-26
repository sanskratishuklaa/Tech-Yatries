"""
Logging configuration for TechYatries Flask Backend.

This module sets up application logging with proper formatting and handlers.
"""

import os
import logging
from logging.handlers import RotatingFileHandler
from datetime import datetime

def setup_logging(app):
    """
    Setup application logging configuration.
    
    Args:
        app: Flask application instance
    """
    if not app.debug and not app.testing:
        # Create logs directory if it doesn't exist
        if not os.path.exists('logs'):
            os.mkdir('logs')
        
        # Setup file logging
        file_handler = RotatingFileHandler(
            'logs/techyatries.log',
            maxBytes=10240000,  # 10MB
            backupCount=10
        )
        
        file_handler.setFormatter(logging.Formatter(
            '%(asctime)s %(levelname)s: %(message)s [in %(pathname)s:%(lineno)d]'
        ))
        
        file_handler.setLevel(logging.INFO)
        app.logger.addHandler(file_handler)
        
        # Setup error file logging
        error_handler = RotatingFileHandler(
            'logs/techyatries_errors.log',
            maxBytes=10240000,  # 10MB
            backupCount=10
        )
        
        error_handler.setFormatter(logging.Formatter(
            '%(asctime)s %(levelname)s: %(message)s [in %(pathname)s:%(lineno)d]'
        ))
        
        error_handler.setLevel(logging.ERROR)
        app.logger.addHandler(error_handler)
        
        app.logger.setLevel(logging.INFO)
        app.logger.info('TechYatries Flask Backend startup')

def log_request_info(request):
    """
    Log request information for debugging.
    
    Args:
        request: Flask request object
    """
    logging.info(f"Request: {request.method} {request.url}")
    logging.info(f"Remote Address: {request.remote_addr}")
    logging.info(f"User Agent: {request.headers.get('User-Agent', 'Unknown')}")

def log_error(error, request=None):
    """
    Log error information.
    
    Args:
        error: Exception object
        request: Flask request object (optional)
    """
    if request:
        logging.error(f"Error in {request.method} {request.url}: {str(error)}")
    else:
        logging.error(f"Error: {str(error)}")

def log_user_activity(user_id, activity, details=None):
    """
    Log user activity for analytics.
    
    Args:
        user_id: User ID
        activity: Activity description
        details: Additional details (optional)
    """
    activity_log = {
        'user_id': user_id,
        'activity': activity,
        'details': details or {},
        'timestamp': datetime.utcnow().isoformat()
    }
    
    logging.info(f"User Activity: {activity_log}")

def log_api_call(endpoint, method, status_code, response_time=None):
    """
    Log API call information.
    
    Args:
        endpoint: API endpoint
        method: HTTP method
        status_code: Response status code
        response_time: Response time in milliseconds (optional)
    """
    log_data = {
        'endpoint': endpoint,
        'method': method,
        'status_code': status_code,
        'timestamp': datetime.utcnow().isoformat()
    }
    
    if response_time:
        log_data['response_time_ms'] = response_time
    
    logging.info(f"API Call: {log_data}")

def log_database_operation(operation, table, record_id=None, user_id=None):
    """
    Log database operation for auditing.
    
    Args:
        operation: Database operation (INSERT, UPDATE, DELETE)
        table: Database table name
        record_id: Record ID (optional)
        user_id: User ID (optional)
    """
    log_data = {
        'operation': operation,
        'table': table,
        'timestamp': datetime.utcnow().isoformat()
    }
    
    if record_id:
        log_data['record_id'] = record_id
    
    if user_id:
        log_data['user_id'] = user_id
    
    logging.info(f"Database Operation: {log_data}")

def log_security_event(event_type, details, severity='INFO'):
    """
    Log security-related events.
    
    Args:
        event_type: Type of security event
        details: Event details
        severity: Log severity level
    """
    security_log = {
        'event_type': event_type,
        'details': details,
        'severity': severity,
        'timestamp': datetime.utcnow().isoformat()
    }
    
    if severity == 'ERROR':
        logging.error(f"Security Event: {security_log}")
    elif severity == 'WARNING':
        logging.warning(f"Security Event: {security_log}")
    else:
        logging.info(f"Security Event: {security_log}")

def log_performance_metric(metric_name, value, unit='ms'):
    """
    Log performance metrics.
    
    Args:
        metric_name: Name of the metric
        value: Metric value
        unit: Unit of measurement
    """
    performance_log = {
        'metric_name': metric_name,
        'value': value,
        'unit': unit,
        'timestamp': datetime.utcnow().isoformat()
    }
    
    logging.info(f"Performance Metric: {performance_log}")

def get_logger(name):
    """
    Get a logger instance for a specific module.
    
    Args:
        name: Logger name (usually __name__)
    
    Returns:
        Logger instance
    """
    return logging.getLogger(name)
