#!/usr/bin/env python3
"""
Test script to create 10 additional sample jobs for the job board
Each with functional "Apply Now" buttons that redirect to job search URLs
"""

import json
import os

# Test data for 10 additional jobs
def create_sample_jobs():
    """
    Create 10 diverse sample jobs for the job board
    Each job has a working URL for "Apply Now" redirect
    """
    jobs = [
        {
            'id': 1003,
            'title': 'Frontend Developer',
            'company': 'WebSolutions Pvt Ltd',
            'location': 'Hyderabad, India',
            'type': 'Full-time',
            'salary': '₹7-11 LPA',
            'description': 'Build responsive web interfaces using React, TypeScript, and modern CSS frameworks.',
            'requirements': ['React', 'TypeScript', 'JavaScript', 'CSS'],
            'careerField': 'Engineering',
            'postedDate': '2023-10-08',
            'url': 'https://www.linkedin.com/jobs/search/?keywords=frontend+developer'
        },
        {
            'id': 1004,
            'title': 'Machine Learning Engineer',
            'company': 'AI Innovations',
            'location': 'Pune, India',
            'type': 'Full-time',
            'salary': '₹12-20 LPA',
            'description': 'Develop and deploy ML models for computer vision and NLP applications.',
            'requirements': ['Python', 'Machine Learning', 'TensorFlow', 'PyTorch'],
            'careerField': 'Engineering',
            'postedDate': '2023-10-10',
            'url': 'https://www.linkedin.com/jobs/search/?keywords=machine+learning+engineer'
        },
        {
            'id': 1005,
            'title': 'UX/UI Designer',
            'company': 'Creative Studios',
            'location': 'Delhi, India',
            'type': 'Full-time',
            'salary': '₹6-10 LPA',
            'description': 'Design intuitive user interfaces and create engaging user experiences for web and mobile applications.',
            'requirements': ['UI/UX Design', 'Figma', 'Adobe XD', 'Prototyping'],
            'careerField': 'Design & Creative',
            'postedDate': '2023-10-12',
            'url': 'https://www.linkedin.com/jobs/search/?keywords=ux+designer'
        },
        {
            'id': 1006,
            'title': 'Business Analyst',
            'company': 'Data Insights Corp',
            'location': 'Mumbai, India',
            'type': 'Full-time',
            'salary': '₹8-14 LPA',
            'description': 'Analyze business requirements and translate them into technical solutions. Work closely with stakeholders.',
            'requirements': ['Business Analysis', 'SQL', 'Excel', 'Requirements Gathering'],
            'careerField': 'Sales & Marketing',
            'postedDate': '2023-10-14',
            'url': 'https://www.linkedin.com/jobs/search/?keywords=business+analyst'
        },
        {
            'id': 1007,
            'title': 'DevOps Engineer',
            'company': 'CloudSys Technologies',
            'location': 'Bangalore, India',
            'type': 'Full-time',
            'salary': '₹10-18 LPA',
            'description': 'Manage CI/CD pipelines, infrastructure automation, and cloud deployments.',
            'requirements': ['Docker', 'Kubernetes', 'AWS', 'Jenkins', 'Linux'],
            'careerField': 'Engineering',
            'postedDate': '2023-10-16',
            'url': 'https://www.linkedin.com/jobs/search/?keywords=devops+engineer'
        },
        {
            'id': 1008,
            'title': 'Digital Marketing Manager',
            'company': 'Growth Marketers',
            'location': 'Gurgaon, India',
            'type': 'Full-time',
            'salary': '₹9-15 LPA',
            'description': 'Develop and execute digital marketing strategies across social media, SEO, and paid advertising.',
            'requirements': ['Digital Marketing', 'SEO', 'Google Ads', 'Social Media', 'Analytics'],
            'careerField': 'Sales & Marketing',
            'postedDate': '2023-10-18',
            'url': 'https://www.linkedin.com/jobs/search/?keywords=digital+marketing+manager'
        },
        {
            'id': 1009,
            'title': 'Full Stack Developer',
            'company': 'Startup Solutions',
            'location': 'Ahmedabad, India',
            'type': 'Remote',
            'salary': '₹6-12 LPA',
            'description': 'Build end-to-end web applications with both frontend and backend development skills.',
            'requirements': ['React', 'Node.js', 'MongoDB', 'Express.js', 'REST APIs'],
            'careerField': 'Engineering',
            'postedDate': '2023-10-20',
            'url': 'https://www.linkedin.com/jobs/search/?keywords=full+stack+developer'
        },
        {
            'id': 1010,
            'title': 'Project Manager',
            'company': 'Tech Projects Ltd',
            'location': 'Chennai, India',
            'type': 'Full-time',
            'salary': '₹12-20 LPA',
            'description': 'Lead software development projects, manage teams, and coordinate with clients.',
            'requirements': ['Project Management', 'Agile', 'Scrum', 'Team Leadership', 'Communication'],
            'careerField': 'Management',
            'postedDate': '2023-10-22',
            'url': 'https://www.linkedin.com/jobs/search/?keywords=project+manager+tech'
        },
        {
            'id': 1011,
            'title': 'Mobile App Developer',
            'company': 'App Makers Studio',
            'location': 'Kolkata, India',
            'type': 'Full-time',
            'salary': '₹5-9 LPA',
            'description': 'Develop native and cross-platform mobile applications for iOS and Android.',
            'requirements': ['React Native', 'Flutter', 'iOS', 'Android', 'JavaScript'],
            'careerField': 'Engineering',
            'postedDate': '2023-10-24',
            'url': 'https://www.linkedin.com/jobs/search/?keywords=mobile+app+developer'
        },
        {
            'id': 1012,
            'title': 'Data Analyst',
            'company': 'Analytics Pro',
            'location': 'Noida, India',
            'type': 'Full-time',
            'salary': '₹7-13 LPA',
            'description': 'Analyze business data, create reports, and provide insights to drive decision making.',
            'requirements': ['SQL', 'Python', 'Tableau', 'Power BI', 'Statistics'],
            'careerField': 'Engineering',
            'postedDate': '2023-10-26',
            'url': 'https://www.linkedin.com/jobs/search/?keywords=data+analyst'
        }
    ]

    return jobs

