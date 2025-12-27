#!/usr/bin/env python3
"""
Test script for Skill Gap Analysis functionality
Run this with: python test_skill_gap_analysis.py
"""

import requests
import json
import time

def test_skill_gap_analysis():
    """Test the skill gap analysis API with various scenarios"""

    base_url = 'http://127.0.0.1:5000'

    print("🔍 Testing Skill Gap Analysis API")
    print("=" * 50)

    # Test Case 1: Software Engineer with programming skills
    print("\n📝 Test Case 1: Software Engineer with strong programming skills")
    test_data_1 = {
        'career': 'Computer Science & IT',
        'user_skills': ['Python', 'JavaScript', 'React', 'Node.js', 'Git', 'SQL'],
        'assessment': {
            'communication': 4,
            'problem_solving': 4,
            'analytical_thinking': 4,
            'creativity': 3,
            'leadership': 3,
            'technical_skills': 4
        }
    }

    try:
        response = requests.post(f'{base_url}/api/skill-gap-analyze', json=test_data_1)
        print(f"Status Code: {response.status_code}")

        if response.status_code == 200:
            result = response.json()
            print(f"Career: {result.get('career')}")
            print(f"Readiness Score: {result.get('readiness_score')}%")
            print(f"Skill Gaps Found: {len(result.get('skill_gaps', []))}")

            # Display top skill gaps
            gaps = result.get('skill_gaps', [])[:3]
            for gap in gaps:
                print(f"  - {gap.get('skill')} ({gap.get('status')}, {gap.get('priority')})")

            # Display learning recommendations
            recommendations = result.get('learning_recommendations', [])[:2]
            if recommendations:
                print("📚 Learning Recommendations:")
                for rec in recommendations:
                    print(f"  - {rec.get('skill')} (Time: {rec.get('time_estimate')})")
        else:
            print(f"Error: {response.text}")

    except Exception as e:
        print(f"Test Case 1 Failed: {e}")

    # Test Case 2: Data Scientist with limited skills
    print("\n📝 Test Case 2: Data Scientist with basic skills")
    test_data_2 = {
        'career': 'data science',
        'user_skills': ['Excel', 'Basic Programming', 'Statistics'],
        'assessment': {
            'communication': 3,
            'problem_solving': 3,
            'analytical_thinking': 4,
            'creativity': 2,
            'leadership': 2,
            'technical_skills': 2
        }
    }

    try:
        response = requests.post(f'{base_url}/api/skill-gap-analyze', json=test_data_2)
        print(f"Status Code: {response.status_code}")

        if response.status_code == 200:
            result = response.json()
            print(f"Career: {result.get('career')}")
            print(f"Readiness Score: {result.get('readiness_score')}%")

            if result.get('skill_gaps'):
                missing_skills = [g for g in result['skill_gaps'] if g.get('status') == 'missing']
                print(f"Missing Skills: {len(missing_skills)}")

                print("Top missing skills:")
                for gap in missing_skills[:3]:
                    print(f"  - {gap.get('skill')} ({gap.get('priority')}, {gap.get('difficulty')})")
        else:
            print(f"Error: {response.text}")

    except Exception as e:
        print(f"Test Case 2 Failed: {e}")

    # Test Case 3: Invalid career field
    print("\n📝 Test Case 3: Invalid career field")
    test_data_3 = {
        'career': 'nonexistent_career_12345',
        'user_skills': ['generic skill'],
        'assessment': {'communication': 3}
    }

    try:
        response = requests.post(f'{base_url}/api/skill-gap-analyze', json=test_data_3)
        print(f"Status Code: {response.status_code}")

        if response.status_code != 200:
            print("✅ Correctly handled invalid career field")
        else:
            print("❌ Should have failed with invalid career")

    except Exception as e:
        print(f"Test Case 3 Failed: {e}")

    # Test Case 4: Empty user skills
    print("\n📝 Test Case 4: Empty user skills")
    test_data_4 = {
        'career': 'computer science',
        'user_skills': [],
        'assessment': {
            'communication': 2,
            'problem_solving': 2,
            'technical_skills': 1
        }
    }

    try:
        response = requests.post(f'{base_url}/api/skill-gap-analyze', json=test_data_4)
        print(f"Status Code: {response.status_code}")

        if response.status_code == 200:
            result = response.json()
            print(f"Readiness Score: {result.get('readiness_score')}% (should be low)")

            gaps = result.get('skill_gaps', [])
            missing_count = len([g for g in gaps if g.get('status') == 'missing'])
            print(f"Expectedly high number of missing skills: {missing_count}")
        else:
            print(f"Error: {response.text}")

    except Exception as e:
        print(f"Test Case 4 Failed: {e}")

    # Test Case 5: Career recommendations (if available)
    print("\n📝 Test Case 5: Check career recommendations timeline")
    try:
        response = requests.post(f'{base_url}/api/skill-gap-analyze', json=test_data_1)
        if response.status_code == 200:
            result = response.json()

            timeline = result.get('timeline', {})
            if timeline:
                print("✅ 6-month timeline generated")
                # Show one month as example
                first_month = list(timeline.keys())[0] if timeline else None
                if first_month:
                    month_data = timeline[first_month]
                    skills = month_data.get('skills', [])
                    print(f"Month 1 focus: {month_data.get('focus')} ({len(skills)} skills)")
            else:
                print("⏰ Timeline not generated")
    except Exception as e:
        print(f"Test Case 5 Failed: {e}")

    print("\n🎯 Skill Gap Analysis Testing Completed!")
    print("Recommendations:")
    print("- Check frontend integration with /skill-gap-analysis route")
    print("- Test with real resume upload and analysis")
    print("- Verify timeline displays correctly on frontend")

def check_api_health():
    """Check if API is running"""
    try:
        response = requests.get('http://127.0.0.1:5000/')
        if response.status_code == 404:  # Flask default for root
            print("✅ Backend API is running on port 5000")
            return True
        return False
    except:
        print("❌ Backend API not accessible")
        return False

if __name__ == '__main__':
    print("🔧 Skill Gap Analysis Test Suite")
    print("Ensure Flask backend is running on port 5000")

    if check_api_health():
        time.sleep(1)  # Brief pause
        test_skill_gap_analysis()
    else:
        print("Please start the backend server first:")
        print("cd MINI_PRJ_FINAL_REPO/TE_prj/vite-project/backend && python app.py")
