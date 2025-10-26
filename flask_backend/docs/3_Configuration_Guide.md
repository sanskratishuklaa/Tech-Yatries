# Configuration Guide

## ⚙️ Overview

The TechYatries Flask Backend uses a comprehensive configuration system that supports multiple environments (development, production, testing) and provides secure management of sensitive information through environment variables.

## 🔧 Configuration Architecture

### Configuration Hierarchy

```
┌─────────────────────────────────────────┐
│         Configuration Sources           │
├─────────────────────────────────────────┤
│  1. Environment Variables (.env)        │
│  2. System Environment Variables        │
│  3. Default Values in Code              │
└─────────────────────────────────────────┘
```

### Configuration Files

- **`config/settings.py`**: Main configuration classes and settings
- **`config/database.py`**: Database-specific configuration and connection setup
- **`env.example`**: Template for environment variables
- **`.env`**: Actual environment variables (not in version control)

## 📝 Environment Variables

### Required Environment Variables

Create a `.env` file in the root directory based on `env.example`:

```env
# Flask Configuration
FLASK_ENV=development
FLASK_DEBUG=True
FLASK_HOST=0.0.0.0
FLASK_PORT=5000

# Secret Keys (CHANGE THESE IN PRODUCTION!)
SECRET_KEY=your_super_secret_key_here_change_in_production
JWT_SECRET_KEY=your_jwt_secret_key_here_change_in_production

# Database Configuration
DB_USER=root
DB_PASS=your_mysql_password
DB_HOST=localhost
DB_PORT=3306
DB_NAME=techyatries_db

# CORS Configuration
CORS_ORIGINS=http://localhost:3000,http://localhost:5173,http://127.0.0.1:3000,http://127.0.0.1:5173

# File Upload Configuration
UPLOAD_FOLDER=uploads
MAX_CONTENT_LENGTH=16777216  # 16MB in bytes

# JWT Configuration
JWT_ACCESS_TOKEN_EXPIRES=3600  # 1 hour in seconds
JWT_REFRESH_TOKEN_EXPIRES=2592000  # 30 days in seconds

# Rate Limiting
RATELIMIT_STORAGE_URL=memory://
RATELIMIT_DEFAULT=200 per day, 50 per hour

# Logging Configuration
LOG_LEVEL=INFO
LOG_FILE=app.log

# Security Configuration
BCRYPT_ROUNDS=12
SESSION_COOKIE_SECURE=False  # Set to True in production with HTTPS
SESSION_COOKIE_HTTPONLY=True
SESSION_COOKIE_SAMESITE=Lax
```

### Optional Environment Variables

```env
# Email Configuration (for future use)
MAIL_SERVER=smtp.gmail.com
MAIL_PORT=587
MAIL_USE_TLS=True
MAIL_USERNAME=your_email@gmail.com
MAIL_PASSWORD=your_app_password

# External API Keys (for future use)
UNSPLASH_ACCESS_KEY=your_unsplash_access_key
GOOGLE_MAPS_API_KEY=your_google_maps_api_key

# Redis Configuration (for future use)
REDIS_URL=redis://localhost:6379/0

# Sentry Configuration (for production monitoring)
SENTRY_DSN=your_sentry_dsn_here
```

## 🗄️ Database Configuration

### Database Connection Setup

The database configuration is handled in `config/database.py`:

```python
def init_db(app: Flask):
    """Initialize database connection with the Flask app."""
    try:
        # Get database configuration from environment variables
        db_user = os.getenv('DB_USER', 'root')
        db_pass = os.getenv('DB_PASS', '')
        db_host = os.getenv('DB_HOST', 'localhost')
        db_name = os.getenv('DB_NAME', 'techyatries_db')
        db_port = os.getenv('DB_PORT', '3306')
        
        # Construct database URI
        database_uri = f"mysql+pymysql://{db_user}:{db_pass}@{db_host}:{db_port}/{db_name}"
        
        # Configure database
        app.config['SQLALCHEMY_DATABASE_URI'] = database_uri
        app.config['SQLALCHEMY_ENGINE_OPTIONS'] = {
            'pool_pre_ping': True,
            'pool_recycle': 300,
            'pool_timeout': 20,
            'max_overflow': 0
        }
        
        # Initialize database with app
        db.init_app(app)
        
    except Exception as e:
        app.logger.error(f"Database initialization failed: {e}")
        raise
```

### Database Connection Parameters

