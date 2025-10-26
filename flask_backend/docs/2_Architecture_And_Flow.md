# Architecture and Flow

## 🏗️ System Architecture Overview

The TechYatries Flask Backend follows a **layered architecture pattern** with clear separation of concerns. The system is built using the **Flask Application Factory pattern**, which provides modularity, testability, and scalability.

### High-Level Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    Client Layer                             │
│  (Web Frontend, Mobile App, Third-party Integrations)      │
└─────────────────────┬───────────────────────────────────────┘
                      │ HTTP/HTTPS Requests
                      ▼
┌─────────────────────────────────────────────────────────────┐
│                   API Gateway Layer                        │
│  (Flask Routes, Request Validation, Response Formatting)   │
└─────────────────────┬───────────────────────────────────────┘
                      │
                      ▼
┌─────────────────────────────────────────────────────────────┐
│                 Business Logic Layer                       │
│  (Services, Helpers, Validation, File Processing)         │
└─────────────────────┬───────────────────────────────────────┘
                      │
                      ▼
┌─────────────────────────────────────────────────────────────┐
│                  Data Access Layer                         │
│  (SQLAlchemy ORM, Database Models, Query Optimization)    │
└─────────────────────┬───────────────────────────────────────┘
                      │
                      ▼
┌─────────────────────────────────────────────────────────────┐
│                   Database Layer                           │
│  (MySQL Database, Connection Pooling, Data Persistence)   │
└─────────────────────────────────────────────────────────────┘
```

## 🔄 Application Flow

### 1. Request Processing Flow

```
Client Request
     │
     ▼
┌─────────────────┐
│   Flask Router  │ ← Route matching and URL parsing
└─────────┬───────┘
          │
          ▼
┌─────────────────┐
│  Request Handler│ ← Input validation and sanitization
└─────────┬───────┘
          │
          ▼
┌─────────────────┐
│ Business Logic  │ ← Service layer processing
└─────────┬───────┘
          │
          ▼
┌─────────────────┐
│  Data Access    │ ← Database queries and ORM operations
└─────────┬───────┘
          │
          ▼
┌─────────────────┐
│ Response Format │ ← JSON response formatting
└─────────┬───────┘
          │
          ▼
Client Response
```

### 2. Database Interaction Flow

```
Application Request
     │
     ▼
┌─────────────────┐
│  SQLAlchemy ORM │ ← Object-relational mapping
└─────────┬───────┘
          │
          ▼
┌─────────────────┐
│ Connection Pool │ ← Database connection management
└─────────┬───────┘
          │
          ▼
┌─────────────────┐
│   MySQL Server  │ ← Data persistence and retrieval
└─────────────────┘
```

## 🧩 Component Architecture

### 1. Application Factory Pattern

The `create_app()` function serves as the central orchestrator:

```python
def create_app():
    app = Flask(__name__)
    
    # 1. Configuration
    app.config['SECRET_KEY'] = os.getenv('SECRET_KEY')
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    
    # 2. Database Initialization
    init_db(app)
    
    # 3. Logging Setup
    setup_logging(app)
    
    # 4. Blueprint Registration
    app.register_blueprint(api_bp, url_prefix='/api')
    
    # 5. Database Table Creation
    with app.app_context():
        db.create_all()
    
    return app
