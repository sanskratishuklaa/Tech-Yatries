# Class and Function Reference

## 📚 Overview

This document provides detailed documentation for all classes, functions, and modules in the TechYatries Flask Backend. Each component is documented with its purpose, parameters, return values, and usage examples.

## 🏗️ Application Factory

### `create_app()` Function

**Location**: `app/__init__.py`

**Purpose**: Creates and configures the Flask application instance using the application factory pattern.

**Parameters**: None

**Returns**: `Flask` - Configured Flask application instance

**Description**: This function serves as the central orchestrator for the Flask application. It initializes all components, configures the database, sets up logging, registers blueprints, and creates database tables.

**Code Example**:
```python
def create_app():
    app = Flask(__name__)
    
    # Load configuration
    app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'dev-secret-key-change-in-production')
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    app.config['JSON_SORT_KEYS'] = False
    
    # Initialize database
    init_db(app)
    
    # Setup logging
    setup_logging(app)
    
    # Register API blueprint
    app.register_blueprint(api_bp, url_prefix='/api')
    
    # Health check endpoint
    @app.route('/health')
    def health_check():
        return {
            'status': 'healthy',
            'message': 'TechYatries Flask Backend is running',
            'version': '1.0.0'
        }
    
    # Create database tables
    with app.app_context():
        try:
            db.create_all()
            app.logger.info("Database tables created successfully")
        except Exception as e:
            app.logger.error(f"Error creating database tables: {e}")
    
    return app
```

## 🗄️ Database Models

### User Class

**Location**: `app/models/db_models.py`

**Purpose**: Represents user accounts with authentication and profile information.

**Key Methods**:

#### `set_password(password)`
**Purpose**: Hash and set user password.

**Parameters**:
- `password` (str): Plain text password

**Returns**: None

**Description**: Uses Werkzeug's `generate_password_hash` to securely hash the password before storing.

**Code Example**:
```python
user = User(username='johndoe', email='john@example.com')
user.set_password('securepassword123')
```

#### `check_password(password)`
**Purpose**: Verify password against stored hash.

**Parameters**:
- `password` (str): Plain text password to verify

**Returns**: `bool` - True if password matches, False otherwise

**Description**: Uses Werkzeug's `check_password_hash` to verify the provided password against the stored hash.

**Code Example**:
```python
if user.check_password('provided_password'):
    print("Password is correct")
else:
    print("Password is incorrect")
```

#### `to_dict()`
**Purpose**: Convert user object to dictionary for JSON serialization.

**Parameters**: None

**Returns**: `dict` - User data as dictionary

**Description**: Serializes the user object to a dictionary format suitable for API responses.

**Code Example**:
```python
user_data = user.to_dict()
# Returns: {
#     'id': 1,
#     'username': 'johndoe',
#     'email': 'john@example.com',
#     'first_name': 'John',
#     'last_name': 'Doe',
#     'role': 'user',
#     'is_active': True,
#     'is_verified': False,
#     'created_at': '2024-12-19T10:30:00.000Z'
# }
```

### Monument Class

**Location**: `app/models/db_models.py`

**Purpose**: Represents historical and cultural monuments with detailed information.

**Key Methods**:

#### `to_dict()`
**Purpose**: Convert monument object to dictionary for JSON serialization.

**Parameters**: None

**Returns**: `dict` - Monument data as dictionary

**Description**: Serializes the monument object including related location data.

**Code Example**:
```python
monument_data = monument.to_dict()
# Returns: {
#     'id': 1,
#     'name': 'Taj Mahal',
#     'description': 'A white marble mausoleum...',
#     'category': 'historical',
#     'location': {
#         'id': 1,
#         'name': 'Taj Mahal',
#         'city': 'Agra',
#         'state': 'Uttar Pradesh',
#         'country': 'India'
#     },
#     'rating': 4.8,
#     'is_featured': True
# }
```

### Post Class

**Location**: `app/models/db_models.py`

**Purpose**: Represents user-generated content and social feed posts.

**Key Methods**:

#### `to_dict()`
**Purpose**: Convert post object to dictionary for JSON serialization.

**Parameters**: None

**Returns**: `dict` - Post data as dictionary

**Description**: Serializes the post object including author, monument, and engagement data.

**Code Example**:
```python
post_data = post.to_dict()
# Returns: {
#     'id': 1,
#     'title': 'Amazing Taj Mahal Experience',
#     'content': 'Visited the Taj Mahal today...',
#     'author': {
#         'id': 1,
#         'username': 'johndoe',
#         'first_name': 'John'
#     },
#     'monument': {
#         'id': 1,
#         'name': 'Taj Mahal'
#     },
#     'likes_count': 15,
#     'comments_count': 3
# }
```

## 🔧 Database Configuration

### `init_db(app)` Function

**Location**: `config/database.py`

**Purpose**: Initialize database connection with the Flask application.

**Parameters**:
- `app` (Flask): Flask application instance

**Returns**: None

**Description**: Configures SQLAlchemy with MySQL connection using environment variables and sets up connection pooling.

**Code Example**:
```python
from config.database import init_db

app = Flask(__name__)
init_db(app)
```

