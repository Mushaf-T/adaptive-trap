
import { useState } from 'react';
import { getReport, ReportResponse } from './api';

export default function AIReports() {
  const [analysisId, setAnalysisId] = useState(
    '879d5189-ba27-405c-b29f-75d40c5706e5'
  );

  const [report, setReport] = useState<ReportResponse | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  const handleLoadReport = async () => {
    if (!analysisId.trim()) {
      setError('Please enter an analysis ID.');
      return;
    }

    setLoading(true);
    setError('');
    setReport(null);

    try {
      const result = await getReport(analysisId.trim());
      setReport(result);
    } catch (err) {
      setError(
        err instanceof Error ? err.message : 'Unable to load report.'
      );
    } finally {
      setLoading(false);
    }
  };

  return (
    <section>
      <h2>AI Security Reports</h2>

      <label htmlFor="analysisId">Analysis ID</label>

      <div style={{ display: 'flex', gap: 10, marginTop: 8, flexWrap: 'wrap' }}>
        <input
          id="analysisId"
          value={analysisId}
          onChange={(e) => setAnalysisId(e.target.value)}
          placeholder="Enter analysis ID"
          style={{ padding: 10, minWidth: 280 }}
        />

        <button onClick={handleLoadReport} disabled={loading}>
          {loading ? 'Loading...' : 'Load Report'}
        </button>
      </div>

      {error && <p style={{ color: 'red' }}>{error}</p>}

      {report && (
        <div style={{ background: 'white', padding: 20, marginTop: 20 }}>
          <h3>Report Summary</h3>
          <p>Report Status: {report.report.status}</p>
          <p>Risk Score: {report.report.risk_score}/100</p>
          <p>Risk Level: {report.report.risk_level}</p>

          <h3>AI Explanation</h3>
          <pre style={{ whiteSpace: 'pre-wrap', fontFamily: 'Arial' }}>
            {report.report.ai_report}
          </pre>

          <h3>Retrieved Knowledge</h3>
          <p>{report.report.retrieved_context}</p>

          <h3>Original Detection Explanation</h3>
          <p>{report.original_risk_assessment.explanation}</p>

          <h3>Alerts</h3>
          <p>{report.report.alerts.length} alerts</p>

          <h3>Recommendations</h3>
          {report.report.recommendations.length > 0 ? (
            <ul>
              {report.report.recommendations.map((item, index) => (
                <li key={index}>{String(item)}</li>
              ))}
            </ul>
          ) : (
            <p>No recommendations available.</p>
          )}
        </div>
      )}
    </section>
  );
}
