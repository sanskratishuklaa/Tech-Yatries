# TechYatries Flask Backend

A production-ready Flask backend API for the TechYatries travel and monument sharing platform. This backend provides RESTful APIs for user management, monument data, social features, and content sharing.

## 🚀 Quick Start

### Prerequisites

- Python 3.10 or higher
- MySQL 8.0 or higher
- pip (Python package manager)

### Installation

1. **Clone and navigate to the backend directory:**
   ```bash
   cd flask_backend
   ```

2. **Create a virtual environment:**
   ```bash
   python -m venv venv
   
   # On Windows
   venv\Scripts\activate
   
   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables:**
   ```bash
   # Copy the example environment file
   cp env.example .env
   
   # Edit .env with your configuration
   nano .env
   ```

5. **Set up MySQL database:**
   ```sql
   CREATE DATABASE techyatries_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
   CREATE USER 'techyatries_user'@'localhost' IDENTIFIED BY 'your_password';
   GRANT ALL PRIVILEGES ON techyatries_db.* TO 'techyatries_user'@'localhost';
   FLUSH PRIVILEGES;
   ```

6. **Run the application:**
   ```bash
   python run.py
   ```

The API will be available at `http://127.0.0.1:5000`

## 📁 Project Structure

```
flask_backend/
│
├── app/                          # Main application package
│   ├── __init__.py              # Flask app factory
│   ├── models/                  # Database models
│   │   ├── __init__.py
│   │   └── db_models.py         # SQLAlchemy models
│   ├── routes/                  # API routes
│   │   ├── __init__.py
│   │   ├── main_routes.py       # Main API routes
│   │   ├── auth_routes.py       # Authentication routes
│   │   ├── monument_routes.py   # Monument CRUD routes
│   │   ├── post_routes.py       # Post/social routes
│   │   └── user_routes.py       # User management routes
│   ├── services/                # Business logic services
│   │   ├── __init__.py
│   │   └── helper_functions.py  # Utility functions
│   └── utils/                   # Utility modules
│       ├── __init__.py
│       ├── config_loader.py     # Configuration utilities
│       ├── validators.py        # Input validation
│       ├── response_formatter.py # Response formatting
│       └── logs.py              # Logging configuration
│
├── config/                      # Configuration package
│   ├── __init__.py
│   ├── database.py              # Database configuration
│   └── settings.py              # Application settings
│
├── run.py                       # Application entry point
├── requirements.txt             # Python dependencies
├── env.example                  # Environment variables template
└── README.md                    # This file
```

## 🔧 Configuration

### Environment Variables

Create a `.env` file based on `env.example`:

```env
# Flask Configuration
FLASK_ENV=development
FLASK_DEBUG=True
FLASK_HOST=0.0.0.0
FLASK_PORT=5000

# Database Configuration
DB_USER=root
DB_PASS=your_mysql_password
DB_HOST=localhost
DB_PORT=3306
DB_NAME=techyatries_db

# Security
SECRET_KEY=your_super_secret_key_here
JWT_SECRET_KEY=your_jwt_secret_key_here

# CORS (for frontend integration)
CORS_ORIGINS=http://localhost:3000,http://localhost:5173
```

### Database Setup

The application will automatically create database tables on first run. For manual setup:

```python
# In Python shell
from app import create_app
from config.database import db

app = create_app()
with app.app_context():
    db.create_all()
    print("Database tables created successfully!")
```

## 📚 API Documentation

### Base URL
```
http://127.0.0.1:5000
```

### Health Check
```http
GET /health
```

### Main Endpoints

#### Monuments
- `GET /api/monuments/` - List all monuments
- `GET /api/monuments/{id}` - Get specific monument
- `GET /api/monuments/featured/` - Get featured monuments
- `GET /api/monuments/categories/` - Get monument categories

#### Posts
- `GET /api/posts/` - List all posts
- `GET /api/posts/{id}` - Get specific post
- `GET /api/posts/featured/` - Get featured posts
- `GET /api/posts/{id}/comments/` - Get post comments

#### Users
- `GET /api/users/` - List all users
- `GET /api/users/{id}` - Get specific user
- `GET /api/users/{id}/posts/` - Get user's posts
- `GET /api/users/{id}/collections/` - Get user's collections

#### Authentication
- `POST /api/auth/register` - Register new user
- `POST /api/auth/login` - User login
- `POST /api/auth/logout` - User logout
- `GET /api/auth/profile` - Get user profile

#### General
- `GET /` - API information
- `GET /api/` - API documentation
- `GET /api/stats/` - Application statistics
- `GET /api/search/` - Search across content
- `GET /api/featured/` - Get featured content

