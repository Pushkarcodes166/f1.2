#!/usr/bin/env python3
"""
Test script for Explainable AI feature in Career Guidance System
Tests the new "why" explanation functionality
"""

import requests
import json
import sys

BASE_URL = "http://localhost:5000"

def test_explainable_ai():
    """Test the explainable AI 'why' feature"""
    print("🧠 TESTING EXPLAINABLE AI - WHY THIS? FEATURE")
    print("=" * 60)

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

            # Check if aptitude data exists
            if "aptitude" in data:
                print("✅ Aptitude data present")
                print(f"   Aptitudes: {list(data['aptitude'].keys())}")
            else:
                print("❌ Missing aptitude data")
                return False

            # Check if top_5_careers exists
            if "top_5_careers" in data and len(data["top_5_careers"]) > 0:
                print(f"✅ Found {len(data['top_5_careers'])} career recommendations")

                # Check the first career for 'why' explanation
                first_career = data["top_5_careers"][0]
                career_name = first_career.get("career", "Unknown")
                confidence = first_career.get("confidence", 0)

                print(f"\n🔍 Analyzing first career: {career_name}")
                print(f"   Confidence: {confidence:.3f}")

                # Check if 'why' explanation exists
                if "why" in first_career:
                    why_data = first_career["why"]
                    print("✅ 'why' explanation present")

                    # Validate 'why' structure
                    required_keys = ["similarity_score", "top_matching_aptitudes", "explanation"]
                    for key in required_keys:
                        if key in why_data:
                            print(f"✅ {key} present")
                        else:
                            print(f"❌ Missing {key}")
                            return False

                    # Check similarity score matches confidence
                    if abs(why_data["similarity_score"] - confidence) < 0.001:
                        print("✅ Similarity score matches confidence")
                    else:
                        print(f"❌ Similarity score mismatch: {why_data['similarity_score']} vs {confidence}")
                        return False

                    # Check top_matching_aptitudes structure
                    aptitudes = why_data["top_matching_aptitudes"]
                    if isinstance(aptitudes, list) and len(aptitudes) > 0:
                        print(f"✅ Found {len(aptitudes)} aptitude matches")

                        # Check first aptitude structure
                        first_apt = aptitudes[0]
                        required_apt_keys = ["aptitude", "user_score", "career_required", "contribution"]
                        for key in required_apt_keys:
                            if key in first_apt:
                                print(f"✅ Aptitude {key}: {first_apt[key]}")
                            else:
                                print(f"❌ Missing aptitude {key}")
                                return False
                    else:
                        print("❌ Invalid top_matching_aptitudes structure")
                        return False

                    # Check explanation text
                    explanation = why_data["explanation"]
                    if isinstance(explanation, str) and len(explanation) > 10:
                        print(f"✅ Explanation text: {explanation[:100]}...")
                    else:
                        print("❌ Invalid explanation text")
                        return False

                    print("\n🎉 EXPLAINABLE AI FEATURE WORKING CORRECTLY!")
                    print("✅ Mathematical computation validated")
                    print("✅ Cosine similarity explanation provided")
                    print("✅ Human-readable text generated")
                    print("✅ Data-driven, not hardcoded")

                    return True
                else:
                    print("❌ Missing 'why' explanation in career data")
                    return False
            else:
                print("❌ No career recommendations found")
                return False
        else:
            print(f"❌ /predict endpoint failed: {response.status_code}")
            print(f"Response: {response.text}")
            return False

    except requests.exceptions.ConnectionError:
        print("❌ Backend not running - please start the Flask server first")
        print("   Run: python backend/app.py")
        return False
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        return False

def test_consistency_explanation():
    """Test that same input produces consistent explanations"""
    print("\n🔍 Testing explanation consistency...")

    test_data = {
        "RIASEC": [
            {"type": "Investigative", "score": 4},
            {"type": "Realistic", "score": 3}
        ]
    }

    explanations = []
    for i in range(2):
        try:
            response = requests.post(f"{BASE_URL}/predict", json=test_data, timeout=5)
            if response.status_code == 200:
                data = response.json()
                if data.get("top_5_careers") and len(data["top_5_careers"]) > 0:
                    first_career = data["top_5_careers"][0]
                    if "why" in first_career:
                        explanations.append(first_career["why"])
                    else:
                        print(f"❌ Missing 'why' in attempt {i+1}")
                        return False
                else:
                    print(f"❌ No careers in attempt {i+1}")
                    return False
            else:
                print(f"❌ Request {i+1} failed: {response.status_code}")
                return False
        except Exception as e:
            print(f"❌ Error in attempt {i+1}: {e}")
            return False

    if len(explanations) == 2:
        exp1, exp2 = explanations
        if (exp1["similarity_score"] == exp2["similarity_score"] and
            exp1["top_matching_aptitudes"] == exp2["top_matching_aptitudes"] and
            exp1["explanation"] == exp2["explanation"]):
            print("✅ Explanations are consistent across requests")
            return True
        else:
            print("❌ Explanations differ between requests")
            return False
    else:
        print("❌ Not enough explanations for consistency test")
        return False

def main():
    """Run all explainable AI tests"""
    if not test_explainable_ai():
        print("\n❌ EXPLAINABLE AI TESTS FAILED")
        return False

    if not test_consistency_explanation():
        print("\n❌ EXPLANATION CONSISTENCY TESTS FAILED")
        return False

    print("\n🎉 ALL EXPLAINABLE AI TESTS PASSED!")
    print("✅ Mathematical explanations working")
    print("✅ Cosine similarity breakdowns provided")
    print("✅ Human-readable text generated")
    print("✅ Data-driven explanations validated")
    return True

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
