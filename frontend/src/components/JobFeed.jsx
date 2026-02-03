import { useState, useEffect } from 'react';

export default function JobFeed({ refreshTrigger }) {
    const [jobs, setJobs] = useState([]);
    const [loading, setLoading] = useState(false);
    const [notifying, setNotifying] = useState(false);

    useEffect(() => {
        fetchJobs();
    }, [refreshTrigger]);

    const fetchJobs = async () => {
        setLoading(true);
        try {
            // Add timestamp to prevent caching
            const res = await fetch(`/jobs?t=${Date.now()}`);
            if (!res.ok) throw new Error('Failed to fetch jobs');
            const data = await res.json();
            setJobs(data);
        } catch (error) {
            console.error(error);
        } finally {
            setLoading(false);
        }
    };

    const [email, setEmail] = useState('sivakaruna2003@gmail.com');

    const handleNotify = async () => {
        setNotifying(true);
        try {
            const res = await fetch('/notify', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    email: email,
                    jobs: jobs
                }),
            });

            const data = await res.json();

            if (!res.ok) {
                throw new Error(data.detail || 'Failed to send email');
            }

            alert('Notification Email Sent Successfully!');
        } catch (error) {
            console.error(error);
            alert(`Error: ${error.message}`);
        } finally {
            setNotifying(false);
        }
    };

    if (loading) return <div className="loading-spinner"></div>;

    return (
        <div style={{ marginTop: '3rem' }}>
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '1rem' }}>
                <h3 style={{ margin: 0 }}>Matched Internships ({jobs.length})</h3>
                {jobs.length > 0 && (
                    <div style={{ display: 'flex', gap: '0.5rem' }}>
                        <input
                            type="email"
                            value={email}
                            onChange={(e) => setEmail(e.target.value)}
                            placeholder="Enter your email"
                            style={{ padding: '0.5rem', borderRadius: '6px', border: 'none', minWidth: '250px' }}
                        />
                        <button onClick={handleNotify} disabled={notifying} style={{ background: 'var(--success)' }}>
                            {notifying ? 'Sending...' : 'Notify Me'}
                        </button>
                    </div>
                )}
            </div>

            {jobs.length === 0 ? (
                <p style={{ color: 'var(--text-muted)' }}>No matches found yet. Upload a resume to start.</p>
            ) : (
                <div className="job-grid">
                    {jobs.map((job, idx) => (
                        <div key={idx} className="job-card">
                            <div className="job-company">{job.company}</div>
                            <div style={{ fontSize: '0.85rem', color: '#888', marginBottom: '0.5rem' }}>{job.location}</div>
                            <h4 className="job-title">{job.title}</h4>
                            <p style={{ fontSize: '0.9rem', color: 'var(--text-muted)', marginBottom: '1rem' }}>
                                {job.description.substring(0, 100)}...
                            </p>
                            <div className="match-badge">
                                {typeof job.match_score === 'number' ? job.match_score.toFixed(1) : job.match_score}% Match
                            </div>
                        </div>
                    ))}
                </div>
            )}
        </div>
    );
}