```

### 2. Database Layer Architecture

```
┌─────────────────────────────────────────┐
│            Database Layer               │
├─────────────────────────────────────────┤
│  config/database.py                     │
│  ├── init_db()                         │
│  ├── get_db_connection()               │
│  └── close_db_connection()             │
├─────────────────────────────────────────┤
│  app/models/db_models.py                │
│  ├── User Model                        │
│  ├── Monument Model                    │
│  ├── Post Model                        │
│  ├── Location Model                    │
│  ├── Collection Model                  │
│  └── Social Models (Like, Comment, etc)│
└─────────────────────────────────────────┘
```

### 3. API Layer Architecture

```
┌─────────────────────────────────────────┐
│              API Layer                  │
├─────────────────────────────────────────┤
│  app/routes/api_routes.py               │
│  ├── Authentication Routes              │
│  │   ├── POST /api/auth/register       │
│  │   ├── POST /api/auth/login          │
│  │   └── POST /api/auth/logout         │
│  ├── User Management Routes             │
│  │   ├── GET /api/users                │
│  │   ├── GET /api/users/{id}           │
│  │   └── GET /api/users/{id}/posts     │
│  ├── Monument Routes                    │
│  │   ├── GET /api/monuments            │
│  │   ├── GET /api/monuments/{id}       │
│  │   └── GET /api/monuments/featured   │
│  ├── Post Routes                        │
│  │   ├── GET /api/posts                │
│  │   ├── GET /api/posts/{id}           │
│  │   └── GET /api/posts/{id}/comments  │
│  └── General Routes                     │
│      ├── GET /api/stats                │
│      ├── GET /api/search               │
│      └── GET /api/featured             │
└─────────────────────────────────────────┘
```

### 4. Service Layer Architecture

```
┌─────────────────────────────────────────┐
│           Service Layer                 │
├─────────────────────────────────────────┤
│  app/services/helper_functions.py       │
│  ├── File Processing                    │
│  │   ├── save_uploaded_file()          │
│  │   ├── delete_file()                 │
│  │   └── generate_thumbnail()          │
│  ├── Validation Services                │
│  │   ├── validate_coordinates()        │
│  │   ├── validate_file_extension()     │
│  │   └── validate_file_size()          │
│  ├── Utility Functions                  │
│  │   ├── generate_api_key()            │
│  │   ├── format_currency()             │
│  │   └── generate_slug()               │
│  └── Business Logic                     │
│      ├── log_user_activity()           │
│      ├── calculate_distance()          │
│      └── clean_old_files()             │
└─────────────────────────────────────────┘
```

## 🔄 Data Flow Patterns

### 1. User Registration Flow

```
Client Registration Request
     │
     ▼
┌─────────────────┐
│ Input Validation│ ← Validate username, email, password
└─────────┬───────┘
          │
          ▼
┌─────────────────┐
│ Duplicate Check │ ← Check if user already exists
└─────────┬───────┘
          │
          ▼
┌─────────────────┐
│ Password Hash   │ ← Hash password with bcrypt
└─────────┬───────┘
          │
          ▼
┌─────────────────┐
│ Database Save   │ ← Save user to database
└─────────┬───────┘
          │
          ▼
┌─────────────────┐
│ Success Response│ ← Return user data and success message
└─────────────────┘
```

### 2. Monument Search Flow

```
Search Request
     │
     ▼
┌─────────────────┐
│ Query Building  │ ← Build SQLAlchemy query with filters
└─────────┬───────┘
          │
          ▼
┌─────────────────┐
│ Database Query  │ ← Execute query with pagination
└─────────┬───────┘
          │
          ▼
┌─────────────────┐
│ Data Processing │ ← Convert models to dictionaries
└─────────┬───────┘
          │
          ▼
┌─────────────────┐
│ Response Format │ ← Format with pagination metadata
└─────────────────┘
```

### 3. Post Creation Flow

```
Post Creation Request
     │
     ▼
┌─────────────────┐
│ Authentication  │ ← Verify user authentication (future)
└─────────┬───────┘
          │
          ▼
┌─────────────────┐
│ Input Validation│ ← Validate post data and file uploads
└─────────┬───────┘
          │
          ▼
┌─────────────────┐
│ File Processing │ ← Process and save uploaded images
└─────────┬───────┘
          │
          ▼
┌─────────────────┐
│ Database Save   │ ← Save post to database
└─────────┬───────┘
          │
          ▼
