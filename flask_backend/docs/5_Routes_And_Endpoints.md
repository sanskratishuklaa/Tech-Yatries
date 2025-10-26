# Routes and Endpoints

## 🌐 API Overview

The TechYatries Flask Backend provides a comprehensive RESTful API with endpoints organized into logical groups. All API endpoints are prefixed with `/api` and return JSON responses with consistent formatting.

### Base URL
```
http://127.0.0.1:5000
```

### Response Format
All API responses follow a consistent format:

**Success Response:**
```json
{
    "success": true,
    "message": "Operation completed successfully",
    "data": { ... },
    "timestamp": "2024-12-19T10:30:00.000Z"
}
```

**Error Response:**
```json
{
    "success": false,
    "message": "Error description",
    "timestamp": "2024-12-19T10:30:00.000Z"
}
```

## 🔐 Authentication Endpoints

### POST /api/auth/register
Register a new user account.

**Request Body:**
```json
{
    "username": "johndoe",
    "email": "john@example.com",
    "password": "securepassword123",
    "first_name": "John",
    "last_name": "Doe"
}
```

**Response:**
```json
{
    "success": true,
    "message": "User registered successfully",
    "data": {
        "user": {
            "id": 1,
            "username": "johndoe",
            "email": "john@example.com",
            "first_name": "John",
            "last_name": "Doe",
            "role": "user",
            "is_active": true,
            "is_verified": false,
            "created_at": "2024-12-19T10:30:00.000Z"
        }
    }
}
```

**Validation Rules:**
- Username: 3-30 characters, alphanumeric with underscores/hyphens
- Email: Valid email format
- Password: Minimum 8 characters with letters and numbers

### POST /api/auth/login
Authenticate user and return session information.

**Request Body:**
```json
{
    "username": "johndoe",
    "password": "securepassword123"
}
```

**Response:**
```json
{
    "success": true,
    "message": "Login successful",
    "data": {
        "user": {
            "id": 1,
            "username": "johndoe",
            "email": "john@example.com",
            "last_login": "2024-12-19T10:30:00.000Z"
        }
    }
}
```

### POST /api/auth/logout
Logout user (placeholder for future JWT implementation).

**Response:**
```json
{
    "success": true,
    "message": "Logout successful"
}
```

## 👥 User Management Endpoints

### GET /api/users
Get all users with optional filtering and pagination.

**Query Parameters:**
- `page` (int): Page number (default: 1)
- `per_page` (int): Items per page (default: 20, max: 100)
- `search` (string): Search in username, first_name, last_name
- `verified` (boolean): Filter by verification status

**Example Request:**
```
GET /api/users?page=1&per_page=10&search=john&verified=true
```

**Response:**
```json
{
    "success": true,
    "data": {
        "users": [
            {
                "id": 1,
                "username": "johndoe",
                "email": "john@example.com",
                "first_name": "John",
                "last_name": "Doe",
                "role": "user",
                "is_active": true,
                "is_verified": true,
                "created_at": "2024-12-19T10:30:00.000Z"
            }
        ],
        "pagination": {
            "page": 1,
            "per_page": 10,
            "total": 25,
            "pages": 3,
            "has_next": true,
            "has_prev": false
        }
    }
}
```

### GET /api/users/{user_id}
Get a specific user by ID.

**Response:**
```json
{
    "success": true,
    "data": {
        "user": {
            "id": 1,
            "username": "johndoe",
            "email": "john@example.com",
            "first_name": "John",
            "last_name": "Doe",
            "role": "user",
            "is_active": true,
            "is_verified": true,
            "profile_picture": null,
            "bio": "Travel enthusiast",
            "location": "New York, USA",
            "website": "https://johndoe.com",
            "created_at": "2024-12-19T10:30:00.000Z",
            "last_login": "2024-12-19T10:30:00.000Z"
        }
    }
}
```

### GET /api/users/{user_id}/posts
Get posts by a specific user.

**Query Parameters:**
- `page` (int): Page number (default: 1)
- `per_page` (int): Items per page (default: 20, max: 100)
- `public` (boolean): Filter by public/private posts (default: true)

