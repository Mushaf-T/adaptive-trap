
import { useState } from 'react';
import { AnalysisResponse, createAnalysis } from './api';

export default function LogsHistory() {
  const [file, setFile] = useState<File | null>(null);
  const [analysis, setAnalysis] = useState<AnalysisResponse | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  const handleUpload = async () => {
    if (!file) {
      setError('Please select a CSV file first.');
      return;
    }

    setLoading(true);
    setError('');
    setAnalysis(null);

    try {
      const formData = new FormData();
      formData.append('file', file);

      const parseResponse = await fetch('/api/v1/logs/parse', {
        method: 'POST',
        body: formData,
      });

      const parsed = await parseResponse.json();

      if (!parseResponse.ok || !parsed.success || !parsed.data) {
        throw new Error(
          parsed.detail?.error?.message ||
          parsed.error?.message ||
          'CSV parsing failed.'
        );
      }

      const events = Array.isArray(parsed.data.normalized_events)
        ? parsed.data.normalized_events
        : [];

      if (events.length === 0) {
        throw new Error('No valid events were found in the CSV file.');
      }

      const result = await createAnalysis(events);
      setAnalysis(result);
    } catch (err) {
      setError(
        err instanceof Error ? err.message : 'Unable to process CSV.'
      );
    } finally {
      setLoading(false);
    }
  };

  return (
    <section>
      <h2>Logs and History</h2>
      <p>Upload a CSV log file to normalize events and run analysis.</p>

      <input
        type="file"
        accept=".csv,text/csv"
        onChange={(e) => {
          setFile(e.target.files?.[0] ?? null);
          setAnalysis(null);
          setError('');
        }}
      />

      <button
        onClick={handleUpload}
        disabled={loading || !file}
        style={{ marginLeft: 10 }}
      >
        {loading ? 'Processing...' : 'Upload and Analyze'}
      </button>

      {error && <p style={{ color: 'red' }}>{error}</p>}

      {analysis && (
        <div style={{ background: 'white', padding: 15, marginTop: 20 }}>
          <h3>Analysis Completed</h3>

          <p>Analysis ID: {analysis.analysis_id}</p>
          <p>Events: {analysis.results.events.length}</p>
          <p>Sessions: {analysis.results.sessions.length}</p>
          <p>Alerts: {analysis.results.alerts.length}</p>

          <p>
            Risk Score: {analysis.results.risk_assessment.score}/100
          </p>

          <p>
            Risk Level: {analysis.results.risk_assessment.level}
          </p>

          <p>
            Report Status: {analysis.report_status ?? 'unknown'}
          </p>
        </div>
      )}
    </section>
  );
}
