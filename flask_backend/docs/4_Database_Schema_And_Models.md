# Database Schema and Models

## 🗄️ Overview

The TechYatries Flask Backend uses SQLAlchemy ORM to manage a MySQL database with a comprehensive schema designed for a travel and monument sharing platform. The database consists of 8 main tables with well-defined relationships and constraints.

## 📊 Database Schema Overview

### Entity Relationship Diagram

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

## 🏗️ Table Definitions

### 1. Users Table

**Purpose**: Store user account information and authentication data.

```sql
CREATE TABLE users (
    id INT PRIMARY KEY AUTO_INCREMENT,
    username VARCHAR(80) UNIQUE NOT NULL,
    email VARCHAR(120) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    first_name VARCHAR(50),
    last_name VARCHAR(50),
    role ENUM('admin', 'user', 'viewer') DEFAULT 'user' NOT NULL,
    is_active BOOLEAN DEFAULT TRUE NOT NULL,
    is_verified BOOLEAN DEFAULT FALSE NOT NULL,
    profile_picture VARCHAR(255),
    bio TEXT,
    location VARCHAR(100),
    website VARCHAR(255),
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP NOT NULL,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP NOT NULL,
    last_login DATETIME,
    
    INDEX idx_username (username),
    INDEX idx_email (email)
);
```

**Key Features**:
- Unique username and email constraints
- Role-based access control (admin, user, viewer)
- Password hashing for security
- Profile information and social links
- Account status tracking (active, verified)
- Timestamps for audit trail

### 2. Locations Table

**Purpose**: Store geographic information for monuments and posts.

```sql
CREATE TABLE locations (
    id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(100) NOT NULL,
    city VARCHAR(100) NOT NULL,
    state VARCHAR(100) NOT NULL,
    country VARCHAR(100) NOT NULL,
    latitude FLOAT,
    longitude FLOAT,
    address TEXT,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP NOT NULL
);
```

**Key Features**:
- Geographic coordinates (latitude/longitude)
- Hierarchical location structure (city, state, country)
- Address information for detailed location data
- Reusable across monuments and posts

### 3. Monuments Table

**Purpose**: Store information about historical and cultural monuments.

```sql
CREATE TABLE monuments (
    id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(200) NOT NULL,
    description TEXT,
    category ENUM('historical', 'religious', 'cultural', 'archaeological', 'natural') NOT NULL,
    location_id INT NOT NULL,
    image_url VARCHAR(500),
    historical_significance TEXT,
    architectural_style VARCHAR(100),
    built_year INT,
    visiting_hours VARCHAR(200),
    entry_fee FLOAT,
    rating FLOAT DEFAULT 0.0 NOT NULL,
    total_ratings INT DEFAULT 0 NOT NULL,
    is_featured BOOLEAN DEFAULT FALSE NOT NULL,
    is_active BOOLEAN DEFAULT TRUE NOT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP NOT NULL,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP NOT NULL,
    
    FOREIGN KEY (location_id) REFERENCES locations(id),
    INDEX idx_name (name),
    INDEX idx_category (category),
    INDEX idx_rating (rating),
    INDEX idx_featured (is_featured)
);
```

**Key Features**:
- Categorized monuments (historical, religious, cultural, etc.)
- Location relationship for geographic data
- Rating system with average and total count
- Featured monument highlighting
- Historical and architectural information
- Visiting information (hours, fees)

### 4. Posts Table

**Purpose**: Store user-generated content and social feed posts.

```sql
CREATE TABLE posts (
    id INT PRIMARY KEY AUTO_INCREMENT,
    title VARCHAR(200) NOT NULL,
    content TEXT,
    image_url VARCHAR(500),
    user_id INT NOT NULL,
    monument_id INT,
    location_id INT,
    is_public BOOLEAN DEFAULT TRUE NOT NULL,
    is_featured BOOLEAN DEFAULT FALSE NOT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP NOT NULL,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP NOT NULL,
    
    FOREIGN KEY (user_id) REFERENCES users(id),
    FOREIGN KEY (monument_id) REFERENCES monuments(id),
    FOREIGN KEY (location_id) REFERENCES locations(id),
    INDEX idx_user_id (user_id),
    INDEX idx_monument_id (monument_id),
    INDEX idx_public (is_public),
    INDEX idx_featured (is_featured)
);
```

**Key Features**:
- User-generated content with rich text
- Optional monument and location associations
- Public/private visibility control
- Featured post highlighting
- Social feed functionality

### 5. Likes Table

**Purpose**: Store user likes for posts and content.

```sql
CREATE TABLE likes (
    id INT PRIMARY KEY AUTO_INCREMENT,
    user_id INT NOT NULL,
    post_id INT NOT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP NOT NULL,
    
    FOREIGN KEY (user_id) REFERENCES users(id),
    FOREIGN KEY (post_id) REFERENCES posts(id),
    UNIQUE KEY unique_user_post_like (user_id, post_id)
);
```

**Key Features**:
- Unique constraint to prevent duplicate likes
- User and post relationships
- Timestamp for like activity

