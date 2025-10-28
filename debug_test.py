"""
Simple test script to debug the 403/500 error
"""
import requests
import json

def test_endpoints():
    base_url = "http://localhost:8000"
    
    print("Testing backend endpoints...")
    
    # Test 1: Root endpoint
    try:
        response = requests.get(f"{base_url}/")
        print(f"SUCCESS Root endpoint: {response.status_code}")
        print(f"   Response: {response.json()}")
    except Exception as e:
        print(f"ERROR Root endpoint failed: {e}")
    
    # Test 2: Health endpoint
    try:
        response = requests.get(f"{base_url}/health")
        print(f"SUCCESS Health endpoint: {response.status_code}")
        print(f"   Response: {response.json()}")
    except Exception as e:
        print(f"ERROR Health endpoint failed: {e}")
    
    # Test 3: Registration endpoint
    try:
        test_user = {
            "email": "test@example.com",
            "full_name": "Test User",
            "phone": "+1234567890",
            "password": "testpassword123"
        }
        
        response = requests.post(
            f"{base_url}/auth/register",
            headers={"Content-Type": "application/json"},
            json=test_user
        )
        
        print(f"Registration endpoint: {response.status_code}")
        if response.status_code == 200:
            print(f"   SUCCESS: {response.json()}")
        elif response.status_code == 400:
            print(f"   WARNING User already exists: {response.json()}")
        else:
            print(f"   ERROR: {response.text}")
            
    except Exception as e:
        print(f"ERROR Registration endpoint failed: {e}")
    
    # Test 4: Login endpoint
    try:
        login_data = {
            "email": "test@example.com",
            "password": "testpassword123"
        }
        
        response = requests.post(
            f"{base_url}/auth/login",
            headers={"Content-Type": "application/json"},
            json=login_data
        )
        
        print(f"Login endpoint: {response.status_code}")
        if response.status_code == 200:
            print(f"   SUCCESS: Token received")
        else:
            print(f"   ERROR: {response.text}")
            
    except Exception as e:
        print(f"ERROR Login endpoint failed: {e}")

if __name__ == "__main__":
    test_endpoints()
