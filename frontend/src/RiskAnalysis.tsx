
import { useState } from 'react';
import { getAnalysis, AnalysisResults } from './api';

export default function RiskAnalysis() {
  const [analysisId, setAnalysisId] = useState(
    '879d5189-ba27-405c-b29f-75d40c5706e5'
  );

  const [data, setData] = useState<AnalysisResults | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  const loadAnalysis = async () => {
    if (!analysisId.trim()) {
      setError('Please enter an analysis ID.');
      return;
    }

    setLoading(true);
    setError('');
    setData(null);

    try {
      const result = await getAnalysis(analysisId.trim());
      setData(result.results);
    } catch (err) {
      setError(
        err instanceof Error
          ? err.message
          : 'Unable to load detection analysis.'
      );
    } finally {
      setLoading(false);
    }
  };

  return (
    <section>
      <h2>Detection Analysis</h2>
      <p>View original detection results from the R3 analysis engine.</p>

      <div style={{ display: 'flex', gap: 10, flexWrap: 'wrap' }}>
        <input
          value={analysisId}
          onChange={(e) => setAnalysisId(e.target.value)}
          placeholder="Enter analysis ID"
          style={{ padding: 10, minWidth: 280 }}
        />

        <button onClick={loadAnalysis} disabled={loading}>
          {loading ? 'Loading...' : 'Load Analysis'}
        </button>
      </div>

      {error && <p style={{ color: 'red' }}>{error}</p>}

      {data && (
        <div style={{ background: 'white', padding: 20, marginTop: 20 }}>
          <h3>Risk Assessment</h3>
          <p>Risk Score: <strong>{data.risk_assessment.score}/100</strong></p>
          <p>Risk Level: <strong>{data.risk_assessment.level}</strong></p>
          <p>Explanation: {data.risk_assessment.explanation}</p>

          <h3>Detection Summary</h3>
          <p>Total Events: {data.events.length}</p>
          <p>Total Sessions: {data.sessions.length}</p>
          <p>Detected Alerts: {data.alerts.length}</p>
          <p>Rejected Records: {data.rejected_records.length}</p>

          <h3>Detected Alerts</h3>
          {data.alerts.length === 0 ? (
            <p>No alerts detected in this analysis.</p>
          ) : (
            <pre style={{ whiteSpace: 'pre-wrap' }}>
              {JSON.stringify(data.alerts, null, 2)}
            </pre>
          )}

          <h3>MITRE ATT&CK Candidates</h3>
          {data.mitre_candidates.length === 0 ? (
            <p>No MITRE candidates available.</p>
          ) : (
            <pre style={{ whiteSpace: 'pre-wrap' }}>
              {JSON.stringify(data.mitre_candidates, null, 2)}
            </pre>
          )}

          <h3>Recommendations</h3>
          {data.recommendations.length === 0 ? (
            <p>No recommendations available.</p>
          ) : (
            <pre style={{ whiteSpace: 'pre-wrap' }}>
              {JSON.stringify(data.recommendations, null, 2)}
            </pre>
          )}
        </div>
      )}
    </section>
  );
}
