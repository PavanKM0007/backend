"""
Quick database check script
"""
import sqlite3
import os

def check_database():
    db_path = "gch_backend.db"
    
    if not os.path.exists(db_path):
        print("ERROR: Database file does not exist!")
        return
    
    print(f"Database file exists: {db_path}")
    
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        
        # Check tables
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
        tables = cursor.fetchall()
        
        print(f"Tables found: {len(tables)}")
        for table in tables:
            print(f"  - {table[0]}")
            
            # Check table structure
            cursor.execute(f"PRAGMA table_info({table[0]});")
            columns = cursor.fetchall()
            print(f"    Columns: {len(columns)}")
            for col in columns:
                print(f"      {col[1]} ({col[2]})")
        
        # Check if users table has data
        if any(table[0] == 'users' for table in tables):
            cursor.execute("SELECT COUNT(*) FROM users")
            user_count = cursor.fetchone()[0]
            print(f"Users in database: {user_count}")
        
        conn.close()
        print("Database check completed successfully!")
        
    except Exception as e:
        print(f"ERROR checking database: {e}")

if __name__ == "__main__":
    check_database()



