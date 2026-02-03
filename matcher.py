import logging
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

class ResumeMatcher:
    def __init__(self, resume_text):
        """
        Initialize the matcher with the user's resume text.
        """
        self.resume_text = resume_text
        self.vectorizer = TfidfVectorizer(stop_words='english')
        
    def match_jobs(self, jobs):
        """
        Compare the resume against a list of job descriptions.
        Returns the jobs with an added 'match_score' attribute.
        """
        if not jobs:
            return []

        # Prepare the corpus: Resume is the first document, followed by job descriptions
        job_descriptions = [job['description'] for job in jobs]
        corpus = [self.resume_text] + job_descriptions
        
        try:
            tfidf_matrix = self.vectorizer.fit_transform(corpus)
            
            # Calculate cosine similarity between the resume (index 0) and all jobs (indices 1 to N)
            # cosine_similarity returns a matrix, we want the first row (resume vs others)
            cosine_sim = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:]).flatten()
            
            scored_jobs = []
            for i, score in enumerate(cosine_sim):
                job = jobs[i].copy()
                # Convert score to percentage (0-100)
                job['match_score'] = round(score * 100, 2)
                scored_jobs.append(job)
                
            # Sort by match score descending
            scored_jobs.sort(key=lambda x: x['match_score'], reverse=True)
            
            return scored_jobs
            
        except Exception as e:
            logging.error(f"Error during matching: {e}")
            return []