### 6. Comments Table

**Purpose**: Store comments on posts with support for nested replies.

```sql
CREATE TABLE comments (
    id INT PRIMARY KEY AUTO_INCREMENT,
    content TEXT NOT NULL,
    user_id INT NOT NULL,
    post_id INT NOT NULL,
    parent_id INT,
    is_edited BOOLEAN DEFAULT FALSE NOT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP NOT NULL,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP NOT NULL,
    
    FOREIGN KEY (user_id) REFERENCES users(id),
    FOREIGN KEY (post_id) REFERENCES posts(id),
    FOREIGN KEY (parent_id) REFERENCES comments(id),
    INDEX idx_post_id (post_id),
    INDEX idx_user_id (user_id),
    INDEX idx_parent_id (parent_id)
);
```

**Key Features**:
- Nested comment system (replies to comments)
- Edit tracking for comment history
- Post and user relationships
- Hierarchical comment structure

### 7. Collections Table

**Purpose**: Store user-created collections of monuments and posts.

```sql
CREATE TABLE collections (
    id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(200) NOT NULL,
    description TEXT,
    user_id INT NOT NULL,
    is_public BOOLEAN DEFAULT TRUE NOT NULL,
    cover_image VARCHAR(500),
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP NOT NULL,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP NOT NULL,
    
    FOREIGN KEY (user_id) REFERENCES users(id),
    INDEX idx_user_id (user_id),
    INDEX idx_public (is_public)
);
```

**Key Features**:
- User-created collections
- Public/private visibility
- Cover image for collection display
- Description and metadata

### 8. Collection Items Table

**Purpose**: Store items within collections (monuments or posts).

```sql
CREATE TABLE collection_items (
    id INT PRIMARY KEY AUTO_INCREMENT,
    collection_id INT NOT NULL,
    monument_id INT,
    post_id INT,
    notes TEXT,
    added_at DATETIME DEFAULT CURRENT_TIMESTAMP NOT NULL,
    
    FOREIGN KEY (collection_id) REFERENCES collections(id),
    FOREIGN KEY (monument_id) REFERENCES monuments(id),
    FOREIGN KEY (post_id) REFERENCES posts(id),
    CHECK (monument_id IS NOT NULL OR post_id IS NOT NULL)
);
```

**Key Features**:
- Flexible item types (monuments or posts)
- Collection organization
- User notes for items
- Constraint ensuring at least one reference

### 9. Follows Table

**Purpose**: Store user following relationships for social features.

```sql
CREATE TABLE follows (
    id INT PRIMARY KEY AUTO_INCREMENT,
    follower_id INT NOT NULL,
    followed_id INT NOT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP NOT NULL,
    
    FOREIGN KEY (follower_id) REFERENCES users(id),
    FOREIGN KEY (followed_id) REFERENCES users(id),
    UNIQUE KEY unique_follow (follower_id, followed_id)
);
```

**Key Features**:
- User following relationships
- Unique constraint to prevent duplicate follows
- Self-referencing user table
- Social network functionality

## 🔗 Relationships and Constraints

### Primary Relationships

1. **Users → Posts**: One-to-Many
   - A user can have multiple posts
   - Each post belongs to one user

2. **Users → Collections**: One-to-Many
   - A user can have multiple collections
   - Each collection belongs to one user

3. **Locations → Monuments**: One-to-Many
   - A location can have multiple monuments
   - Each monument belongs to one location

4. **Monuments → Posts**: One-to-Many
   - A monument can have multiple posts
   - Each post can reference one monument

5. **Posts → Likes**: One-to-Many
   - A post can have multiple likes
   - Each like belongs to one post

6. **Posts → Comments**: One-to-Many
   - A post can have multiple comments
   - Each comment belongs to one post

### Many-to-Many Relationships

1. **Users ↔ Users (Follows)**: Many-to-Many
   - Users can follow multiple other users
   - Users can be followed by multiple users

2. **Collections ↔ Monuments/Posts**: Many-to-Many
   - Collections can contain multiple monuments/posts
   - Monuments/posts can be in multiple collections

## 📊 Indexes and Performance

### Primary Indexes

```sql
-- User indexes
CREATE INDEX idx_username ON users(username);
CREATE INDEX idx_email ON users(email);

-- Monument indexes
CREATE INDEX idx_name ON monuments(name);
CREATE INDEX idx_category ON monuments(category);
CREATE INDEX idx_rating ON monuments(rating);
CREATE INDEX idx_featured ON monuments(is_featured);

-- Post indexes
CREATE INDEX idx_user_id ON posts(user_id);
CREATE INDEX idx_monument_id ON posts(monument_id);
CREATE INDEX idx_public ON posts(is_public);
CREATE INDEX idx_featured ON posts(is_featured);

-- Comment indexes
CREATE INDEX idx_post_id ON comments(post_id);
CREATE INDEX idx_user_id ON comments(user_id);
CREATE INDEX idx_parent_id ON comments(parent_id);
```

### Composite Indexes