### `get_db_connection()` Function

**Location**: `config/database.py`

**Purpose**: Get database connection for direct queries.

**Parameters**: None

**Returns**: Database connection object

**Description**: Provides direct access to the database engine for custom queries.

**Code Example**:
```python
from config.database import get_db_connection

conn = get_db_connection()
result = conn.execute("SELECT COUNT(*) FROM users")
count = result.scalar()
conn.close()
```

## 🛠️ Utility Functions

### Validation Functions

**Location**: `app/utils/validators.py`

#### `validate_email(email)`
**Purpose**: Validate email address format.

**Parameters**:
- `email` (str): Email address to validate

**Returns**: `bool` - True if valid, False otherwise

**Description**: Uses regex pattern to validate email format.

**Code Example**:
```python
from app.utils.validators import validate_email

if validate_email("user@example.com"):
    print("Valid email")
else:
    print("Invalid email")
```

#### `validate_password(password)`
**Purpose**: Validate password strength.

**Parameters**:
- `password` (str): Password to validate

**Returns**: `bool` - True if valid, False otherwise

**Description**: Ensures password is at least 8 characters with letters and numbers.

**Code Example**:
```python
from app.utils.validators import validate_password

if validate_password("password123"):
    print("Valid password")
else:
    print("Password must be at least 8 characters with letters and numbers")
```

#### `validate_username(username)`
**Purpose**: Validate username format.

**Parameters**:
- `username` (str): Username to validate

**Returns**: `bool` - True if valid, False otherwise

**Description**: Ensures username is 3-30 characters with alphanumeric characters, underscores, and hyphens.

**Code Example**:
```python
from app.utils.validators import validate_username

if validate_username("johndoe123"):
    print("Valid username")
else:
    print("Invalid username format")
```

### Response Formatting Functions

**Location**: `app/utils/response_formatter.py`

#### `success_response(data, message, status_code, meta)`
**Purpose**: Create standardized success response.

**Parameters**:
- `data` (any): Response data
- `message` (str): Success message
- `status_code` (int): HTTP status code
- `meta` (dict): Additional metadata

**Returns**: `tuple` - (JSON response, status code)

**Description**: Creates consistent success response format for all API endpoints.

**Code Example**:
```python
from app.utils.response_formatter import success_response

return success_response(
    data={'user': user.to_dict()},
    message='User created successfully',
    status_code=201
)
```

#### `error_response(message, status_code, error_code, details)`
**Purpose**: Create standardized error response.

**Parameters**:
- `message` (str): Error message
- `status_code` (int): HTTP status code
- `error_code` (str): Custom error code
- `details` (dict): Additional error details

**Returns**: `tuple` - (JSON response, status code)

**Description**: Creates consistent error response format for all API endpoints.

**Code Example**:
```python
from app.utils.response_formatter import error_response

return error_response(
    message='User not found',
    status_code=404,
    error_code='USER_NOT_FOUND'
)
```

### Logging Functions

**Location**: `app/utils/logs.py`

#### `setup_logging(app)`
**Purpose**: Setup application logging configuration.

**Parameters**:
- `app` (Flask): Flask application instance

**Returns**: None

**Description**: Configures file-based logging with rotation for general and error logs.

**Code Example**:
```python
from app.utils.logs import setup_logging

app = Flask(__name__)
setup_logging(app)
```

#### `log_user_activity(user_id, activity, details)`
**Purpose**: Log user activity for analytics.

**Parameters**:
- `user_id` (int): User ID
- `activity` (str): Activity description
- `details` (dict): Additional details

**Returns**: `bool` - True if logged successfully

**Description**: Logs user activities for analytics and monitoring.

**Code Example**:
```python
from app.utils.logs import log_user_activity

log_user_activity(
    user_id=1,
    activity='post_created',
    details={'post_id': 123, 'monument_id': 456}
)
```

## 🔧 Service Functions

**Location**: `app/services/helper_functions.py`

### File Processing Functions

#### `save_uploaded_file(file, folder)`
**Purpose**: Save uploaded file to specified folder.

**Parameters**:
- `file` (FileStorage): Uploaded file object
- `folder` (str): Target folder name

**Returns**: `dict` - Result with success status and file information

**Description**: Securely saves uploaded files with timestamped filenames.

**Code Example**:
```python
from app.services.helper_functions import save_uploaded_file

result = save_uploaded_file(uploaded_file, 'uploads')
if result['success']:
    print(f"File saved: {result['filename']}")
else:
    print(f"Error: {result['error']}")
```

#### `generate_thumbnail(file_path, thumbnail_size)`
**Purpose**: Generate thumbnail for image file.

**Parameters**:
- `file_path` (str): Path to image file
- `thumbnail_size` (tuple): Thumbnail dimensions (width, height)

**Returns**: `dict` - Result with success status and thumbnail path

**Description**: Creates thumbnail image using Pillow library.

**Code Example**:
```python
from app.services.helper_functions import generate_thumbnail

result = generate_thumbnail('uploads/image.jpg', (300, 300))
if result['success']:
    print(f"Thumbnail created: {result['thumbnail_path']}")
```

