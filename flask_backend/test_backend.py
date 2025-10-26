"""
Simple test script to verify the Flask backend is working correctly.

Run this script to test basic functionality:
python test_backend.py
"""

import sys
import os

# Add the current directory to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def test_imports():
    """Test that all modules can be imported successfully."""
    print("Testing imports...")
    
    try:
        from app import create_app
        print("✓ App import successful")
    except ImportError as e:
        print(f"✗ App import failed: {e}")
        return False
    
    try:
        from config.database import db
        print("✓ Database import successful")
    except ImportError as e:
        print(f"✗ Database import failed: {e}")
        return False
    
    try:
        from app.models.db_models import User, Monument, Post
        print("✓ Models import successful")
    except ImportError as e:
        print(f"✗ Models import failed: {e}")
        return False
    
    try:
        from app.utils.validators import validate_email, validate_password
        print("✓ Validators import successful")
    except ImportError as e:
        print(f"✗ Validators import failed: {e}")
        return False
    
    return True

def test_app_creation():
    """Test that the Flask app can be created."""
    print("\nTesting app creation...")
    
    try:
        from app import create_app
        app = create_app()
        print("✓ Flask app created successfully")
        print(f"✓ App name: {app.name}")
        print(f"✓ Debug mode: {app.debug}")
        return True
    except Exception as e:
        print(f"✗ App creation failed: {e}")
        return False

def test_database_connection():
    """Test database connection."""
    print("\nTesting database connection...")
    
    try:
        from app import create_app
        from config.database import db
        
        app = create_app()
        
        with app.app_context():
            # Test database connection
            db.session.execute('SELECT 1')
            print("✓ Database connection successful")
            return True
    except Exception as e:
        print(f"✗ Database connection failed: {e}")
        print("  Make sure MySQL is running and database is configured correctly")
        return False

def test_routes():
    """Test that routes are registered correctly."""
    print("\nTesting route registration...")
    
    try:
        from app import create_app
        
        app = create_app()
        
        # Check if routes are registered
        routes = [str(rule) for rule in app.url_map.iter_rules()]
        
        expected_routes = [
            '/',
            '/health',
            '/api/',
            '/api/monuments/',
            '/api/posts/',
            '/api/users/',
            '/api/auth/register',
            '/api/auth/login'
        ]
        
        for route in expected_routes:
            if route in routes:
                print(f"✓ Route {route} registered")
            else:
                print(f"✗ Route {route} not found")
        
        print(f"✓ Total routes registered: {len(routes)}")
        return True
    except Exception as e:
        print(f"✗ Route testing failed: {e}")
        return False

def test_validation_functions():
    """Test validation functions."""
    print("\nTesting validation functions...")
    
    try:
        from app.utils.validators import validate_email, validate_password, validate_username
        
        # Test email validation
        assert validate_email("test@example.com") == True
        assert validate_email("invalid-email") == False
        print("✓ Email validation working")
        
        # Test password validation
        assert validate_password("password123") == True
        assert validate_password("short") == False
        print("✓ Password validation working")
        
        # Test username validation
        assert validate_username("testuser") == True
        assert validate_username("ab") == False
        print("✓ Username validation working")
        
        return True
    except Exception as e:
        print(f"✗ Validation testing failed: {e}")
        return False

def main():
    """Run all tests."""
    print("🧪 TechYatries Flask Backend Test Suite")
    print("=" * 50)
    
    tests = [
        test_imports,
        test_app_creation,
        test_database_connection,
        test_routes,
        test_validation_functions
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        if test():
            passed += 1
        print()
    
    print("=" * 50)
    print(f"Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! Backend is ready to run.")
        print("\nTo start the server, run:")
        print("  python run.py")
        print("  or")
        print("  python app.py")
    else:
        print("❌ Some tests failed. Please check the errors above.")
        print("\nCommon issues:")
        print("1. Make sure all dependencies are installed: pip install -r requirements.txt")
        print("2. Check your .env file configuration")
        print("3. Ensure MySQL is running and database exists")
    
    return passed == total

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
