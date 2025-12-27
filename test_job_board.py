#!/usr/bin/env python3
"""
Test script for Job Board backend APIs
Tests the Flask API endpoints for job listing and application tracking
"""

import requests
import json
import sys
import time

BASE_URL = 'http://localhost:5000'

def test_get_jobs():
    """Test GET /api/jobs endpoint"""
    print("🔍 Testing GET /api/jobs...")

    try:
        response = requests.get(f'{BASE_URL}/api/jobs')
        print(f"   Status Code: {response.status_code}")

        if response.status_code == 200:
            data = response.json()
            jobs = data.get('jobs', [])
            print(f"   ✅ Successfully fetched {len(jobs)} jobs")
            print(f"   Filters applied: {data.get('filters_applied', {})}")
            print(f"   Total count: {data.get('total_count', 0)}")

            if jobs:
                print("   📋 Sample job:")
                job = jobs[0]
                print(f"     - Title: {job.get('title')}")
                print(f"     - Company: {job.get('company')}")
                print(f"     - Location: {job.get('location')}")
                print(f"     - Type: {job.get('type')}")

            return True
        else:
            print(f"   ❌ Failed: {response.text}")
            return False

    except Exception as e:
        print(f"   ❌ Error: {e}")
        return False

def test_get_job_details():
    """Test GET /api/jobs/<id> endpoint"""
    print("\n🔍 Testing GET /api/jobs/<id>...")

    try:
        # First get a job ID
        response = requests.get(f'{BASE_URL}/api/jobs')
        if response.status_code != 200:
            print("   ❌ Cannot test job details - failed to fetch jobs")
            return False

        jobs = response.json().get('jobs', [])
        if not jobs:
            print("   ❌ No jobs available for testing")
            return False

        job_id = jobs[0]['id']
        print(f"   Testing details for job ID: {job_id}")

        response = requests.get(f'{BASE_URL}/api/jobs/{job_id}')
        print(f"   Status Code: {response.status_code}")

        if response.status_code == 200:
            job = response.json()
            print("   ✅ Successfully fetched job details")
            print(f"   📄 Full job details: {json.dumps(job, indent=2)[:200]}...")
            return True
        else:
            print(f"   ❌ Failed: {response.text}")
            return False

    except Exception as e:
        print(f"   ❌ Error: {e}")
        return False

def test_job_application():
    """Test POST /api/jobs/apply endpoint"""
    print("\n🔍 Testing POST /api/jobs/apply...")

    try:
        # First get a job ID
        response = requests.get(f'{BASE_URL}/api/jobs')
        if response.status_code != 200:
            print("   ❌ Cannot test job application - failed to fetch jobs")
            return False

        jobs = response.json().get('jobs', [])
        if not jobs:
            print("   ❌ No jobs available for testing")
            return False

        job_id = jobs[0]['id']
        print(f"   Testing application for job ID: {job_id}")

        # Submit application
        application_data = {
            'job_id': job_id,
            'user_id': 'test_user_123',
            'notes': 'Test application from automated testing'
        }

        response = requests.post(
            f'{BASE_URL}/api/jobs/apply',
            headers={'Content-Type': 'application/json'},
            data=json.dumps(application_data)
        )

        print(f"   Status Code: {response.status_code}")

        if response.status_code == 200:
            result = response.json()
            print(f"   ✅ Application submitted successfully")
            print(f"   Application ID: {result.get('application_id')}")
            print(f"   Message: {result.get('message')}")
            return True
        elif response.status_code == 409:
            print("   ⚠️ Already applied for this job (expected for multiple runs)")
            return True
        else:
            print(f"   ❌ Failed: {response.text}")
            return False

    except Exception as e:
        print(f"   ❌ Error: {e}")
        return False

