# Vercel entry point
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app import app as application, create_tables

# Initialize database tables on first run
try:
    create_tables()
except Exception as e:
    print(f"Database initialization: {e}")

# Export for Vercel
app = application