**Response:**
```json
{
    "success": true,
    "data": {
        "posts": [
            {
                "id": 1,
                "title": "Amazing Taj Mahal Experience",
                "content": "Visited the Taj Mahal today...",
                "image_url": "https://example.com/image.jpg",
                "author": {
                    "id": 1,
                    "username": "johndoe",
                    "first_name": "John",
                    "last_name": "Doe"
                },
                "monument": {
                    "id": 1,
                    "name": "Taj Mahal",
                    "category": "historical"
                },
                "is_public": true,
                "is_featured": false,
                "likes_count": 15,
                "comments_count": 3,
                "created_at": "2024-12-19T10:30:00.000Z"
            }
        ],
        "user": {
            "id": 1,
            "username": "johndoe",
            "first_name": "John",
            "last_name": "Doe"
        },
        "pagination": {
            "page": 1,
            "per_page": 20,
            "total": 5,
            "pages": 1,
            "has_next": false,
            "has_prev": false
        }
    }
}
```

## 🏛️ Monument Endpoints

### GET /api/monuments
Get all monuments with optional filtering and pagination.

**Query Parameters:**
- `page` (int): Page number (default: 1)
- `per_page` (int): Items per page (default: 20, max: 100)
- `category` (string): Filter by category (historical, religious, cultural, archaeological, natural)
- `city` (string): Filter by city
- `state` (string): Filter by state
- `country` (string): Filter by country
- `search` (string): Search in name and description
- `featured` (boolean): Filter by featured status

**Example Request:**
```
GET /api/monuments?category=historical&city=Agra&featured=true&page=1&per_page=10
```

**Response:**
```json
{
    "success": true,
    "data": {
        "monuments": [
            {
                "id": 1,
                "name": "Taj Mahal",
                "description": "A white marble mausoleum...",
                "category": "historical",
                "location": {
                    "id": 1,
                    "name": "Taj Mahal",
                    "city": "Agra",
                    "state": "Uttar Pradesh",
                    "country": "India",
                    "latitude": 27.1751,
                    "longitude": 78.0421
                },
                "image_url": "https://example.com/taj-mahal.jpg",
                "historical_significance": "One of the Seven Wonders of the World",
                "architectural_style": "Mughal",
                "built_year": 1653,
                "visiting_hours": "6:00 AM - 7:00 PM (Closed on Fridays)",
                "entry_fee": 50.0,
                "rating": 4.8,
                "total_ratings": 1250,
                "is_featured": true,
                "is_active": true,
                "created_at": "2024-12-19T10:30:00.000Z"
            }
        ],
        "pagination": {
            "page": 1,
            "per_page": 10,
            "total": 25,
            "pages": 3,
            "has_next": true,
            "has_prev": false
        }
    }
}
```

### GET /api/monuments/{monument_id}
Get a specific monument by ID.

**Response:**
```json
{
    "success": true,
    "data": {
        "monument": {
            "id": 1,
            "name": "Taj Mahal",
            "description": "A white marble mausoleum built by Mughal emperor Shah Jahan...",
            "category": "historical",
            "location": {
                "id": 1,
                "name": "Taj Mahal",
                "city": "Agra",
                "state": "Uttar Pradesh",
                "country": "India",
                "latitude": 27.1751,
                "longitude": 78.0421,
                "address": "Dharmapuri, Forest Colony, Tajganj, Agra, Uttar Pradesh 282001, India"
            },
            "image_url": "https://example.com/taj-mahal.jpg",
            "historical_significance": "One of the Seven Wonders of the World and a UNESCO World Heritage Site.",
            "architectural_style": "Mughal",
            "built_year": 1653,
            "visiting_hours": "6:00 AM - 7:00 PM (Closed on Fridays)",
            "entry_fee": 50.0,
            "rating": 4.8,
            "total_ratings": 1250,
            "is_featured": true,
            "is_active": true,
            "created_at": "2024-12-19T10:30:00.000Z",
            "updated_at": "2024-12-19T10:30:00.000Z"
        }
    }
}
```

### GET /api/monuments/categories
Get all available monument categories.

**Response:**
```json
{
    "success": true,
    "data": {
        "categories": [
            "historical",
            "religious",
            "cultural",
            "archaeological",
            "natural"
        ]
    }
}
```

### GET /api/monuments/featured
Get featured monuments.