### Validation Functions

#### `validate_coordinates(latitude, longitude)`
**Purpose**: Validate latitude and longitude coordinates.

**Parameters**:
- `latitude` (float): Latitude value
- `longitude` (float): Longitude value

**Returns**: `dict` - Validation result with coordinates or error

**Description**: Validates geographic coordinates are within valid ranges.

**Code Example**:
```python
from app.services.helper_functions import validate_coordinates

result = validate_coordinates(27.1751, 78.0421)
if result['valid']:
    print(f"Valid coordinates: {result['latitude']}, {result['longitude']}")
else:
    print(f"Invalid coordinates: {result['error']}")
```

#### `calculate_distance(lat1, lon1, lat2, lon2)`
**Purpose**: Calculate distance between two coordinates.

**Parameters**:
- `lat1` (float): First latitude
- `lon1` (float): First longitude
- `lat2` (float): Second latitude
- `lon2` (float): Second longitude

**Returns**: `float` - Distance in kilometers

**Description**: Uses Haversine formula to calculate great-circle distance.

**Code Example**:
```python
from app.services.helper_functions import calculate_distance

distance = calculate_distance(27.1751, 78.0421, 28.6562, 77.2410)
print(f"Distance: {distance:.2f} km")
```

### Utility Functions

#### `generate_api_key()`
**Purpose**: Generate secure API key.

**Parameters**: None

**Returns**: `str` - Secure random API key

**Description**: Generates cryptographically secure random API key.

**Code Example**:
```python
from app.services.helper_functions import generate_api_key

api_key = generate_api_key()
print(f"API Key: {api_key}")
```

#### `format_currency(amount, currency)`
**Purpose**: Format currency amount.

**Parameters**:
- `amount` (float): Amount to format
- `currency` (str): Currency code

**Returns**: `str` - Formatted currency string

**Description**: Formats currency amount with appropriate symbol.

**Code Example**:
```python
from app.services.helper_functions import format_currency

formatted = format_currency(50.0, 'USD')
print(formatted)  # Output: $50.00
```

## 🔧 Configuration Functions

**Location**: `app/utils/config_loader.py`

#### `load_config()`
**Purpose**: Load configuration from environment variables.

**Parameters**: None

**Returns**: Configuration class

**Description**: Loads appropriate configuration class based on environment.

**Code Example**:
```python
from app.utils.config_loader import load_config

config = load_config()
print(f"Environment: {config.__name__}")
```

#### `get_database_url()`
**Purpose**: Get database URL from environment variables.

**Parameters**: None

**Returns**: `str` - Database connection URL

**Description**: Constructs MySQL connection URL from environment variables.

**Code Example**:
```python
from app.utils.config_loader import get_database_url

db_url = get_database_url()
print(f"Database URL: {db_url}")
```

## 🧪 Testing Functions

**Location**: `test_backend.py`

#### `test_imports()`
**Purpose**: Test that all modules can be imported successfully.

**Parameters**: None

**Returns**: `bool` - True if all imports successful

**Description**: Validates that all required modules can be imported without errors.

**Code Example**:
```python
from test_backend import test_imports

if test_imports():
    print("All imports successful")
else:
    print("Import errors detected")
```

#### `test_app_creation()`
**Purpose**: Test that Flask app can be created.

**Parameters**: None

**Returns**: `bool` - True if app creation successful

**Description**: Validates that the Flask application can be created and configured.

**Code Example**:
```python
from test_backend import test_app_creation

if test_app_creation():
    print("App creation successful")
else:
    print("App creation failed")
```

## 📊 Database Initialization

**Location**: `init_database.py`

#### `init_database()`
**Purpose**: Initialize database with tables and sample data.

**Parameters**: None

**Returns**: `bool` - True if initialization successful

**Description**: Creates database tables and populates with sample data for development.

**Code Example**:
```python
from init_database import init_database

if init_database():
    print("Database initialized successfully")
else:
    print("Database initialization failed")
```

## 🔍 Usage Patterns

### Common Usage Patterns

#### User Registration
```python
# Create new user
user = User(
    username='johndoe',
    email='john@example.com',
    first_name='John',
    last_name='Doe'
)
user.set_password('password123')
db.session.add(user)
db.session.commit()
```

#### Monument Search
```python
# Search monuments by name
monuments = Monument.query.filter(
    Monument.name.contains('taj')
).all()

# Get featured monuments
featured = Monument.query.filter_by(
    is_featured=True,
    is_active=True
).all()
```

#### Post Creation
```python
# Create new post
post = Post(
    title='Amazing Experience',
    content='Visited the monument today...',
    user_id=user.id,
    monument_id=monument.id
)
db.session.add(post)
db.session.commit()
```

#### API Response
```python
# Return success response
return success_response(
    data={'monument': monument.to_dict()},
    message='Monument retrieved successfully'
)

# Return error response
return error_response(
    message='Monument not found',
    status_code=404
)
```

This comprehensive reference provides detailed documentation for all major classes and functions in the TechYatries Flask Backend, enabling developers to understand and effectively use the codebase.
