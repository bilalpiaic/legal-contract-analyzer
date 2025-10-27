"""Database initialization utilities"""
from .database import engine, Base
from . import models  # Import all models to register them with Base


def init_db():
    """
    Initialize database tables.
    Creates all tables defined in models if they don't exist.
    Safe to call multiple times (won't recreate existing tables).
    """
    # Import all models so they are registered with Base
    # This ensures all tables are created
    from .models import Contract, KeyTerm, UnusualClause, PotentialIssue
    
    # Create all tables
    Base.metadata.create_all(bind=engine)
    print("✓ Database tables initialized")


def reset_db():
    """
    WARNING: Drop and recreate all tables.
    This will delete all data!
    Only use for development/testing.
    """
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    print("✓ Database reset complete")


if __name__ == "__main__":
    # Allow running this script directly to initialize database
    init_db()
