import { useState } from 'react';

export default function ResumeUploader({ onUploadComplete }) {
    const [resumeText, setResumeText] = useState('');
    const [loading, setLoading] = useState(false);

    const handleSubmit = async () => {
        if (!resumeText.trim()) return;

        setLoading(true);
        try {
            const formData = new FormData();
            formData.append('text', resumeText);

            await fetch('/resume', {
                method: 'POST',
                body: formData,
            });

            onUploadComplete();
        } catch (error) {
            console.error('Upload failed:', error);
            alert('Failed to upload resume');
        } finally {
            setLoading(false);
        }
    };

    return (
        <div className="card">
            <h3>1. Upload Your Resume</h3>
            <p style={{ color: 'var(--text-muted)', marginBottom: '1rem' }}>
                Paste your resume text below to match with relevant internships.
            </p>
            <textarea
                value={resumeText}
                onChange={(e) => setResumeText(e.target.value)}
                placeholder="Paste your resume content here (e.g., Skills: Python, React...)"
            />
            <div style={{ textAlign: 'right' }}>
                <button onClick={handleSubmit} disabled={loading || !resumeText}>
                    {loading ? 'Processing...' : 'Save & Continue'}
                </button>
            </div>
        </div>
    );
}
