import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import logging

class EmailNotifier:
    def __init__(self, email_user, email_password, smtp_server='smtp.gmail.com', smtp_port=587):
        self.email_user = email_user
        self.email_password = email_password
        self.smtp_server = smtp_server
        self.smtp_port = smtp_port

    def send_notification(self, to_email, matched_jobs):
        """
        Sends an email with the list of matched jobs.
        """
        if not matched_jobs:
            logging.info("No jobs to notify.")
            return

        subject = f"🚀 {len(matched_jobs)} New Internship Matches Found!"
        
        # Build HTML body
        body = "<h2>We found some internships that match your profile!</h2>"
        body += "<ul>"
        
        for job in matched_jobs:
            body += f"""
            <li style="margin-bottom: 15px;">
                <strong>{job['title']}</strong> at {job['company']} ({job['location']})<br>
                <em>Match Score: {job['match_score']}%</em><br>
                <a href="{job['link']}">Apply Now</a>
            </li>
            """
        body += "</ul>"
        body += "<p>Good luck!</p>"

        msg = MIMEMultipart()
        msg['From'] = self.email_user
        msg['To'] = to_email
        msg['Subject'] = subject
        msg.attach(MIMEText(body, 'html'))

        try:
            # For demonstration purposes, if credentials are dummy, we just print
            if "example.com" in self.email_user or "your_email" in self.email_user or not self.email_password:
                logging.info("--- MOCK EMAIL SENT ---")
                logging.info(f"To: {to_email}")
                logging.info(f"Subject: {subject}")
                logging.info("Body preview: " + body[:100] + "...")
                return

            server = smtplib.SMTP(self.smtp_server, self.smtp_port)
            server.starttls()
            server.login(self.email_user, self.email_password)
            text = msg.as_string()
            server.sendmail(self.email_user, to_email, text)
            server.quit()
            logging.info(f"Email sent successfully to {to_email}")
            
        except Exception as e:
            logging.error(f"Failed to send email: {e}")
