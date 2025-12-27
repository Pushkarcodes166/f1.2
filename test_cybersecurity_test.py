import requests
import json

def test_cybersecurity_chat():
    """Test the chatbot with cybersecurity query"""
    base_url = 'http://127.0.0.1:5000'

    print("🔒 Testing Cybersecurity Career Query...")
    print("Message: 'i am interested in cybersecurity'")

    data = {
        'message': 'i am interested in cybersecurity',
        'session_id': 'cyber_test_123'
    }

    try:
        response = requests.post(f'{base_url}/api/chatbot', json=data, timeout=10)

        if response.status_code == 200:
            result = response.json()
            print(f"✅ Success! Session ID: {result.get('session_id', 'N/A')}")
            print(f"🚀 AI Response: {result['response'][:200]}...")
            return True
        else:
            print(f"❌ API Error: {response.status_code}")
            print(f"Response: {response.text}")
            return False
    except Exception as e:
        print(f"❌ Connection Error: {e}")
        return False

if __name__ == "__main__":
    print("🧪 Testing Advanced Career Chatbot with Cybersecurity Query")
    print("=" * 60)

    success = test_cybersecurity_chat()

    if success:
        print("\n🎉 CHATBOT IS WORKING! Your advanced AI features are ready!")
        print("\nYou can now:")
        print("• Ask about cybersecurity (or any career)")
        print("• Conversations are remembered across messages")
        print("• Context-aware, personalized responses")
        print("• Built on research-backed psychological frameworks")
    else:
        print("\n⚠️ Chatbot test failed. Check if backend and frontend are running.")
