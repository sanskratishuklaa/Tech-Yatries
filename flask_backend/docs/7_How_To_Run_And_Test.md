# How to Run and Test

## 🚀 Quick Start Guide

This guide provides step-by-step instructions to get the TechYatries Flask Backend running on your local machine.

## 📋 Prerequisites

### System Requirements
- **Python**: 3.10 or higher
- **MySQL**: 8.0 or higher
- **Operating System**: Windows, macOS, or Linux
- **Memory**: 512MB RAM minimum (2GB recommended)
- **Storage**: 1GB free space minimum

### Required Software
1. **Python 3.10+**: Download from [python.org](https://python.org)
2. **MySQL 8.0+**: Download from [mysql.com](https://mysql.com)
3. **Git**: For cloning the repository (optional)

## 🔧 Installation Steps

### Step 1: Clone or Download the Project

```bash
# If using Git
git clone <repository-url>
cd flask_backend

# Or download and extract the project files
# Navigate to the flask_backend directory
```

### Step 2: Create Virtual Environment

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows
venv\Scripts\activate

# On macOS/Linux
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
# Install required packages
pip install -r requirements.txt

# Verify installation
pip list
```

### Step 4: Setup MySQL Database

#### Option A: Using MySQL Command Line

```sql
-- Connect to MySQL as root
mysql -u root -p

-- Create database
CREATE DATABASE techyatries_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

-- Create user (optional, can use root)
CREATE USER 'techyatries_user'@'localhost' IDENTIFIED BY 'your_password';

-- Grant permissions
GRANT ALL PRIVILEGES ON techyatries_db.* TO 'techyatries_user'@'localhost';
FLUSH PRIVILEGES;

-- Exit MySQL
EXIT;
```

#### Option B: Using MySQL Workbench

1. Open MySQL Workbench
2. Connect to your MySQL server
3. Create a new schema named `techyatries_db`
4. Set character set to `utf8mb4`
5. Set collation to `utf8mb4_unicode_ci`

### Step 5: Configure Environment Variables

```bash
# Copy environment template
cp env.example .env

# Edit .env file with your configuration
nano .env  # or use your preferred editor
```

**Required .env Configuration:**
```env
# Flask Configuration
FLASK_ENV=development
FLASK_DEBUG=True
FLASK_HOST=0.0.0.0
FLASK_PORT=5000

# Secret Keys (CHANGE THESE!)
SECRET_KEY=your_super_secret_key_here
JWT_SECRET_KEY=your_jwt_secret_key_here

# Database Configuration
DB_USER=root
DB_PASS=your_mysql_password
DB_HOST=localhost
DB_PORT=3306
DB_NAME=techyatries_db

# CORS Configuration
CORS_ORIGINS=http://localhost:3000,http://localhost:5173
```

### Step 6: Initialize Database

```bash
# Initialize database with tables and sample data
python init_database.py
```

**Expected Output:**
```
🗄️  Initializing TechYatries Database...
==================================================
Creating database tables...
✓ Database tables created successfully

Creating sample data...
✓ Sample locations created
✓ Sample monuments created
✓ Sample users created
✓ Sample posts created

✅ Database initialization completed successfully!

Sample data created:
  - 5 locations
  - 5 monuments
  - 3 users
  - 3 posts

Default user credentials:
  Username: admin, Password: password123
  Username: traveler123, Password: password123
  Username: monument_lover, Password: password123
```

### Step 7: Run the Application

```bash
# Start the Flask backend
python run.py
```

**Expected Output:**
```
🚀 Starting TechYatries Flask Backend...
📍 Server: http://0.0.0.0:5000
🔧 Debug Mode: True
🗄️  Database: mysql+pymysql://root:***@localhost:3306/techyatries_db
==================================================
 * Running on all addresses (0.0.0.0)
 * Running on http://127.0.0.1:5000
 * Running on http://[::1]:5000
 * Debug mode: on
```

## 🧪 Testing the Backend

### Step 1: Run Automated Tests

```bash
# Run the test suite
python test_backend.py
```

**Expected Output:**
```
🧪 TechYatries Flask Backend Test Suite
==================================================
Testing imports...
✓ App import successful
✓ Database import successful
✓ Models import successful
✓ Validators import successful

Testing app creation...
✓ Flask app created successfully
✓ App name: app
✓ Debug mode: True

Testing database connection...
✓ Database connection successful

Testing route registration...
✓ Route / registered
✓ Route /health registered
✓ Route /api/ registered
✓ Route /api/monuments/ registered
✓ Route /api/posts/ registered
✓ Route /api/users/ registered
✓ Route /api/auth/register registered
✓ Route /api/auth/login registered
✓ Total routes registered: 15

Testing validation functions...
✓ Email validation working
✓ Password validation working
✓ Username validation working

==================================================
Test Results: 5/5 tests passed
🎉 All tests passed! Backend is ready to run.
```

### Step 2: Test API Endpoints

#### Using cURL

```bash
# Test health check
curl http://127.0.0.1:5000/health

# Test API information
curl http://127.0.0.1:5000/

# Test monuments endpoint
curl http://127.0.0.1:5000/api/monuments

# Test user registration
curl -X POST http://127.0.0.1:5000/api/auth/register \
     -H "Content-Type: application/json" \
     -d '{
       "username": "testuser",
       "email": "test@example.com",
       "password": "password123",
       "first_name": "Test",
       "last_name": "User"
     }'

# Test search functionality
curl "http://127.0.0.1:5000/api/search?q=taj%20mahal&category=monuments"
```

#### Using Browser

1. Open your web browser
2. Navigate to `http://127.0.0.1:5000`
3. You should see the API information page
4. Test the health endpoint: `http://127.0.0.1:5000/health`

#### Using Postman

1. **Create New Collection**:
   - Open Postman
   - Create a new collection named "TechYatries API"

2. **Set Base URL**:
   - Set collection variable `base_url` to `http://127.0.0.1:5000`

3. **Test Endpoints**:
   - **GET** `{{base_url}}/health`
   - **GET** `{{base_url}}/api/monuments`
   - **GET** `{{base_url}}/api/users`
   - **POST** `{{base_url}}/api/auth/register`

### Step 3: Verify Database

```bash
# Connect to MySQL
mysql -u root -p

# Select database
USE techyatries_db;

# Check tables
SHOW TABLES;

# Check sample data
SELECT COUNT(*) FROM users;
SELECT COUNT(*) FROM monuments;
SELECT COUNT(*) FROM posts;

# View sample data
SELECT * FROM users LIMIT 3;
SELECT * FROM monuments LIMIT 3;
```

## 🔧 Troubleshooting

### Common Issues and Solutions

#### 1. Database Connection Error

**Error**: `Database initialization failed: (2003, "Can't connect to MySQL server")`

**Solutions**:
- Ensure MySQL is running: `sudo service mysql start` (Linux) or start MySQL service (Windows)
- Check MySQL port: `netstat -an | grep 3306`
- Verify credentials in `.env` file
- Test connection: `mysql -u root -p -h localhost`

#### 2. Module Import Error

**Error**: `ModuleNotFoundError: No module named 'flask'`

**Solutions**:
- Activate virtual environment: `source venv/bin/activate` (Linux/Mac) or `venv\Scripts\activate` (Windows)
- Install dependencies: `pip install -r requirements.txt`
- Check Python version: `python --version` (should be 3.10+)

#### 3. Port Already in Use

**Error**: `Address already in use`

**Solutions**:
- Change port in `.env` file: `FLASK_PORT=5001`
- Kill process using port: `lsof -ti:5000 | xargs kill -9` (Linux/Mac)
- Use different port: `python run.py --port 5001`

#### 4. Permission Denied

**Error**: `Permission denied: 'logs/techyatries.log'`

**Solutions**:
- Create logs directory: `mkdir logs`
- Set permissions: `chmod 755 logs` (Linux/Mac)
- Run as administrator (Windows)

#### 5. Environment Variables Not Loading

**Error**: `KeyError: 'SECRET_KEY'`

**Solutions**:
- Ensure `.env` file exists in project root
- Check `.env` file format (no spaces around `=`)
- Verify file encoding (UTF-8)
- Restart the application

### Debug Mode

Enable debug mode for detailed error information:

```env
# In .env file
FLASK_DEBUG=True
FLASK_ENV=development
LOG_LEVEL=DEBUG
```

### Log Files

Check log files for detailed error information:

```bash
# View general logs
tail -f logs/techyatries.log

# View error logs
tail -f logs/techyatries_errors.log

# View all logs
tail -f logs/*.log
```

## 🚀 Production Deployment

### Environment Configuration

```env
# Production .env
FLASK_ENV=production
FLASK_DEBUG=False
SECRET_KEY=your_production_secret_key
JWT_SECRET_KEY=your_production_jwt_key
DB_USER=prod_user
DB_PASS=secure_production_password
DB_HOST=production_db_host
DB_NAME=techyatries_prod
SESSION_COOKIE_SECURE=True
LOG_LEVEL=WARNING
```

### Production Server

```bash
# Install production WSGI server
pip install gunicorn

# Run with Gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 run:app

# Or with specific configuration
gunicorn --bind 0.0.0.0:5000 --workers 4 --timeout 120 run:app
```

### Process Management

```bash
# Using systemd (Linux)
sudo systemctl start techyatries-backend
sudo systemctl enable techyatries-backend

# Using PM2 (Node.js process manager)
npm install -g pm2
pm2 start run.py --name techyatries-backend
pm2 startup
pm2 save
```

## 📊 Performance Testing

### Load Testing with Apache Bench

```bash
# Install Apache Bench
# Ubuntu/Debian: sudo apt-get install apache2-utils
# macOS: brew install httpd

# Test health endpoint
ab -n 1000 -c 10 http://127.0.0.1:5000/health

# Test monuments endpoint
ab -n 1000 -c 10 http://127.0.0.1:5000/api/monuments
```

### Memory Usage Monitoring

```bash
# Monitor memory usage
ps aux | grep python

# Monitor with htop
htop

# Monitor with top
top -p $(pgrep -f "python run.py")
```

## 🔍 Health Monitoring

### Health Check Endpoints

```bash
# Basic health check
curl http://127.0.0.1:5000/health

# Application statistics
curl http://127.0.0.1:5000/api/stats

# Database connectivity test
curl http://127.0.0.1:5000/api/monuments?per_page=1
```

### Monitoring Script

Create a monitoring script:

```bash
#!/bin/bash
# monitor.sh

while true; do
    if curl -f http://127.0.0.1:5000/health > /dev/null 2>&1; then
        echo "$(date): Backend is healthy"
    else
        echo "$(date): Backend is down!"
        # Add alerting logic here
    fi
    sleep 30
done
```

## 📝 Development Workflow

### Daily Development

1. **Start Development Server**:
   ```bash
   python run.py
   ```

2. **Make Code Changes**: Edit files as needed

3. **Test Changes**: Use browser or Postman to test endpoints

4. **Check Logs**: Monitor `logs/techyatries.log` for issues

5. **Restart if Needed**: Stop with `Ctrl+C` and restart

### Code Changes

1. **Edit Code**: Make your changes
2. **Test Locally**: Run `python test_backend.py`
3. **Test Endpoints**: Use Postman or browser
4. **Check Logs**: Monitor for errors
5. **Commit Changes**: Use Git to version control

### Database Changes

1. **Modify Models**: Edit `app/models/db_models.py`
2. **Restart Application**: Stop and start the server
3. **Tables Auto-Create**: SQLAlchemy will create new tables
4. **Test Changes**: Verify new functionality works

This comprehensive guide should help you successfully run and test the TechYatries Flask Backend in any environment.
