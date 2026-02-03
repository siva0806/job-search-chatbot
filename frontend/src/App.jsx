import { useState } from 'react';
import ResumeUploader from './components/ResumeUploader';
import JobFeed from './components/JobFeed';

function App() {
  const [refreshJobs, setRefreshJobs] = useState(0);

  return (
    <>
      <header>
        <h1>Internship Matcher</h1>
        <h2>Find your perfect role with AI-powered matching</h2>
      </header>

      <main>
        <ResumeUploader onUploadComplete={() => setRefreshJobs(prev => prev + 1)} />
        <JobFeed refreshTrigger={refreshJobs} />
      </main>
    </>
  );
}

export default App;