┌─────────────────┐
│ Success Response│ ← Return post data and success message
└─────────────────┘
```

## 🗄️ Database Architecture

### Entity Relationship Overview

```
┌─────────────┐    ┌─────────────┐    ┌─────────────┐
│    Users    │    │  Locations  │    │  Monuments  │
│             │    │             │    │             │
│ - id (PK)   │    │ - id (PK)   │    │ - id (PK)   │
│ - username  │    │ - name      │    │ - name      │
│ - email     │    │ - city      │    │ - category  │
│ - role      │    │ - state     │    │ - location_id(FK)
│ - ...       │    │ - country   │    │ - rating    │
└─────────────┘    │ - lat/lng   │    │ - ...       │
       │           └─────────────┘    └─────────────┘
       │                   │                   │
       │                   │                   │
       │                   │                   │
       ▼                   ▼                   ▼
┌─────────────┐    ┌─────────────┐    ┌─────────────┐
│    Posts    │    │ Collections │    │   Likes     │
│             │    │             │    │             │
│ - id (PK)   │    │ - id (PK)   │    │ - id (PK)   │
│ - title     │    │ - name      │    │ - user_id(FK)
│ - content   │    │ - user_id(FK)    │ - post_id(FK)
│ - user_id(FK)    │ - is_public │    │ - created_at│
│ - monument_id(FK)│ - ...       │    └─────────────┘
│ - location_id(FK)│             │
│ - ...       │    └─────────────┘
└─────────────┘
```

### Database Connection Management

```python
# Connection Pool Configuration
app.config['SQLALCHEMY_ENGINE_OPTIONS'] = {
    'pool_pre_ping': True,      # Verify connections before use
    'pool_recycle': 300,        # Recycle connections every 5 minutes
    'pool_timeout': 20,         # 20 second timeout for getting connection
    'max_overflow': 0           # No additional connections beyond pool_size
}
```

## 🔧 Configuration Architecture

### Environment-Based Configuration

```
┌─────────────────────────────────────────┐
│         Configuration Layer             │
├─────────────────────────────────────────┤
│  config/settings.py                     │
│  ├── Base Config Class                  │
│  ├── Development Config                 │
│  ├── Production Config                  │
│  └── Testing Config                     │
├─────────────────────────────────────────┤
│  config/database.py                     │
│  ├── Database URI Construction          │
│  ├── Connection Pool Setup              │
│  └── Database Initialization            │
├─────────────────────────────────────────┤
│  .env File                              │
│  ├── Database Credentials               │
│  ├── Secret Keys                        │
│  ├── Application Settings               │
│  └── External Service Keys              │
└─────────────────────────────────────────┘
```

## 🚀 Scalability Considerations

### Horizontal Scaling Readiness

1. **Stateless Design**: No server-side session storage
2. **Database Connection Pooling**: Efficient connection management
3. **Modular Architecture**: Easy to extract microservices
4. **API-First Design**: Ready for load balancer distribution

### Performance Optimization

1. **Lazy Loading**: Relationships loaded only when needed
2. **Query Optimization**: Efficient database queries
3. **Pagination**: Large dataset handling
4. **Indexing**: Database indexes on frequently queried columns

### Future Architecture Enhancements

1. **Caching Layer**: Redis integration for frequently accessed data
2. **Message Queue**: Celery for background task processing
3. **API Gateway**: Rate limiting and authentication middleware
4. **Microservices**: Service separation for specific domains

## 🔒 Security Architecture

### Security Layers

```
┌─────────────────────────────────────────┐
│            Security Layers              │
├─────────────────────────────────────────┤
│  Input Validation                       │
│  ├── Data Type Validation               │
│  ├── Length and Format Validation       │
│  └── SQL Injection Prevention           │
├─────────────────────────────────────────┤
│  Authentication & Authorization         │
│  ├── Password Hashing (bcrypt)          │
│  ├── Role-Based Access Control          │
│  └── Session Management (future)        │
├─────────────────────────────────────────┤
│  Data Protection                        │
│  ├── Environment Variable Security      │
│  ├── Database Connection Security       │
│  └── Error Information Sanitization     │
└─────────────────────────────────────────┘
```

This architecture provides a solid foundation for the TechYatries Flask Backend, ensuring maintainability, scalability, and security while keeping the codebase clean and organized.