| Parameter | Description | Default | Environment Variable |
|-----------|-------------|---------|---------------------|
| `pool_pre_ping` | Verify connections before use | `True` | - |
| `pool_recycle` | Recycle connections (seconds) | `300` | - |
| `pool_timeout` | Connection timeout (seconds) | `20` | - |
| `max_overflow` | Additional connections beyond pool | `0` | - |

### MySQL Setup Requirements

1. **MySQL Server**: Version 8.0 or higher
2. **Database**: Create a database for the application
3. **User**: Create a dedicated user with appropriate permissions
4. **Character Set**: UTF8MB4 for full Unicode support

#### MySQL Setup Commands

```sql
-- Create database
CREATE DATABASE techyatries_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

-- Create user
CREATE USER 'techyatries_user'@'localhost' IDENTIFIED BY 'secure_password';

-- Grant permissions
GRANT ALL PRIVILEGES ON techyatries_db.* TO 'techyatries_user'@'localhost';
FLUSH PRIVILEGES;

-- Verify setup
SHOW DATABASES;
SELECT User, Host FROM mysql.user WHERE User = 'techyatries_user';
```

## 🏗️ Application Configuration Classes

### Base Configuration (`config/settings.py`)

```python
class Config:
    """Base configuration class."""
    
    # Flask Configuration
    SECRET_KEY = os.getenv('SECRET_KEY', 'dev-secret-key-change-in-production')
    DEBUG = os.getenv('FLASK_DEBUG', 'True').lower() == 'true'
    
    # Database Configuration
    DB_USER = os.getenv('DB_USER', 'root')
    DB_PASS = os.getenv('DB_PASS', '')
    DB_HOST = os.getenv('DB_HOST', 'localhost')
    DB_NAME = os.getenv('DB_NAME', 'techyatries_db')
    DB_PORT = os.getenv('DB_PORT', '3306')
    
    # SQLAlchemy Configuration
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SQLALCHEMY_ENGINE_OPTIONS = {
        'pool_pre_ping': True,
        'pool_recycle': 300,
        'pool_timeout': 20,
        'max_overflow': 0
    }
    
    # CORS Configuration
    CORS_ORIGINS = os.getenv('CORS_ORIGINS', '*').split(',')
    
    # File Upload Configuration
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB max file size
    UPLOAD_FOLDER = os.getenv('UPLOAD_FOLDER', 'uploads')
    ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'webp'}
    
    # Security Configuration
    BCRYPT_ROUNDS = int(os.getenv('BCRYPT_ROUNDS', 12))
    SESSION_COOKIE_SECURE = os.getenv('SESSION_COOKIE_SECURE', 'False').lower() == 'true'
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = 'Lax'
```

### Environment-Specific Configurations

#### Development Configuration
```python
class DevelopmentConfig(Config):
    """Development configuration."""
    DEBUG = True
    SQLALCHEMY_DATABASE_URI = f"mysql+pymysql://{Config.DB_USER}:{Config.DB_PASS}@{Config.DB_HOST}:{Config.DB_PORT}/{Config.DB_NAME}"
```

#### Production Configuration
```python
class ProductionConfig(Config):
    """Production configuration."""
    DEBUG = False
    SQLALCHEMY_DATABASE_URI = f"mysql+pymysql://{Config.DB_USER}:{Config.DB_PASS}@{Config.DB_HOST}:{Config.DB_PORT}/{Config.DB_NAME}"
    SESSION_COOKIE_SECURE = True
```

#### Testing Configuration
```python
class TestingConfig(Config):
    """Testing configuration."""
    TESTING = True
    SQLALCHEMY_DATABASE_URI = 'sqlite:///:memory:'
    WTF_CSRF_ENABLED = False
```

## 🔒 Security Configuration

### Secret Key Management

```python
# Generate secure secret keys
import secrets

# For SECRET_KEY
secret_key = secrets.token_urlsafe(32)

# For JWT_SECRET_KEY
jwt_secret = secrets.token_urlsafe(32)
```

### Password Security

```python
# Bcrypt configuration
BCRYPT_ROUNDS = 12  # Higher = more secure but slower

# Password requirements
MIN_PASSWORD_LENGTH = 8
REQUIRE_SPECIAL_CHARS = True
REQUIRE_NUMBERS = True
```

### CORS Configuration

```python
# Development CORS
CORS_ORIGINS = [
    'http://localhost:3000',
    'http://localhost:5173',
    'http://127.0.0.1:3000',
    'http://127.0.0.1:5173'
]

# Production CORS
CORS_ORIGINS = [
    'https://yourdomain.com',
    'https://www.yourdomain.com'
]
```

