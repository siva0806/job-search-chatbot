import logging
import os
from matcher import ResumeMatcher
from job_fetcher import JobFetcher
from notifier import EmailNotifier

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def main():
    print("==========================================")
    print("   Internship Notification System v1.0    ")
    print("==========================================")

    # 1. Load Resume
    resume_path = "resume.txt"
    if not os.path.exists(resume_path):
        logging.error(f"Resume file not found at {resume_path}. Please create it.")
        return

    with open(resume_path, "r", encoding="utf-8") as f:
        resume_text = f.read()
    
    logging.info("Resume loaded successfully.")

    # 2. Initialize Components
    matcher = ResumeMatcher(resume_text)
    fetcher = JobFetcher()
    
    # NOTE: For security, use environment variables or a config file in production.
    # We are using dummy credentials for the mock run.
    email_user = "sivakaruna2003@gmail.com" 
    email_pass = "cfpn zqni eeat jenc"
    notifier = EmailNotifier(email_user, email_pass)

    # 3. Fetch Jobs
    logging.info("Fetching new internship postings...")
    jobs = fetcher.fetch_jobs()
    logging.info(f"Found {len(jobs)} jobs.")

    # 4. Match Jobs
    logging.info("Matching jobs against your resume...")
    matched_jobs = matcher.match_jobs(jobs)

    # Filter for high matches (e.g., > 10%)
    # Since our mock resume and jobs are small, we use a low threshold for demo.
    threshold = 10 
    high_matches = [job for job in matched_jobs if job['match_score'] >= threshold]

    logging.info(f"Found {len(high_matches)} jobs with match score >= {threshold}%.")

    for job in high_matches:
        print(f"   [MATCH {job['match_score']}%] {job['title']} @ {job['company']}")

    # 5. Notify
    if high_matches:
        logging.info("Sending email notification...")
        # Change this to your actual email to test receiving
        recipient_email = "sivakaruna2003@gmail.com" 
        notifier.send_notification(recipient_email, high_matches)
    else:
        logging.info("No high matches found today.")

    print("==========================================")
    print("   Process Completed Successfully         ")
    print("==========================================")

if __name__ == "__main__":
    main()
