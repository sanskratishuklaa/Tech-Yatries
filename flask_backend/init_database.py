"""
Database initialization script for TechYatries Flask Backend.

This script creates the database tables and optionally seeds them with sample data.
Run this script after setting up your MySQL database.

Usage:
    python init_database.py
"""

import sys
import os
from datetime import datetime

# Add the current directory to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def init_database():
    """Initialize the database with tables and sample data."""
    print("🗄️  Initializing TechYatries Database...")
    print("=" * 50)
    
    try:
        from app import create_app
        from config.database import db
        from app.models.db_models import User, UserRole, Location, Monument, MonumentCategory, Post
        
        # Create Flask app
        app = create_app()
        
        with app.app_context():
            # Create all tables
            print("Creating database tables...")
            db.create_all()
            print("✓ Database tables created successfully")
            
            # Check if data already exists
            if User.query.first():
                print("⚠️  Database already contains data. Skipping sample data creation.")
                return True
            
            # Create sample data
            print("\nCreating sample data...")
            
            # Create sample locations
            locations_data = [
                {
                    'name': 'Taj Mahal',
                    'city': 'Agra',
                    'state': 'Uttar Pradesh',
                    'country': 'India',
                    'latitude': 27.1751,
                    'longitude': 78.0421,
                    'address': 'Dharmapuri, Forest Colony, Tajganj, Agra, Uttar Pradesh 282001, India'
                },
                {
                    'name': 'Red Fort',
                    'city': 'Delhi',
                    'state': 'Delhi',
                    'country': 'India',
                    'latitude': 28.6562,
                    'longitude': 77.2410,
                    'address': 'Netaji Subhash Marg, Lal Qila, Old Delhi, New Delhi, Delhi 110006, India'
                },
                {
                    'name': 'Gateway of India',
                    'city': 'Mumbai',
                    'state': 'Maharashtra',
                    'country': 'India',
                    'latitude': 18.9220,
                    'longitude': 72.8347,
                    'address': 'Apollo Bandar, Colaba, Mumbai, Maharashtra 400001, India'
                },
                {
                    'name': 'Hawa Mahal',
                    'city': 'Jaipur',
                    'state': 'Rajasthan',
                    'country': 'India',
                    'latitude': 26.9239,
                    'longitude': 75.8267,
                    'address': 'Hawa Mahal Rd, Badi Choupad, J.D.A. Market, Pink City, Jaipur, Rajasthan 302002, India'
                },
                {
                    'name': 'Ghats of Varanasi',
                    'city': 'Varanasi',
                    'state': 'Uttar Pradesh',
                    'country': 'India',
                    'latitude': 25.3176,
                    'longitude': 82.9739,
                    'address': 'Dashashwamedh Ghat, Varanasi, Uttar Pradesh 221001, India'
                }
            ]
            
            locations = []
            for loc_data in locations_data:
                location = Location(**loc_data)
                db.session.add(location)
                locations.append(location)
            
            print("✓ Sample locations created")
            
            # Create sample monuments
            monuments_data = [
                {
                    'name': 'Taj Mahal',
                    'description': 'A white marble mausoleum built by Mughal emperor Shah Jahan in memory of his wife Mumtaz Mahal.',
                    'category': MonumentCategory.HISTORICAL,
                    'location_id': 1,
                    'image_url': 'https://images.unsplash.com/photo-1564507592333-c60657eea523',
                    'historical_significance': 'One of the Seven Wonders of the World and a UNESCO World Heritage Site.',
                    'architectural_style': 'Mughal',
                    'built_year': 1653,
                    'visiting_hours': '6:00 AM - 7:00 PM (Closed on Fridays)',
                    'entry_fee': 50.0,
                    'rating': 4.8,
                    'total_ratings': 1250,
                    'is_featured': True
                },
                {
                    'name': 'Red Fort',
                    'description': 'A historic fort complex that served as the main residence of the Mughal emperors.',
                    'category': MonumentCategory.HISTORICAL,
                    'location_id': 2,
                    'image_url': 'https://images.unsplash.com/photo-1524492412937-b28074a5d7da',
                    'historical_significance': 'UNESCO World Heritage Site and symbol of Mughal power.',
                    'architectural_style': 'Mughal',
                    'built_year': 1648,
                    'visiting_hours': '9:30 AM - 4:30 PM (Closed on Mondays)',
                    'entry_fee': 35.0,
                    'rating': 4.5,
                    'total_ratings': 890,
                    'is_featured': True
                },
                {
                    'name': 'Gateway of India',
                    'description': 'An arch-monument built in the early 20th century in Mumbai.',
                    'category': MonumentCategory.HISTORICAL,
                    'location_id': 3,
                    'image_url': 'https://images.unsplash.com/photo-1587474260584-136574528ed5',
                    'historical_significance': 'Built to commemorate the landing of King-Emperor George V.',
                    'architectural_style': 'Indo-Saracenic',
                    'built_year': 1924,
                    'visiting_hours': '24 hours',
                    'entry_fee': 0.0,
                    'rating': 4.2,
                    'total_ratings': 650,
                    'is_featured': False
                },
                {
                    'name': 'Hawa Mahal',
                    'description': 'A palace built with red and pink sandstone, known for its unique honeycomb structure.',
                    'category': MonumentCategory.HISTORICAL,
                    'location_id': 4,
                    'image_url': 'https://images.unsplash.com/photo-1524492412937-b28074a5d7da',
                    'historical_significance': 'Built for royal women to observe street festivals without being seen.',
                    'architectural_style': 'Rajasthani',
                    'built_year': 1799,
                    'visiting_hours': '9:00 AM - 4:30 PM',
                    'entry_fee': 50.0,
                    'rating': 4.3,
                    'total_ratings': 420,
                    'is_featured': True
                },
                {
                    'name': 'Dashashwamedh Ghat',
                    'description': 'The main ghat in Varanasi on the Ganges River, known for its evening Ganga Aarti ceremony.',
                    'category': MonumentCategory.RELIGIOUS,
                    'location_id': 5,
                    'image_url': 'https://images.unsplash.com/photo-1524492412937-b28074a5d7da',
                    'historical_significance': 'One of the oldest and most sacred ghats in Varanasi.',
                    'architectural_style': 'Traditional Hindu',
                    'built_year': 1748,
                    'visiting_hours': '24 hours',
                    'entry_fee': 0.0,
                    'rating': 4.6,
                    'total_ratings': 780,
                    'is_featured': True
                }
            ]
            
            monuments = []
            for mon_data in monuments_data:
                monument = Monument(**mon_data)
                db.session.add(monument)
                monuments.append(monument)
            
            print("✓ Sample monuments created")
            
            # Create sample users
            users_data = [
                {
                    'username': 'admin',
                    'email': 'admin@techyatries.com',
                    'first_name': 'Admin',
                    'last_name': 'User',
                    'role': UserRole.ADMIN,
                    'is_active': True,
                    'is_verified': True,
                    'bio': 'System Administrator',
                    'location': 'Mumbai, India'
                },
                {
                    'username': 'traveler123',
                    'email': 'traveler@example.com',
                    'first_name': 'John',
                    'last_name': 'Doe',
                    'role': UserRole.USER,
                    'is_active': True,
                    'is_verified': True,
                    'bio': 'Passionate traveler and photographer',
                    'location': 'Delhi, India'
                },
                {
                    'username': 'monument_lover',
                    'email': 'monuments@example.com',
                    'first_name': 'Sarah',
                    'last_name': 'Smith',
                    'role': UserRole.USER,
                    'is_active': True,
                    'is_verified': True,
                    'bio': 'History enthusiast and monument explorer',
                    'location': 'Jaipur, India'
                }
            ]
            
            users = []
            for user_data in users_data:
                user = User(**user_data)
                user.set_password('password123')  # Default password for demo
                db.session.add(user)
                users.append(user)
            
            print("✓ Sample users created")
            
            # Create sample posts
            posts_data = [
                {
                    'title': 'Amazing Taj Mahal Experience',
                    'content': 'Visited the Taj Mahal today and it was absolutely breathtaking! The white marble glistened in the sunlight.',
                    'image_url': 'https://images.unsplash.com/photo-1564507592333-c60657eea523',
                    'user_id': 2,
                    'monument_id': 1,
                    'is_public': True,
                    'is_featured': True
                },
                {
                    'title': 'Red Fort Architecture',
                    'content': 'The Red Fort showcases incredible Mughal architecture. The intricate details are mesmerizing.',
                    'image_url': 'https://images.unsplash.com/photo-1524492412937-b28074a5d7da',
                    'user_id': 3,
                    'monument_id': 2,
                    'is_public': True,
                    'is_featured': False
                },
                {
                    'title': 'Gateway of India at Sunset',
                    'content': 'Perfect evening at the Gateway of India. The sunset view was spectacular!',
                    'image_url': 'https://images.unsplash.com/photo-1587474260584-136574528ed5',
                    'user_id': 2,
                    'monument_id': 3,
                    'is_public': True,
                    'is_featured': False
                }
            ]
            
            posts = []
            for post_data in posts_data:
                post = Post(**post_data)
                db.session.add(post)
                posts.append(post)
            
            print("✓ Sample posts created")
            
            # Commit all changes
            db.session.commit()
            print("\n✅ Database initialization completed successfully!")
            print("\nSample data created:")
            print(f"  - {len(locations)} locations")
            print(f"  - {len(monuments)} monuments")
            print(f"  - {len(users)} users")
            print(f"  - {len(posts)} posts")
            print("\nDefault user credentials:")
            print("  Username: admin, Password: password123")
            print("  Username: traveler123, Password: password123")
            print("  Username: monument_lover, Password: password123")
            
            return True
            
    except Exception as e:
        print(f"❌ Database initialization failed: {e}")
        print("\nTroubleshooting:")
        print("1. Make sure MySQL is running")
        print("2. Check your .env file configuration")
        print("3. Ensure the database exists and user has proper permissions")
        print("4. Install all dependencies: pip install -r requirements.txt")
        return False

def main():
    """Main function."""
    print("🚀 TechYatries Database Initialization")
    print("=" * 50)
    
    success = init_database()
    
    if success:
        print("\n🎉 Database is ready! You can now start the Flask backend:")
        print("  python run.py")
        print("  or")
        print("  python app.py")
    else:
        print("\n❌ Database initialization failed. Please check the errors above.")
    
    return success

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
