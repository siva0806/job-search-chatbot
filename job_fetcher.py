import random
from datetime import datetime

class JobFetcher:
    def __init__(self):
        pass

    def fetch_jobs(self):
        """
        Simulates fetching jobs from external sources.
        Returns a list of job dictionaries.
        """
        # Mock Data - In a real app, this would come from an API or scraper
        mock_jobs = [
            {
                "id": "1",
                "title": "Python Developer Intern",
                "company": "Tech Solutions Chennai",
                "location": "Chennai, Tamil Nadu",
                "description": "We are looking for a Python intern with knowledge of Django, Flask, and REST APIs. Good understanding of SQL is required.",
                "link": "https://example.com/apply/1",
                "date": datetime.now().strftime("%Y-%m-%d")
            },
            {
                "id": "2",
                "title": "Data Science Intern",
                "company": "Bangalore AI Labs",
                "location": "Bangalore, Karnataka",
                "description": "Seeking an intern for our ML team. Skills needed: Python, scikit-learn, Pandas, NumPy, and basic understanding of Neural Networks.",
                "link": "https://example.com/apply/2",
                "date": datetime.now().strftime("%Y-%m-%d")
            },
            {
                "id": "3",
                "title": "Digital Marketing Intern",
                "company": "Creative Agency",
                "location": "Coimbatore, Tamil Nadu",
                "description": "Manage social media pages, create content, and run ad campaigns. SEO knowledge is a plus.",
                "link": "https://example.com/apply/3",
                "date": datetime.now().strftime("%Y-%m-%d")
            },
            {
                "id": "4",
                "title": "Full Stack Developer Junior",
                "company": "Startup Hub",
                "location": "Bangalore, Karnataka",
                "description": "React.js and Node.js developer needed. Experience with MongoDB and AWS is preferred.",
                "link": "https://example.com/apply/4",
                "date": datetime.now().strftime("%Y-%m-%d")
            }
        ]
        
        return mock_jobs