**Response:**
```json
{
    "success": true,
    "data": {
        "monuments": [
            {
                "id": 1,
                "name": "Taj Mahal",
                "category": "historical",
                "rating": 4.8,
                "image_url": "https://example.com/taj-mahal.jpg"
            },
            {
                "id": 2,
                "name": "Red Fort",
                "category": "historical",
                "rating": 4.5,
                "image_url": "https://example.com/red-fort.jpg"
            }
        ]
    }
}
```

## 📝 Post Endpoints

### GET /api/posts
Get all public posts with optional filtering and pagination.

**Query Parameters:**
- `page` (int): Page number (default: 1)
- `per_page` (int): Items per page (default: 20, max: 100)
- `user_id` (int): Filter by user ID
- `monument_id` (int): Filter by monument ID
- `search` (string): Search in title and content
- `featured` (boolean): Filter by featured status

**Example Request:**
```
GET /api/posts?monument_id=1&featured=true&page=1&per_page=10
```

**Response:**
```json
{
    "success": true,
    "data": {
        "posts": [
            {
                "id": 1,
                "title": "Amazing Taj Mahal Experience",
                "content": "Visited the Taj Mahal today and it was absolutely breathtaking!",
                "image_url": "https://example.com/post-image.jpg",
                "author": {
                    "id": 1,
                    "username": "johndoe",
                    "first_name": "John",
                    "last_name": "Doe",
                    "profile_picture": "https://example.com/profile.jpg"
                },
                "monument": {
                    "id": 1,
                    "name": "Taj Mahal",
                    "category": "historical"
                },
                "location": {
                    "id": 1,
                    "name": "Taj Mahal",
                    "city": "Agra",
                    "state": "Uttar Pradesh",
                    "country": "India"
                },
                "is_public": true,
                "is_featured": true,
                "likes_count": 15,
                "comments_count": 3,
                "created_at": "2024-12-19T10:30:00.000Z",
                "updated_at": "2024-12-19T10:30:00.000Z"
            }
        ],
        "pagination": {
            "page": 1,
            "per_page": 10,
            "total": 25,
            "pages": 3,
            "has_next": true,
            "has_prev": false
        }
    }
}
```

### GET /api/posts/{post_id}
Get a specific post by ID.

**Response:**
```json
{
    "success": true,
    "data": {
        "post": {
            "id": 1,
            "title": "Amazing Taj Mahal Experience",
            "content": "Visited the Taj Mahal today and it was absolutely breathtaking!",
            "image_url": "https://example.com/post-image.jpg",
            "author": {
                "id": 1,
                "username": "johndoe",
                "first_name": "John",
                "last_name": "Doe"
            },
            "monument": {
                "id": 1,
                "name": "Taj Mahal",
                "category": "historical"
            },
            "is_public": true,
            "is_featured": true,
            "likes_count": 15,
            "comments_count": 3,
            "created_at": "2024-12-19T10:30:00.000Z"
        }
    }
}
```

### GET /api/posts/{post_id}/comments
Get comments for a specific post.

**Query Parameters:**
- `page` (int): Page number (default: 1)
- `per_page` (int): Items per page (default: 20, max: 100)

**Response:**
```json
{
    "success": true,
    "data": {
        "comments": [
            {
                "id": 1,
                "content": "Great post! I visited last year and had the same experience.",
                "author": {
                    "id": 2,
                    "username": "janedoe",
                    "first_name": "Jane",
                    "last_name": "Doe"
                },
                "post_id": 1,
                "parent_id": null,
                "is_edited": false,
                "replies_count": 1,
                "created_at": "2024-12-19T10:30:00.000Z"
            }
        ],
        "pagination": {
            "page": 1,
            "per_page": 20,
            "total": 3,
            "pages": 1,
            "has_next": false,
            "has_prev": false
        }
    }
}
```

### GET /api/posts/featured
Get featured posts.

**Response:**
```json
{
    "success": true,
    "data": {
        "posts": [
            {
                "id": 1,
                "title": "Amazing Taj Mahal Experience",
                "image_url": "https://example.com/post-image.jpg",
                "author": {
                    "username": "johndoe",
                    "first_name": "John"
                },
                "likes_count": 15,
                "comments_count": 3,
                "created_at": "2024-12-19T10:30:00.000Z"
            }
        ]
    }
}
```