def test_get_user_applications():
    """Test GET /api/user/applications endpoint"""
    print("\n🔍 Testing GET /api/user/applications...")

    try:
        response = requests.get(f'{BASE_URL}/api/user/applications?user_id=test_user_123')
        print(f"   Status Code: {response.status_code}")

        if response.status_code == 200:
            data = response.json()
            applications = data.get('applications', [])
            stats = data.get('stats', {})
            print(f"   ✅ Successfully fetched user applications")
            print(f"   Total applications: {data.get('total_count', 0)}")
            print(f"   Stats: {stats}")

            if applications:
                print("   📋 Recent application:")
                app = applications[0]
                print(f"     - Job: {app.get('job_title')} at {app.get('company')}")
                print(f"     - Status: {app.get('status')}")
                print(f"     - Applied: {app.get('applied_date')}")

            return True
        else:
            print(f"   ❌ Failed: {response.text}")
            return False

    except Exception as e:
        print(f"   ❌ Error: {e}")
        return False

def test_job_filters():
    """Test job filtering with query parameters"""
    print("\n🔍 Testing job filtering...")

    try:
        # Test search filter
        response = requests.get(f'{BASE_URL}/api/jobs?q=engineer')
        if response.status_code == 200:
            data = response.json()
            print(f"   ✅ Search filter 'engineer': {data.get('total_count', 0)} results")
        else:
            print(f"   ❌ Search filter failed: {response.status_code}")
            return False

        # Test career field filter
        response = requests.get(f'{BASE_URL}/api/jobs?career_field=Engineering')
        if response.status_code == 200:
            data = response.json()
            print(f"   ✅ Career filter 'Engineering': {data.get('total_count', 0)} results")
        else:
            print(f"   ❌ Career filter failed: {response.status_code}")
            return False

        return True

    except Exception as e:
        print(f"   ❌ Error: {e}")
        return False

def test_job_stats():
    """Test GET /api/jobs/stats endpoint"""
    print("\n🔍 Testing GET /api/jobs/stats...")

    try:
        response = requests.get(f'{BASE_URL}/api/jobs/stats')
        print(f"   Status Code: {response.status_code}")

        if response.status_code == 200:
            stats = response.json()
            print("   ✅ Successfully fetched job statistics")
            print(f"   📊 Total jobs: {stats.get('total_jobs', 0)}")
            print(f"   🆕 Recent jobs: {stats.get('recent_jobs', 0)}")
            print(f"   📍 Career fields: {len(stats.get('career_field_distribution', {}))}")
            print(f"   📌 Applications count: {stats.get('applications_count', 0)}")
            return True
        else:
            print(f"   ❌ Failed: {response.text}")
            return False

    except Exception as e:
        print(f"   ❌ Error: {e}")
        return False

def run_all_tests():
    """Run all job board API tests"""
    print("🚀 Starting Job Board API Testing Suite")
    print("=" * 50)

    tests = [
        test_get_jobs,
        test_get_job_details,
        test_job_filters,
        test_job_stats,
        test_job_application,
        test_get_user_applications,
    ]

    passed = 0
    total = len(tests)

    start_time = time.time()

    for test in tests:
        result = test()
        if result:
            passed += 1
        time.sleep(0.5)  # Small delay between tests

    end_time = time.time()

    print("\n" + "=" * 50)
    print("🏁 Test Results Summary")
    print("=" * 50)
    print(f"Total Tests: {total}")
    print(f"Passed: {passed}")
    print(f"Failed: {total - passed}")
    print(f"{end_time - start_time:.2f}")
    print(f"Success Rate: {(passed/total)*100:.1f}%")

    if passed == total:
        print("🎉 All tests passed! Job Board API is working correctly.")
    else:
        print("⚠️ Some tests failed. Please check the backend implementation.")

    return passed == total

if __name__ == '__main__':
    try:
        success = run_all_tests()
        sys.exit(0 if success else 1)
    except KeyboardInterrupt:
        print("\n⏹️ Testing interrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n💥 Test suite crashed: {e}")
        sys.exit(1)
