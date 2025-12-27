import os
import google.generativeai as genai
from dotenv import load_dotenv

# Load environment variables from backend .env file
load_dotenv(dotenv_path='MINI_PRJ_FINAL_REPO/TE_prj/vite-project/backend/.env')

# Test the Gemini API key directly
def test_gemini_key():
    api_key = os.getenv('GEMINI_API_KEY')
    print(f"API Key loaded: {'Yes' if api_key else 'No'}")

    if not api_key:
        print("❌ No API key found in environment variables")
        return False

    try:
        # Configure Gemini
        genai.configure(api_key=api_key)
        print("✅ API key configured successfully")

        # Check available models
        print("Checking available models...")
        try:
            models = genai.list_models()
            gemini_models = [model.name for model in models if 'gemini' in model.name.lower()]
            print(f"Available Gemini models: {gemini_models}")
        except Exception as e:
            print(f"Could not list models: {e}")

        # Try different model names in order of preference
        model_names = ['gemini-2.5-flash', 'gemini-flash-latest', 'gemini-2.0-flash', 'gemini-1.5-flash', 'gemini-1.5-pro']
        model = None

        for model_name in model_names:
            try:
                model = genai.GenerativeModel(model_name)
                print(f"✅ Model '{model_name}' created successfully")
                break
            except Exception as e:
                print(f"❌ Model '{model_name}' failed: {e}")
                continue

        if not model:
            raise Exception("No supported Gemini model found")

        # Test with a simple prompt
        prompt = "Say 'Hello, Gemini API is working!' in one sentence"
        response = model.generate_content(prompt)
        print(f"✅ API call successful! Response: {response.text.strip()}")

        # Test career guidance prompt
        career_prompt = "Give one short tip for someone considering a career in computer science."
        career_response = model.generate_content(career_prompt)
        print(f"✅ Career guidance test: {career_response.text.strip()}")

        return True

    except Exception as e:
        print(f"❌ Gemini API error: {e}")
        return False

if __name__ == '__main__':
    print("Testing Gemini API key...\n")
    success = test_gemini_key()

    if success:
        print("\n🎉 Gemini API is working! Your chatbot should now use AI responses.")
    else:
        print("\n❌ Gemini API test failed.")
        print("\nPossible solutions:")
        print("1. Get a new API key from: https://aistudio.google.com/app/apikey")
        print("2. Make sure the key is correct (no extra spaces)")
        print("3. Enable billing on your Google Cloud project")
        print("4. Check your quotas/limits")
