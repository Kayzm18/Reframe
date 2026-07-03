import React, { useState, useEffect } from 'react';
import axios from 'axios';
import './App.css';

function App() {
  const [healthStatus, setHealthStatus] = useState(null);
  const [pipelineStatus, setPipelineStatus] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    checkHealth();
    checkPipeline();
  }, []);

  const checkHealth = async () => {
    try {
      const response = await axios.get('/health');
      setHealthStatus(response.data);
    } catch (error) {
      console.error('Health check failed:', error);
      setHealthStatus({ status: 'error', message: error.message });
    } finally {
      setLoading(false);
    }
  };

  const checkPipeline = async () => {
    try {
      const response = await axios.get('/api/v1/pipeline/status');
      setPipelineStatus(response.data);
    } catch (error) {
      console.error('Pipeline check failed:', error);
    }
  };

  return (
    <div className="App">
      <header className="App-header">
        <h1>🎬 Reframe</h1>
        <p>Video Processing Pipeline</p>
      </header>

      <main className="App-main">
        <div className="status-container">
          <div className="status-card">
            <h2>API Health</h2>
            {loading ? (
              <p>Checking...</p>
            ) : healthStatus ? (
              <div>
                <p className={`status ${healthStatus.status}`}>
                  Status: {healthStatus.status}
                </p>
                {healthStatus.service && <p>Service: {healthStatus.service}</p>}
                {healthStatus.version && <p>Version: {healthStatus.version}</p>}
              </div>
            ) : (
              <p className="status error">Unable to connect</p>
            )}
          </div>

          <div className="status-card">
            <h2>Pipeline Status</h2>
            {pipelineStatus ? (
              <div>
                <p className="status healthy">Pipeline: {pipelineStatus.pipeline}</p>
                {pipelineStatus.processors && (
                  <div>
                    <h3>Available Processors:</h3>
                    <ul>
                      {pipelineStatus.processors.map((processor, index) => (
                        <li key={index}>{processor}</li>
                      ))}
                    </ul>
                  </div>
                )}
              </div>
            ) : (
              <p>Loading pipeline status...</p>
            )}
          </div>
        </div>

        <div className="info-section">
          <h2>Getting Started</h2>
          <p>This is the Reframe video processing application.</p>
          <p>The backend API is running and ready to process videos.</p>
        </div>
      </main>
    </div>
  );
}

export default App;

// Made with Bob
