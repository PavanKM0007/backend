#!/usr/bin/env python3
"""
Database Connection Test Script
Tests both SQLite (local) and PostgreSQL (Railway) connections
"""

import os
import sys
from sqlalchemy import create_engine, text
from sqlalchemy.exc import SQLAlchemyError

def test_database_connection():
    """Test database connection and return status"""
    
    # Get database URL from environment
    database_url = os.getenv("DATABASE_URL", "sqlite:///./gch_backend.db")
    
    print(f"🔍 Testing database connection...")
    print(f"📡 Database URL: {database_url[:50]}..." if len(database_url) > 50 else f"📡 Database URL: {database_url}")
    
    try:
        # Handle Railway's PostgreSQL URL format
        if database_url.startswith("postgres://"):
            database_url = database_url.replace("postgres://", "postgresql://", 1)
        
        # Create engine
        if "postgresql" in database_url:
            engine = create_engine(
                database_url,
                pool_size=5,
                max_overflow=10,
                pool_pre_ping=True,
                pool_recycle=300
            )
            db_type = "PostgreSQL"
        else:
            engine = create_engine(
                database_url,
                connect_args={"check_same_thread": False}
            )
            db_type = "SQLite"
        
        # Test connection
        with engine.connect() as connection:
            if "postgresql" in database_url:
                result = connection.execute(text("SELECT version()"))
                version = result.fetchone()[0]
                print(f"✅ {db_type} connection successful!")
                print(f"📊 Database version: {version}")
            else:
                result = connection.execute(text("SELECT sqlite_version()"))
                version = result.fetchone()[0]
                print(f"✅ {db_type} connection successful!")
                print(f"📊 Database version: {version}")
        
        return True
        
    except SQLAlchemyError as e:
        print(f"❌ Database connection failed: {e}")
        return False
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        return False

def test_table_creation():
    """Test if tables can be created"""
    print(f"\n🔧 Testing table creation...")
    
    try:
        from database import Base, engine
        
        # Create all tables
        Base.metadata.create_all(bind=engine)
        print("✅ Tables created successfully!")
        
        # List created tables
        try:
            from sqlalchemy import inspect
            inspector = inspect(engine)
            tables = inspector.get_table_names()
            print(f"📋 Created tables: {', '.join(tables)}")
        except Exception:
            print("📋 Tables created (unable to list table names)")
        
        return True
        
    except Exception as e:
        print(f"❌ Table creation failed: {e}")
        return False

def main():
    """Main test function"""
    print("🚀 GCH Database Connection Test")
    print("=" * 40)
    
    # Test connection
    connection_ok = test_database_connection()
    
    if connection_ok:
        # Test table creation
        tables_ok = test_table_creation()
        
        if tables_ok:
            print("\n🎉 All tests passed! Database is ready for Railway deployment.")
            sys.exit(0)
        else:
            print("\n⚠️ Connection works but table creation failed.")
            sys.exit(1)
    else:
        print("\n💥 Database connection failed. Check your configuration.")
        sys.exit(1)

if __name__ == "__main__":
    main()
