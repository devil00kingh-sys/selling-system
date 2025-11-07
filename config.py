# Red_Ghost
import os
import secrets

class Config:
    # Generate a secure secret key for production
    SECRET_KEY = os.environ.get('SECRET_KEY') or secrets.token_hex(32)
    
    # Use absolute path for database
    basedir = os.path.abspath(os.path.dirname(__file__))
    
    # For production, use PostgreSQL or other production-ready DB
    # For Vercel, we'll use a temporary SQLite DB (Note: SQLite is not persistent on Vercel)
    # You should use a proper database like PostgreSQL, MySQL, or MongoDB Atlas for production
    database_url = os.environ.get('DATABASE_URL')
    
    if database_url:
        # Handle Postgres URL from Heroku/Vercel
        if database_url.startswith('postgres://'):
            database_url = database_url.replace('postgres://', 'postgresql://', 1)
        SQLALCHEMY_DATABASE_URI = database_url
    else:
        # Local development database
        SQLALCHEMY_DATABASE_URI = f'sqlite:///{os.path.join(basedir, "database", "selling_system.db")}'
    
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    UPLOAD_FOLDER = 'static/uploads'
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB max file size
    
    # Production settings
    SESSION_COOKIE_SECURE = os.environ.get('FLASK_ENV') == 'production'
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = 'Lax'
    PERMANENT_SESSION_LIFETIME = 3600  # 1 hour