## 🔍 General Endpoints

### GET /api/stats
Get application statistics.

**Response:**
```json
{
    "success": true,
    "data": {
        "stats": {
            "total_monuments": 150,
            "total_posts": 1250,
            "total_users": 500,
            "total_collections": 300,
            "featured_monuments": 25,
            "featured_posts": 50
        }
    }
}
```

### GET /api/search
Search across monuments, posts, and users.

**Query Parameters:**
- `q` (string): Search query (required)
- `category` (string): Search category (all, monuments, posts, users)
- `limit` (int): Maximum results per category (default: 20, max: 100)

**Example Request:**
```
GET /api/search?q=taj%20mahal&category=monuments&limit=10
```

**Response:**
```json
{
    "success": true,
    "data": {
        "results": {
            "monuments": [
                {
                    "id": 1,
                    "name": "Taj Mahal",
                    "description": "A white marble mausoleum...",
                    "category": "historical",
                    "rating": 4.8
                }
            ],
            "posts": [
                {
                    "id": 1,
                    "title": "Amazing Taj Mahal Experience",
                    "content": "Visited the Taj Mahal today...",
                    "author": {
                        "username": "johndoe"
                    }
                }
            ],
            "users": []
        },
        "query": "taj mahal",
        "category": "monuments",
        "total_results": 1
    }
}
```

### GET /api/featured
Get featured monuments and posts.

**Response:**
```json
{
    "success": true,
    "data": {
        "monuments": [
            {
                "id": 1,
                "name": "Taj Mahal",
                "category": "historical",
                "rating": 4.8,
                "image_url": "https://example.com/taj-mahal.jpg"
            }
        ],
        "posts": [
            {
                "id": 1,
                "title": "Amazing Taj Mahal Experience",
                "image_url": "https://example.com/post-image.jpg",
                "likes_count": 15,
                "created_at": "2024-12-19T10:30:00.000Z"
            }
        ]
    }
}
```

## 🏠 System Endpoints

### GET /
Get API information and available endpoints.

**Response:**
```json
{
    "message": "Welcome to TechYatries Flask Backend API",
    "version": "1.0.0",
    "status": "active",
    "endpoints": {
        "health": "/health",
        "api": "/api/",
        "monuments": "/api/monuments",
        "posts": "/api/posts",
        "users": "/api/users",
        "auth": "/api/auth"
    }
}
```

### GET /health
Health check endpoint for monitoring.

**Response:**
```json
{
    "status": "healthy",
    "message": "TechYatries Flask Backend is running",
    "version": "1.0.0"
}
```

## 📊 Error Handling

### Common Error Responses

**400 Bad Request:**
```json
{
    "success": false,
    "message": "Invalid input data",
    "timestamp": "2024-12-19T10:30:00.000Z"
}
```

**404 Not Found:**
```json
{
    "success": false,
    "message": "Resource not found",
    "timestamp": "2024-12-19T10:30:00.000Z"
}
```

**409 Conflict:**
```json
{
    "success": false,
    "message": "Username already exists",
    "timestamp": "2024-12-19T10:30:00.000Z"
}
```

**500 Internal Server Error:**
```json
{
    "success": false,
    "message": "Internal server error",
    "timestamp": "2024-12-19T10:30:00.000Z"
}
```

## 🔧 Testing Endpoints

### Using cURL

```bash
# Get all monuments
curl -X GET "http://127.0.0.1:5000/api/monuments"

# Register a new user
curl -X POST "http://127.0.0.1:5000/api/auth/register" \
     -H "Content-Type: application/json" \
     -d '{
       "username": "testuser",
       "email": "test@example.com",
       "password": "password123",
       "first_name": "Test",
       "last_name": "User"
     }'

# Search monuments
curl -X GET "http://127.0.0.1:5000/api/search?q=taj%20mahal&category=monuments"
```

### Using Postman

1. **Import Collection**: Create a new collection in Postman
2. **Set Base URL**: `http://127.0.0.1:5000`
3. **Add Headers**: `Content-Type: application/json` for POST requests
4. **Test Endpoints**: Use the provided examples above

This comprehensive API provides all necessary endpoints for the TechYatries Flask Backend, supporting user management, monument discovery, social features, and content sharing functionality.