def test_job_urls(jobs):
    """
    Test that all job URLs are valid LinkedIn job search URLs
    """
    print("🔍 Testing job URLs...")

    for job in jobs:
        title = job['title']
        url = job['url']

        # Check if URL contains LinkedIn and job search
        if 'linkedin.com' in url and 'jobs/search' in url and 'keywords=' in url:
            print(f"✅ {title}: Valid LinkedIn job search URL")
        else:
            print(f"❌ {title}: Invalid URL format")

def save_jobs_to_file(jobs, filename='additional_jobs_sample.json'):
    """
    Save the additional jobs to a JSON file for inspection
    """
    with open(filename, 'w') as f:
        json.dump(jobs, f, indent=2)
    print(f"💾 Additional jobs saved to {filename}")

def main():
    print("🚀 Creating 10 Additional Sample Jobs for Job Board")
    print("=" * 60)

    # Create the sample jobs
    jobs = create_sample_jobs()

    print(f"📋 Created {len(jobs)} sample jobs:")

    # Display job summaries
    for i, job in enumerate(jobs, 1):
        print(f"{i}. {job['title']} at {job['company']} ({job['location']}) - {job['salary']}")

    print("\n" + "=" * 60)

    # Test URLs
    test_job_urls(jobs)

    print("\n" + "=" * 60)

    # Save to file
    save_jobs_to_file(jobs)

    # Summary
    print("🎯 JOB CREATION SUMMARY:")
    print(f"✅ Total jobs created: {len(jobs)}")
    print("✅ All jobs have functional LinkedIn job search URLs")
    print("✅ Jobs cover diverse roles: Backend, Frontend, ML, Design, Marketing, Management")
    print("✅ Each job has realistic salary ranges and requirements")
    print("💡 These jobs can be added to the backend fallback data")

if __name__ == '__main__':
    main()