### Example API Calls

#### Get All Monuments
```bash
curl -X GET "http://127.0.0.1:5000/api/monuments/" \
     -H "Content-Type: application/json"
```

#### Register New User
```bash
curl -X POST "http://127.0.0.1:5000/api/auth/register" \
     -H "Content-Type: application/json" \
     -d '{
       "username": "testuser",
       "email": "test@example.com",
       "password": "password123",
       "first_name": "Test",
       "last_name": "User"
     }'
```

#### Search Content
```bash
curl -X GET "http://127.0.0.1:5000/api/search/?q=taj%20mahal&category=monuments" \
     -H "Content-Type: application/json"
```

## 🗄️ Database Schema

### Core Models

#### User
- User authentication and profile management
- Roles: admin, user, viewer
- Profile information and social features

#### Monument
- Historical and cultural sites
- Categories: historical, religious, cultural, archaeological, natural
- Location data and metadata

#### Post
- User-generated content
- Social feed functionality
- Image and text content

#### Location
- Geographic data for monuments and posts
- City, state, country information
- Latitude/longitude coordinates

#### Collection
- User-created collections
- Public/private collections
- Monument and post organization

### Relationships
- Users can create posts and collections
- Posts can be associated with monuments and locations
- Users can follow other users
- Posts can have likes and comments
- Collections can contain monuments and posts

## 🧪 Testing

### Run Tests
```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=app --cov-report=html

# Run specific test file
pytest tests/test_auth.py

# Run with verbose output
pytest -v
```

### Test Structure
```
tests/
├── conftest.py              # Test configuration
├── test_auth.py            # Authentication tests
├── test_monuments.py       # Monument API tests
├── test_posts.py           # Post API tests
└── test_users.py           # User API tests
```

## 🚀 Deployment

### Production Configuration

1. **Update environment variables:**
   ```env
   FLASK_ENV=production
   FLASK_DEBUG=False
   SECRET_KEY=your_production_secret_key
   JWT_SECRET_KEY=your_production_jwt_key
   SESSION_COOKIE_SECURE=True
   ```

2. **Use production WSGI server:**
   ```bash
   gunicorn -w 4 -b 0.0.0.0:5000 run:app
   ```

3. **Set up reverse proxy (Nginx):**
   ```nginx
   server {
       listen 80;
       server_name your-domain.com;
       
       location / {
           proxy_pass http://127.0.0.1:5000;
           proxy_set_header Host $host;
           proxy_set_header X-Real-IP $remote_addr;
       }
   }
   ```

### Environment-Specific Settings

- **Development**: Debug mode enabled, detailed logging
- **Production**: Debug mode disabled, optimized logging, security headers
- **Testing**: In-memory database, fast test execution

## 🔒 Security Features

- **Password Hashing**: Bcrypt for secure password storage
- **Input Validation**: Comprehensive input sanitization
- **CORS Protection**: Configurable cross-origin resource sharing
- **SQL Injection Prevention**: SQLAlchemy ORM protection
- **Rate Limiting**: API request rate limiting
- **Secure Headers**: Security-focused HTTP headers

## 📊 Monitoring and Logging

### Log Files
- `logs/techyatries.log` - General application logs
- `logs/techyatries_errors.log` - Error logs

### Log Levels
- **INFO**: General application flow
- **WARNING**: Potential issues
- **ERROR**: Error conditions
- **DEBUG**: Detailed debugging information

### Health Monitoring
- Health check endpoint: `/health`
- Database connection monitoring
- Application statistics: `/api/stats/`

## 🔧 Development

### Code Quality
```bash
# Format code
black app/ tests/
isort app/ tests/

# Lint code
flake8 app/ tests/

# Type checking (if using mypy)
mypy app/
```

### Database Migrations
```bash
# Create migration
flask db migrate -m "Description of changes"

# Apply migration
flask db upgrade

# Rollback migration
flask db downgrade
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests for new functionality
5. Ensure all tests pass
6. Submit a pull request

## 📝 License

This project is licensed under the MIT License.

## 🆘 Support

For support and questions:
- Create an issue in the repository
- Check the API documentation
- Review the logs for error details

## 🔮 Future Enhancements

- JWT Authentication implementation
- Real-time notifications
- Advanced search with Elasticsearch
- Image processing and optimization
- Email notifications
- Social media integration
- Mobile app API support
- Advanced analytics and reporting

---

**TechYatries Flask Backend** - Built with ❤️ for the travel community
