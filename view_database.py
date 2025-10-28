"""
Database Viewer Script for GCH Backend
This script allows you to view and interact with the SQLite database
"""
import sqlite3
import pandas as pd
from datetime import datetime

def view_database():
    """View the contents of the GCH backend database"""
    
    # Connect to the database
    conn = sqlite3.connect('gch_backend.db')
    
    try:
        # Get table information
        print("=== DATABASE TABLES ===")
        cursor = conn.cursor()
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
        tables = cursor.fetchall()
        
        for table in tables:
            print(f"Table: {table[0]}")
        
        print("\n" + "="*50)
        
        # View Users table
        print("\n=== USERS TABLE ===")
        try:
            users_df = pd.read_sql_query("SELECT * FROM users", conn)
            if not users_df.empty:
                print(users_df.to_string(index=False))
            else:
                print("No users found in the database")
        except Exception as e:
            print(f"Error reading users table: {e}")
        
        # View Form Submissions table
        print("\n=== FORM SUBMISSIONS TABLE ===")
        try:
            forms_df = pd.read_sql_query("SELECT * FROM form_submissions", conn)
            if not forms_df.empty:
                print(forms_df.to_string(index=False))
            else:
                print("No form submissions found in the database")
        except Exception as e:
            print(f"Error reading form_submissions table: {e}")
        
        # Show table schemas
        print("\n=== TABLE SCHEMAS ===")
        for table in tables:
            table_name = table[0]
            print(f"\nSchema for {table_name}:")
            cursor.execute(f"PRAGMA table_info({table_name});")
            columns = cursor.fetchall()
            for col in columns:
                print(f"  - {col[1]} ({col[2]}) {'NOT NULL' if col[3] else 'NULL'}")
        
    except Exception as e:
        print(f"Error: {e}")
    
    finally:
        conn.close()

def add_sample_data():
    """Add some sample data to the database for testing"""
    conn = sqlite3.connect('gch_backend.db')
    cursor = conn.cursor()
    
    try:
        # Check if users table is empty
        cursor.execute("SELECT COUNT(*) FROM users")
        user_count = cursor.fetchone()[0]
        
        if user_count == 0:
            print("Adding sample user...")
            # Note: In real usage, passwords should be hashed
            cursor.execute("""
                INSERT INTO users (email, full_name, phone, hashed_password, is_active, is_admin, created_at, updated_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                "admin@gch.com",
                "Admin User", 
                "+1234567890",
                "$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewdBPj4J/8K5K5K5K",  # Sample hash
                True,
                True,
                datetime.utcnow(),
                datetime.utcnow()
            ))
            
            print("Adding sample form submission...")
            cursor.execute("""
                INSERT INTO form_submissions (form_type, name, email, phone, message, additional_data, submitted_at, user_id)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                "contact",
                "John Doe",
                "john@example.com",
                "+1234567890",
                "Interested in solar installation",
                '{"service_type": "solar", "budget": "50000"}',
                datetime.utcnow(),
                1
            ))
            
            conn.commit()
            print("Sample data added successfully!")
        else:
            print("Database already contains data.")
            
    except Exception as e:
        print(f"Error adding sample data: {e}")
    
    finally:
        conn.close()

if __name__ == "__main__":
    print("GCH Backend Database Viewer")
    print("="*40)
    
    while True:
        print("\nChoose an option:")
        print("1. View database contents")
        print("2. Add sample data")
        print("3. Exit")
        
        choice = input("\nEnter your choice (1-3): ").strip()
        
        if choice == "1":
            view_database()
        elif choice == "2":
            add_sample_data()
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")
