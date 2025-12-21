#!/usr/bin/env python3
"""
Test script to call Django WhatsApp checking endpoint
"""
import requests
import json
import time

def test_django_endpoint():
    print("=== Testing Django WhatsApp Endpoint ===")
    
    # Test number (replace with your own test number)
    test_number = "+919585914263"
    
    # Django endpoint URL
    url = "http://127.0.0.1:8000/api/check-single-session/"
    
    print(f"Testing with number: {test_number}")
    print(f"Endpoint URL: {url}")
    
    try:
        # Make POST request
        payload = {
            "number": test_number
        }
        
        print("Sending request to Django endpoint...")
        response = requests.post(
            url,
            headers={"Content-Type": "application/json"},
            data=json.dumps(payload)
        )
        
        print(f"Response status code: {response.status_code}")
        print(f"Response headers: {dict(response.headers)}")
        
        if response.status_code == 200:
            result = response.json()
            print(f"Response data: {json.dumps(result, indent=2)}")
        else:
            print(f"Error response: {response.text}")
            
    except requests.exceptions.ConnectionError:
        print("ERROR: Could not connect to Django server")
        print("Make sure the Django server is running on http://127.0.0.1:8000/")
    except Exception as e:
        print(f"ERROR: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_django_endpoint()