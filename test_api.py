"""
Example usage of the GCH Backend API
"""
import requests
import json

# Base URL for the API
BASE_URL = "http://localhost:8000"

def test_api():
    """Test the API endpoints"""
    
    # Test health check
    print("Testing health check...")
    response = requests.get(f"{BASE_URL}/health")
    print(f"Health check: {response.status_code} - {response.json()}")
    
    # Test user registration
    print("\nTesting user registration...")
    user_data = {
        "email": "test@example.com",
        "full_name": "Test User",
        "phone": "+1234567890",
        "password": "testpassword123"
    }
    
    response = requests.post(f"{BASE_URL}/auth/register", json=user_data)
    print(f"Registration: {response.status_code}")
    if response.status_code == 200:
        print(f"User created: {response.json()}")
    else:
        print(f"Error: {response.json()}")
    
    # Test user login
    print("\nTesting user login...")
    login_data = {
        "email": "test@example.com",
        "password": "testpassword123"
    }
    
    response = requests.post(f"{BASE_URL}/auth/login", json=login_data)
    print(f"Login: {response.status_code}")
    if response.status_code == 200:
        token_data = response.json()
        access_token = token_data["access_token"]
        print(f"Token received: {access_token[:20]}...")
        
        # Test authenticated endpoint
        print("\nTesting authenticated endpoint...")
        headers = {"Authorization": f"Bearer {access_token}"}
        response = requests.get(f"{BASE_URL}/auth/me", headers=headers)
        print(f"User info: {response.status_code} - {response.json()}")
        
        # Test form submission
        print("\nTesting form submission...")
        form_data = {
            "form_type": "contact",
            "name": "Test User",
            "email": "test@example.com",
            "phone": "+1234567890",
            "message": "This is a test message",
            "additional_data": {
                "service_type": "solar",
                "budget": "50000"
            }
        }
        
        response = requests.post(f"{BASE_URL}/forms/submit", json=form_data, headers=headers)
        print(f"Form submission: {response.status_code}")
        if response.status_code == 200:
            print(f"Form submitted: {response.json()}")
        
        # Test getting form submissions
        print("\nTesting form submissions retrieval...")
        response = requests.get(f"{BASE_URL}/forms/my-submissions", headers=headers)
        print(f"My submissions: {response.status_code}")
        if response.status_code == 200:
            print(f"Submissions: {response.json()}")
    
    else:
        print(f"Login error: {response.json()}")

if __name__ == "__main__":
    test_api()

