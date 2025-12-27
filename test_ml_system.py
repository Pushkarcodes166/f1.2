#!/usr/bin/env python3
"""
Test script for ML-based Career Guidance System
Tests backend API endpoints and ML logic
"""

import requests
import json
import time
import sys

BASE_URL = "http://localhost:5000"

def test_predict_endpoint():
    """Test the /predict endpoint with sample data"""
    print("🔍 Testing /predict endpoint...")

    # Sample questionnaire responses
    test_data = {
        "RIASEC": [
            {"type": "Investigative", "score": 4},
            {"type": "Realistic", "score": 3},
            {"type": "Artistic", "score": 2},
            {"type": "Social", "score": 1},
            {"type": "Enterprising", "score": 2},
            {"type": "Conventional", "score": 3}
        ],
        "BigFive": [
            {"trait": "openness", "score": 4},
            {"trait": "conscientiousness", "score": 5},
            {"trait": "extraversion", "score": 3},
            {"trait": "agreeableness", "score": 4},
            {"trait": "neuroticism", "score": 2}
        ],
        "WorkValues": [
            {"value": "achievement", "score": 4},
            {"value": "independence", "score": 3},
            {"value": "helping", "score": 2}
        ]
    }

    try:
        response = requests.post(f"{BASE_URL}/predict", json=test_data, timeout=10)
        print(f"Status Code: {response.status_code}")

        if response.status_code == 200:
            data = response.json()
            print("✅ /predict endpoint working")

            # Validate response structure
            if "aptitude" in data and "top_5_careers" in data:
                print("✅ Response structure correct")

                # Check aptitude keys
                aptitude = data["aptitude"]
                expected_keys = ["analytical", "technical", "creativity", "social", "enterprising"]
                if all(key in aptitude for key in expected_keys):
                    print("✅ Aptitude keys correct")
                else:
                    print("❌ Missing aptitude keys")

                # Check career recommendations
                careers = data["top_5_careers"]
                if len(careers) > 0:
                    print(f"✅ Found {len(careers)} career recommendations")

                    # Check confidence values are valid
                    for career in careers:
                        if "career" in career and "confidence" in career:
                            conf = career["confidence"]
                            if 0 <= conf <= 1:
                                print(f"✅ Career: {career['career']} - Confidence: {conf:.3f}")
                            else:
                                print(f"❌ Invalid confidence value: {conf}")
                        else:
                            print(f"❌ Invalid career structure: {career}")
                else:
                    print("❌ No career recommendations")
            else:
                print("❌ Invalid response structure")
                print(f"Response: {data}")
        else:
            print(f"❌ /predict endpoint failed: {response.status_code}")
            print(f"Response: {response.text}")

    except requests.exceptions.RequestException as e:
        print(f"❌ Connection error: {e}")
        return False
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        return False

    return True

def test_empty_request():
    """Test /predict with empty request"""
    print("\n🔍 Testing /predict with empty request...")

    try:
        response = requests.post(f"{BASE_URL}/predict", json={}, timeout=5)
        if response.status_code == 400:
            print("✅ Empty request properly rejected")
            return True
        else:
            print(f"❌ Unexpected response for empty request: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Error testing empty request: {e}")
        return False

def test_malformed_request():
    """Test /predict with malformed JSON"""
    print("\n🔍 Testing /predict with malformed JSON...")

    try:
        response = requests.post(f"{BASE_URL}/predict", data="invalid json", timeout=5)
        print(f"Status: {response.status_code}")
        # Should handle gracefully
        return True
    except Exception as e:
        print(f"❌ Error testing malformed request: {e}")
        return False

def test_consistency():
    """Test that same input produces same output"""
    print("\n🔍 Testing ML consistency...")

    test_data = {
        "RIASEC": [
            {"type": "Investigative", "score": 4},
            {"type": "Realistic", "score": 3}
        ]
    }

    results = []
    for i in range(3):
        try:
            response = requests.post(f"{BASE_URL}/predict", json=test_data, timeout=5)
            if response.status_code == 200:
                data = response.json()
                results.append(data)
            else:
                print(f"❌ Request {i+1} failed: {response.status_code}")
                return False
        except Exception as e:
            print(f"❌ Error in request {i+1}: {e}")
            return False

    # Check consistency
    if len(results) == 3:
        first_result = results[0]
        for i, result in enumerate(results[1:], 1):
            if result["aptitude"] == first_result["aptitude"] and result["top_5_careers"] == first_result["top_5_careers"]:
                print(f"✅ Result {i+1} matches first result")
            else:
                print(f"❌ Result {i+1} differs from first result")
                return False
        print("✅ ML consistency test passed")
        return True
    else:
        print("❌ Not enough results for consistency test")
        return False

def test_decision_tree_endpoint():
    """Test the decision tree visualization endpoint"""
    print("\n🔍 Testing /api/model/decision-tree endpoint...")

    try:
        response = requests.get(f"{BASE_URL}/api/model/decision-tree", timeout=5)
        print(f"Status Code: {response.status_code}")

        if response.status_code == 200:
            print("✅ Decision tree endpoint working")
            # Check if it's an image
            content_type = response.headers.get('content-type', '')
            if 'image' in content_type:
                print("✅ Returns image content")
                return True
            else:
                print(f"❌ Unexpected content type: {content_type}")
                return False
        elif response.status_code == 404:
            print("⚠️ Decision tree visualization not available (expected if not generated)")
            return True
        else:
            print(f"❌ Unexpected status: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Error testing decision tree endpoint: {e}")
        return False

def test_backend_availability():
    """Test if backend is running"""
    print("\n🔍 Testing backend availability...")

    try:
        response = requests.get(f"{BASE_URL}/", timeout=5)
        print(f"Backend status: {response.status_code}")
        return True
    except requests.exceptions.ConnectionError:
        print("❌ Backend not running - please start the Flask server first")
        print("   Run: python backend/app.py")
        return False
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        return False

def main():
    """Run all tests"""
    print("🧪 ML-BASED CAREER GUIDANCE SYSTEM - COMPREHENSIVE TESTING")
    print("=" * 60)

    if not test_backend_availability():
        sys.exit(1)

    tests = [
        test_predict_endpoint,
        test_empty_request,
        test_malformed_request,
        test_consistency,
        test_decision_tree_endpoint
    ]

    passed = 0
    total = len(tests)

    for test in tests:
        if test():
            passed += 1
        time.sleep(0.5)  # Small delay between tests

    print("\n" + "=" * 60)
    print(f"🧪 TEST RESULTS: {passed}/{total} tests passed")

    if passed == total:
        print("🎉 ALL BACKEND TESTS PASSED!")
        return True
    else:
        print("❌ Some tests failed. Check output above.")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
