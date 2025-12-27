import requests
import json

def test_advanced_chatbot():
    """Test the advanced chatbot features"""
    base_url = 'http://127.0.0.1:5000'

    # Test 1: Basic conversation with session ID
    print("\n🧠 Testing Advanced Chatbot...")
    session_id = "test_session_123"

    # Message 1
    data = {
        'message': 'I like coding and programming',
        'session_id': session_id
    }

    response = requests.post(f'{base_url}/api/chatbot', json=data)
    if response.status_code == 200:
        result = response.json()
        print("✓ Message 1 - Response:", result['response'][:100] + "...")
        print(f"✓ Session ID: {result['session_id']}")
        print(f"✓ Conversation Length: {result['conversation_length']}")

        # Message 2 - Should remember previous context
        data2 = {
            'message': 'What engineering career would you recommend?',
            'session_id': session_id
        }

        response2 = requests.post(f'{base_url}/api/chatbot', json=data2)
        if response2.status_code == 200:
            result2 = response2.json()
            print("✓ Message 2 - Response:", result2['response'][:100] + "...")
            print(f"✓ Conversation Length: {result2['conversation_length']}")

    # Test 2: Career Matching API
    print("\n🎯 Testing Career Matching API...")
    match_data = {
        'interests': ['technology', 'coding'],
        'skills': ['Python', 'JavaScript'],
        'max_matches': 2
    }

    match_response = requests.post(f'{base_url}/api/career-match', json=match_data)
    if match_response.status_code == 200:
        match_result = match_response.json()
        print(f"✓ Career matches found: {match_result['total_matches']}")
        if match_result['matches']:
            best_match = match_result['matches'][0]
            print(f"✓ Best match: {best_match['field']} (Score: {best_match['score']})")
            print(f"✓ Careers: {len(best_match['careers'])} options")

    # Test 3: Resume Analysis API
    print("\n📄 Testing Resume Analysis API...")
    resume_text = """
    John Doe
    Software Developer

    EXPERIENCE:
    - Junior Python Developer (2020-2022)
    - Built web applications using Flask and Django
    - Created data analysis tools with pandas and numpy
    - Developed REST APIs and microservices

    SKILLS:
    - Python, JavaScript, React
    - SQL, MongoDB
    - AWS, Docker, Git
    - Machine Learning basics

    EDUCATION:
    B.Tech Computer Science, Expected 2022
    """

    resume_data = {'resume_text': resume_text}
    resume_response = requests.post(f'{base_url}/api/resume-analyze', json=resume_data)
    if resume_response.status_code == 200:
        resume_result = resume_response.json()
        analysis = resume_result.get('analysis', {})
        print(f"✓ Resume analysis completed")
        print(f"✓ Skills detected: {len(analysis.get('skills', []))}")
        print(f"✓ Career matches: {len(analysis.get('career_matches', []))}")

    # Test 4: Conversation History API
    print("\n📚 Testing Conversation History API...")
    history_response = requests.get(f'{base_url}/api/conversation/{session_id}')
    if history_response.status_code == 200:
        history = history_response.json()
        print(f"✓ Conversation retrieved: {history['message_count']} messages")

    # Test 5: Clear Conversation
    print("\n🧹 Testing Conversation Clear API...")
    clear_response = requests.delete(f'{base_url}/api/conversation/{session_id}')
    if clear_response.status_code == 200:
        print(f"✓ Conversation cleared for session: {session_id}")

    print("\n🎉 All Advanced Chatbot Tests Completed!")

if __name__ == "__main__":
    try:
        test_advanced_chatbot()
    except Exception as e:
        print(f"❌ Test failed: {e}")
