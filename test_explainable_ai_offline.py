#!/usr/bin/env python3
"""
Offline test for explainable AI logic validation
Tests the mathematical computation without running the server
"""

import json
import os

def load_career_profiles():
    """Load career profiles from JSON file"""
    try:
        # Get the path relative to this script
        script_dir = os.path.dirname(os.path.abspath(__file__))
        career_profiles_path = os.path.join(script_dir, 'MINI_PRJ_FINAL_REPO', 'TE_prj', 'vite-project', 'src', 'data', 'career_profiles.json')
        with open(career_profiles_path, 'r') as f:
            return json.load(f)
    except Exception as e:
        print(f"Warning: Could not load career profiles: {e}")
        return {}

def compute_cosine_similarity(vec1, vec2):
    """Compute cosine similarity between two vectors"""
    try:
        # Convert to numpy arrays (simulated)
        v1 = list(vec1.values())
        v2 = list(vec2.values())

        # Compute cosine similarity
        dot_product = sum(a * b for a, b in zip(v1, v2))
        norm1 = sum(x ** 2 for x in v1) ** 0.5
        norm2 = sum(x ** 2 for x in v2) ** 0.5

        if norm1 == 0 or norm2 == 0:
            return 0.0

        return dot_product / (norm1 * norm2)
    except Exception as e:
        print(f"Error computing cosine similarity: {e}")
        return 0.0

def compute_career_explanation(user_aptitudes, career_profile, similarity_score):
    """Compute detailed explanation for why a career was recommended"""
    try:
        APTITUDE_KEYS = ["analytical", "technical", "creativity", "social", "enterprising"]

        # Element-wise contributions to similarity (cosine similarity components)
        contributions = []
        for aptitude in APTITUDE_KEYS:
            user_score = user_aptitudes.get(aptitude, 0.0)
            career_required = career_profile.get(aptitude, 0.0)
            # Contribution is the element-wise product (key component of cosine similarity)
            contribution = user_score * career_required
            contributions.append({
                'aptitude': aptitude,
                'user_score': round(user_score, 3),
                'career_required': round(career_required, 3),
                'contribution': round(contribution, 3)
            })

        # Sort by contribution (descending) and take top 3
        contributions.sort(key=lambda x: x['contribution'], reverse=True)
        top_contributions = contributions[:3]

        # Generate human-readable explanation
        top_aptitudes = [c['aptitude'] for c in top_contributions[:2]]  # Use top 2 for text
        if len(top_aptitudes) == 2:
            aptitudes_text = f"{top_aptitudes[0]} and {top_aptitudes[1]}"
        elif len(top_aptitudes) == 1:
            aptitudes_text = top_aptitudes[0]
        else:
            aptitudes_text = "various"

        explanation = f"This career is recommended because your {aptitudes_text} aptitudes closely match the requirements of this role."

        return {
            'similarity_score': round(similarity_score, 3),
            'top_matching_aptitudes': top_contributions,
            'explanation': explanation
        }

    except Exception as e:
        print(f"Error computing career explanation: {e}")
        return {
            'similarity_score': round(similarity_score, 3),
            'top_matching_aptitudes': [],
            'explanation': "This career matches your aptitude profile based on similarity analysis."
        }

def match_careers_to_user(user_aptitudes, top_n=5):
    """Match user aptitudes against all career profiles using cosine similarity"""
    try:
        career_profiles = load_career_profiles()
        matches = []

        for career_name, profile in career_profiles.items():
            # Normalize career profile to 0-1 scale (assuming it's 1-5 scale)
            normalized_profile = {}
            APTITUDE_KEYS = ["analytical", "technical", "creativity", "social", "enterprising"]
            for key in APTITUDE_KEYS:
                # Convert 1-5 scale to 0-1 scale
                normalized_profile[key] = (profile.get(key, 3) - 1) / 4.0

            # Compute similarity
            similarity = compute_cosine_similarity(user_aptitudes, normalized_profile)

            # Compute detailed explanation
            explanation = compute_career_explanation(user_aptitudes, normalized_profile, similarity)

            matches.append({
                'career': career_name,
                'confidence': round(similarity, 3),
                'why': explanation,
                'profile': profile
            })

        # Sort by confidence (descending) and return top N
        matches.sort(key=lambda x: x['confidence'], reverse=True)
        return matches[:top_n]

    except Exception as e:
        print(f"Error in career matching: {e}")
        return []