## 📁 File Upload Configuration

### Upload Settings

```python
# File upload configuration
UPLOAD_FOLDER = 'uploads'
MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'webp'}

# Image processing settings
THUMBNAIL_SIZE = (300, 300)
IMAGE_QUALITY = 85
```

### Directory Structure for Uploads

```
uploads/
├── monuments/          # Monument images
├── posts/             # Post images
├── profiles/          # User profile pictures
├── collections/       # Collection cover images
└── temp/             # Temporary uploads
```

## 📊 Logging Configuration

### Log Levels

| Level | Description | Usage |
|-------|-------------|-------|
| `DEBUG` | Detailed information | Development debugging |
| `INFO` | General information | Application flow |
| `WARNING` | Warning messages | Potential issues |
| `ERROR` | Error messages | Error conditions |
| `CRITICAL` | Critical errors | System failures |

### Log File Configuration

```python
# Log file settings
LOG_LEVEL = 'INFO'
LOG_FILE = 'app.log'
LOG_MAX_BYTES = 10240000  # 10MB
LOG_BACKUP_COUNT = 10

# Log file locations
GENERAL_LOG = 'logs/techyatries.log'
ERROR_LOG = 'logs/techyatries_errors.log'
```

## 🚀 Environment-Specific Setup

### Development Environment

1. **Create `.env` file**:
   ```bash
   cp env.example .env
   ```

2. **Edit configuration**:
   ```env
   FLASK_ENV=development
   FLASK_DEBUG=True
   DB_USER=root
   DB_PASS=your_password
   DB_NAME=techyatries_dev
   ```

3. **Initialize database**:
   ```bash
   python init_database.py
   ```

4. **Run application**:
   ```bash
   python run.py
   ```

### Production Environment

1. **Set production environment variables**:
   ```env
   FLASK_ENV=production
   FLASK_DEBUG=False
   SECRET_KEY=your_production_secret_key
   JWT_SECRET_KEY=your_production_jwt_key
   SESSION_COOKIE_SECURE=True
   ```

2. **Configure production database**:
   ```env
   DB_USER=prod_user
   DB_PASS=secure_production_password
   DB_HOST=production_db_host
   DB_NAME=techyatries_prod
   ```

3. **Set up logging**:
   ```env
   LOG_LEVEL=WARNING
   SENTRY_DSN=your_sentry_dsn
   ```

### Testing Environment

1. **Set testing environment variables**:
   ```env
   FLASK_ENV=testing
   TESTING=True
   SQLALCHEMY_DATABASE_URI=sqlite:///:memory:
   ```

2. **Run tests**:
   ```bash
   python test_backend.py
   pytest
   ```

## 🔧 Configuration Validation

### Environment Variable Validation

The application validates critical configuration on startup:

```python
def validate_config():
    """Validate critical configuration settings."""
    required_vars = [
        'SECRET_KEY',
        'DB_USER',
        'DB_HOST',
        'DB_NAME'
    ]
    
    missing_vars = []
    for var in required_vars:
        if not os.getenv(var):
            missing_vars.append(var)
    
    if missing_vars:
        raise ValueError(f"Missing required environment variables: {missing_vars}")
```

### Database Connection Validation

```python
def validate_database_connection():
    """Validate database connection on startup."""
    try:
        with app.app_context():
            db.session.execute('SELECT 1')
            app.logger.info("Database connection validated successfully")
    except Exception as e:
        app.logger.error(f"Database connection validation failed: {e}")
        raise
```

## 📋 Configuration Checklist

### Pre-Deployment Checklist

- [ ] All environment variables are set
- [ ] Secret keys are generated and secure
- [ ] Database credentials are correct
- [ ] CORS origins are configured for production
- [ ] File upload limits are appropriate
- [ ] Logging level is set for production
- [ ] Security settings are enabled
- [ ] Database connection is tested
- [ ] All required directories exist
- [ ] Backup procedures are in place

### Security Checklist

- [ ] Secret keys are not in version control
- [ ] Database passwords are strong
- [ ] CORS is properly configured
- [ ] File upload restrictions are in place
- [ ] Error messages don't leak sensitive information
- [ ] Logging doesn't include sensitive data
- [ ] HTTPS is configured (production)
- [ ] Session cookies are secure (production)

This configuration system provides flexibility, security, and maintainability for the TechYatries Flask Backend across different environments and deployment scenarios.
