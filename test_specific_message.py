import requests
import json

# Test the exact message the user sent
url = 'http://127.0.0.1:5000/api/chatbot'
message = 'tell me about computer engineering career'

data = {'message': message}

print(f"Testing message: '{message}'")
try:
    response = requests.post(url, json=data)
    print(f"Status Code: {response.status_code}")

    if response.status_code == 200:
        result = response.json()
        print(f"Success Response: {result}")

        # Check if it's the fallback message
        if "apologize" in result.get('response', '').lower():
            print("❌ Got apology message - something went wrong")
        else:
            print("✅ Got proper response")

    else:
        print(f"Error Status: {response.status_code}")
        print(f"Error Content: {response.text}")

except Exception as e:
    print(f"Request Error: {e}")
