# Test script for Gemini API integration
# Run this with: python test_api.py
import requests
import json

def test_chatbot(message):
    """Test the chatbot API"""
    url = 'http://127.0.0.1:5000/api/chatbot'
    data = {'message': message}

    try:
        response = requests.post(url, json=data)
        print(f"Status Code: {response.status_code}")
        print(f"Response: {response.json()}")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == '__main__':
    print("Testing chatbot with fallback (should work without API key)")
    test_chatbot('Tell me about computer science engineering')

    print("\nYou can test with Gemini when you add your API key to .env file")
    test_chatbot('What are some career options in AI?')
