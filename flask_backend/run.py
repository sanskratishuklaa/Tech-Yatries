"""
TechYatries Flask Backend - Direct Run Entry Point

This is the main entry point to run the Flask backend directly without Docker.
Simply run: python run.py

The app will be available at http://127.0.0.1:5000
"""

from app import create_app
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Create Flask app
app = create_app()

if __name__ == "__main__":
    # Get configuration from environment
    debug_mode = os.getenv('FLASK_DEBUG', 'True').lower() == 'true'
    host = os.getenv('FLASK_HOST', '0.0.0.0')
    port = int(os.getenv('FLASK_PORT', 5000))
    
    print(f"🚀 Starting TechYatries Flask Backend...")
    print(f"📍 Server: http://{host}:{port}")
    print(f"🔧 Debug Mode: {debug_mode}")
    print(f"🗄️  Database: {app.config.get('SQLALCHEMY_DATABASE_URI', 'Not configured')}")
    print("=" * 50)
    
    app.run(debug=debug_mode, host=host, port=port)