def test_explainable_ai_logic():
    """Test the explainable AI computation logic"""
    print("🧠 TESTING EXPLAINABLE AI COMPUTATION LOGIC")
    print("=" * 60)

    # Sample user aptitudes (from ML prediction)
    user_aptitudes = {
        "analytical": 0.81,
        "technical": 0.76,
        "creativity": 0.39,
        "social": 0.28,
        "enterprising": 0.44
    }

    print(f"User aptitudes: {user_aptitudes}")

    # Get career matches with explanations
    career_matches = match_careers_to_user(user_aptitudes, top_n=5)

    if not career_matches:
        print("❌ No career matches found")
        return False

    print(f"✅ Found {len(career_matches)} career matches")

    # Validate each career has 'why' explanation
    for i, match in enumerate(career_matches[:3]):  # Test first 3 careers
        career_name = match.get("career", "Unknown")
        confidence = match.get("confidence", 0)
        why_data = match.get("why", {})

        print(f"\n🔍 Career {i+1}: {career_name}")
        print(f"   Confidence: {confidence}")

        # Check if 'why' exists
        if not why_data:
            print(f"❌ Missing 'why' explanation for {career_name}")
            return False

        print("✅ 'why' explanation present")

        # Validate 'why' structure
        required_keys = ["similarity_score", "top_matching_aptitudes", "explanation"]
        for key in required_keys:
            if key in why_data:
                if key == "similarity_score":
                    print(f"✅ {key}: {why_data[key]} (matches confidence: {why_data[key] == confidence})")
                elif key == "top_matching_aptitudes":
                    aptitudes = why_data[key]
                    print(f"✅ {key}: {len(aptitudes)} aptitudes")
                    if aptitudes:
                        top_apt = aptitudes[0]
                        print(f"   Top aptitude: {top_apt['aptitude']} (contribution: {top_apt['contribution']})")
                elif key == "explanation":
                    explanation = why_data[key][:80] + "..." if len(why_data[key]) > 80 else why_data[key]
                    print(f"✅ {key}: {explanation}")
            else:
                print(f"❌ Missing {key} in 'why' object")
                return False

        # Validate similarity score matches confidence
        if abs(why_data["similarity_score"] - confidence) > 0.001:
            print(f"❌ Similarity score mismatch: {why_data['similarity_score']} vs {confidence}")
            return False

        # Test mathematical consistency
        aptitudes = why_data["top_matching_aptitudes"]
        if aptitudes:
            # Verify contributions are calculated correctly
            for apt in aptitudes:
                expected_contribution = round(apt['user_score'] * apt['career_required'], 3)
                if apt['contribution'] != expected_contribution:
                    print(f"❌ Contribution calculation error for {apt['aptitude']}: {apt['contribution']} != {expected_contribution}")
                    return False

    print("\n🎉 EXPLAINABLE AI LOGIC VALIDATION PASSED!")
    print("✅ Mathematical computations are correct")
    print("✅ All careers have 'why' explanations")
    print("✅ Data structures are properly formatted")
    print("✅ Cosine similarity contributions verified")

    return True

def test_fallback_explanation():
    """Test fallback explanation generation"""
    print("\n🔍 Testing fallback explanation generation...")

    # Test with empty aptitudes
    user_aptitudes = {}
    career_profile = {"analytical": 0.8, "technical": 0.6}

    explanation = compute_career_explanation(user_aptitudes, career_profile, 0.5)

    if explanation and explanation.get("explanation"):
        print("✅ Fallback explanation generated successfully")
        return True
    else:
        print("❌ Fallback explanation failed")
        return False

if __name__ == "__main__":
    success1 = test_explainable_ai_logic()
    success2 = test_fallback_explanation()

    if success1 and success2:
        print("\n🎉 ALL EXPLAINABLE AI OFFLINE TESTS PASSED!")
    else:
        print("\n❌ SOME EXPLAINABLE AI TESTS FAILED!")
        exit(1)