```sql
-- For common query patterns
CREATE INDEX idx_posts_user_public ON posts(user_id, is_public);
CREATE INDEX idx_monuments_category_featured ON monuments(category, is_featured);
CREATE INDEX idx_likes_user_post ON likes(user_id, post_id);
```

## 🔧 SQLAlchemy Model Definitions

### User Model

```python
class User(db.Model):
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False, index=True)
    email = db.Column(db.String(120), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(255), nullable=False)
    first_name = db.Column(db.String(50), nullable=True)
    last_name = db.Column(db.String(50), nullable=True)
    role = db.Column(db.Enum(UserRole), default=UserRole.USER, nullable=False)
    is_active = db.Column(db.Boolean, default=True, nullable=False)
    is_verified = db.Column(db.Boolean, default=False, nullable=False)
    profile_picture = db.Column(db.String(255), nullable=True)
    bio = db.Column(db.Text, nullable=True)
    location = db.Column(db.String(100), nullable=True)
    website = db.Column(db.String(255), nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)
    last_login = db.Column(db.DateTime, nullable=True)
    
    # Relationships
    posts = db.relationship('Post', backref='author', lazy='dynamic', cascade='all, delete-orphan')
    collections = db.relationship('Collection', backref='owner', lazy='dynamic', cascade='all, delete-orphan')
    likes = db.relationship('Like', backref='user', lazy='dynamic', cascade='all, delete-orphan')
    comments = db.relationship('Comment', backref='author', lazy='dynamic', cascade='all, delete-orphan')
    followers = db.relationship('Follow', foreign_keys='Follow.followed_id', backref='followed', lazy='dynamic')
    following = db.relationship('Follow', foreign_keys='Follow.follower_id', backref='follower', lazy='dynamic')
```

### Monument Model

```python
class Monument(db.Model):
    __tablename__ = 'monuments'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False, index=True)
    description = db.Column(db.Text, nullable=True)
    category = db.Column(db.Enum(MonumentCategory), nullable=False)
    location_id = db.Column(db.Integer, db.ForeignKey('locations.id'), nullable=False)
    image_url = db.Column(db.String(500), nullable=True)
    historical_significance = db.Column(db.Text, nullable=True)
    architectural_style = db.Column(db.String(100), nullable=True)
    built_year = db.Column(db.Integer, nullable=True)
    visiting_hours = db.Column(db.String(200), nullable=True)
    entry_fee = db.Column(db.Float, nullable=True)
    rating = db.Column(db.Float, default=0.0, nullable=False)
    total_ratings = db.Column(db.Integer, default=0, nullable=False)
    is_featured = db.Column(db.Boolean, default=False, nullable=False)
    is_active = db.Column(db.Boolean, default=True, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)
    
    # Relationships
    posts = db.relationship('Post', backref='monument', lazy='dynamic')
    collection_items = db.relationship('CollectionItem', backref='monument', lazy='dynamic')
```

## 🚀 Database Initialization

### Automatic Table Creation

The application automatically creates all tables on startup:

```python
# In app/__init__.py
with app.app_context():
    try:
        db.create_all()
        app.logger.info("Database tables created successfully")
    except Exception as e:
        app.logger.error(f"Error creating database tables: {e}")
```

### Manual Database Setup

For manual database setup:

```python
# Initialize database
from app import create_app
from config.database import db

app = create_app()
with app.app_context():
    db.create_all()
    print("Database tables created successfully!")
```

### Sample Data Population

Use the `init_database.py` script to populate sample data:

```bash
python init_database.py
```

## 🔍 Query Examples

### Common Query Patterns

```python
# Get all active monuments with their locations
monuments = Monument.query.filter_by(is_active=True).join(Location).all()

# Get user's public posts with pagination
posts = Post.query.filter_by(user_id=user_id, is_public=True)\
    .order_by(Post.created_at.desc())\
    .paginate(page=page, per_page=20)

# Search monuments by name or description
monuments = Monument.query.filter(
    Monument.name.contains(search_term) |
    Monument.description.contains(search_term)
).all()

# Get featured monuments with high ratings
featured = Monument.query.filter_by(
    is_featured=True,
    is_active=True
).filter(Monument.rating >= 4.0).all()

# Get user's followers
followers = Follow.query.filter_by(followed_id=user_id).all()
```

## 📈 Performance Considerations

### Query Optimization

1. **Use Indexes**: Ensure proper indexing on frequently queried columns
2. **Lazy Loading**: Use lazy loading for relationships to avoid N+1 queries
3. **Pagination**: Implement pagination for large result sets
4. **Selective Loading**: Only load necessary columns when possible

### Database Maintenance

1. **Regular Backups**: Implement automated database backups
2. **Index Maintenance**: Monitor and optimize indexes
3. **Query Analysis**: Use EXPLAIN to analyze query performance
4. **Connection Pooling**: Configure appropriate connection pool settings

This database schema provides a solid foundation for the TechYatries Flask Backend, supporting all required functionality while maintaining data integrity and performance.
