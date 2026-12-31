
import { useState } from 'react';
import { getAnalysis, AnalysisResults } from './api';

export default function Overview() {
  const [analysisId, setAnalysisId] = useState(
    '879d5189-ba27-405c-b29f-75d40c5706e5'
  );

  const [data, setData] = useState<AnalysisResults | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  const loadOverview = async () => {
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
        err instanceof Error ? err.message : 'Unable to load overview.'
      );
    } finally {
      setLoading(false);
    }
  };

  const uniqueIPs = data
    ? new Set(data.events.map(event => event.source_ip).filter(Boolean)).size
    : 0;

  const highRisk =
    data &&
    ['high', 'critical'].includes(
      data.risk_assessment.level.toLowerCase()
    );

  return (
    <section>
      <h2>Overview</h2>
      <p>Adaptive Trap security analysis summary.</p>

      <div style={{ display: 'flex', gap: 10, flexWrap: 'wrap' }}>
        <input
          value={analysisId}
          onChange={e => setAnalysisId(e.target.value)}
          placeholder="Enter analysis ID"
          style={{ padding: 10, minWidth: 280 }}
        />

        <button onClick={loadOverview} disabled={loading}>
          {loading ? 'Loading...' : 'Load Overview'}
        </button>
      </div>

      {error && <p style={{ color: 'red' }}>{error}</p>}

      {data && (
        <>
          <p>
            Status: <strong>Analysis retrieved successfully</strong>
          </p>

          <div
            style={{
              display: 'grid',
              gridTemplateColumns: 'repeat(auto-fit, minmax(180px, 1fr))',
              gap: 15,
              marginTop: 20,
            }}
          >
            {[
              ['Total Events', data.events.length],
              ['Total Sessions', data.sessions.length],
              ['Unique IPs', uniqueIPs],
              ['Detected Alerts', data.alerts.length],
              ['Risk Score', `${data.risk_assessment.score}/100`],
              ['High/Critical Risk', highRisk ? 'Yes' : 'No'],
            ].map(([label, value]) => (
              <div
                key={String(label)}
                style={{
                  background: 'white',
                  padding: 20,
                  borderRadius: 8,
                  border: '1px solid #ddd',
                }}
              >
                <p style={{ color: '#555' }}>{label}</p>
                <h2>{value}</h2>
              </div>
            ))}
          </div>

          <h3>Risk Assessment</h3>
          <p>Risk Level: {data.risk_assessment.level}</p>
          <p>{data.risk_assessment.explanation}</p>
        </>
      )}
    </section>
  );
}
