import logging
import os
from fastapi import FastAPI, HTTPException, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional

# Import existing logic
from matcher import ResumeMatcher
from job_fetcher import JobFetcher
from notifier import EmailNotifier

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

app = FastAPI(title="Internship Notification System API")

# Configure CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all for development
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Models
class Job(BaseModel):
    title: str
    company: str
    description: str
    location: str
    link: str
    match_score: float

class NotificationRequest(BaseModel):
    email: str
    jobs: List[Job]

# Global State (Mock Database)
class AppState:
    resume_text: str = ""
    jobs: List[dict] = []

state = AppState()

@app.on_event("startup")
def startup_event():
    # Load default resume if exists
    if os.path.exists("resume.txt"):
        with open("resume.txt", "r", encoding="utf-8") as f:
            state.resume_text = f.read()
        logging.info("Loaded default resume.txt")

@app.get("/")
def read_root():
    return {"message": "Internship Notification System API is running"}

@app.post("/resume")
async def upload_resume(files: Optional[UploadFile] = File(None), text: Optional[str] = Form(None)):
    """Upload resume as file or text"""
    if text:
        state.resume_text = text
    elif files:
        content = await files.read()
        state.resume_text = content.decode("utf-8")
    else:
        raise HTTPException(status_code=400, detail="No resume provided")
    
    # Save to file for persistence
    with open("resume.txt", "w", encoding="utf-8") as f:
        f.write(state.resume_text)
        
    return {"message": "Resume updated successfully"}

@app.get("/resume")
def get_resume():
    return {"resume_text": state.resume_text}

@app.get("/jobs")
def get_jobs(threshold: int = 10):
    """Fetch and match jobs"""
    if not state.resume_text:
        raise HTTPException(status_code=400, detail="Resume not found. Please upload one first.")

    fetcher = JobFetcher()
    jobs = fetcher.fetch_jobs()
    
    matcher = ResumeMatcher(state.resume_text)
    matched_jobs = matcher.match_jobs(jobs)
    
    # Filter by threshold
    high_matches = [job for job in matched_jobs if job.get('match_score', 0) >= threshold]
    state.jobs = high_matches # Cache for notification
    
    return high_matches

@app.post("/notify")
def notify_user(req: NotificationRequest):
    """Send email notification"""
    # NOTE: Credentials should be env vars in production
    email_user = "sivakaruna2003@gmail.com"
    email_pass = "cfpn zqni eeat jenc" # Updated from user input
    
    notifier = EmailNotifier(email_user, email_pass)
    
    # Convert Pydantic models back to dict for existing notifier
    job_dicts = [job.dict() for job in req.jobs]
    
    try:
        notifier.send_notification(req.email, job_dicts)
        return {"message": f"Email sent to {req.email}"}
    except Exception as e:
        logging.error(f"Email failed: {e}")
        raise HTTPException(status_code=500, detail=str(e))
