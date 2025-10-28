"""
Test registration process step by step
"""
import sys
import os
sys.path.append('.')

from database import get_db, engine, Base
from models import User
from schemas import UserCreate
from auth import get_password_hash
from sqlalchemy.orm import Session

def test_registration():
    print("Testing registration process...")
    
    try:
        # Test password hashing
        print("1. Testing password hashing...")
        password = "testpassword123"
        hashed = get_password_hash(password)
        print(f"   Password hashed successfully: {len(hashed)} characters")
        
        # Test database connection
        print("2. Testing database connection...")
        db = next(get_db())
        print("   Database connection successful")
        
        # Test user creation
        print("3. Testing user creation...")
        test_user = User(
            email="test2@example.com",
            full_name="Test User 2",
            phone="+1234567890",
            hashed_password=hashed
        )
        
        db.add(test_user)
        db.commit()
        db.refresh(test_user)
        
        print(f"   User created successfully with ID: {test_user.id}")
        
        # Clean up
        db.delete(test_user)
        db.commit()
        print("   Test user cleaned up")
        
        print("SUCCESS: Registration process works correctly!")
        
    except Exception as e:
        print(f"ERROR: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_registration()



