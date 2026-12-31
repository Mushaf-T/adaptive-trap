
import { useState } from 'react';
import { getAnalysis, AnalysisResults } from './api';

export default function LiveMonitoring() {
  const [analysisId, setAnalysisId] = useState(
    '879d5189-ba27-405c-b29f-75d40c5706e5'
  );

  const [data, setData] = useState<AnalysisResults | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  const loadEvents = async () => {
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
        err instanceof Error ? err.message : 'Unable to load events.'
      );
    } finally {
      setLoading(false);
    }
  };

  return (
    <section>
      <h2>Live Monitoring</h2>
      <p>View SSH, HTTP and FTP events received by the backend.</p>

      <div style={{ display: 'flex', gap: 10, flexWrap: 'wrap' }}>
        <input
          value={analysisId}
          onChange={e => setAnalysisId(e.target.value)}
          placeholder="Enter analysis ID"
          style={{ padding: 10, minWidth: 280 }}
        />

        <button onClick={loadEvents} disabled={loading}>
          {loading ? 'Loading...' : 'Load Events'}
        </button>
      </div>

      {error && <p style={{ color: 'red' }}>{error}</p>}

      {data && (
        <>
          <h3>Monitoring Summary</h3>
          <p>Total Events: {data.events.length}</p>

          <p>
            SSH Events: {data.events.filter(e =>
              String(e.service).toLowerCase() === 'ssh'
            ).length}
          </p>

          <p>
            HTTP Events: {data.events.filter(e =>
              ['http', 'web'].includes(String(e.service).toLowerCase())
            ).length}
          </p>

          <p>
            FTP Events: {data.events.filter(e =>
              String(e.service).toLowerCase() === 'ftp'
            ).length}
          </p>

          <h3>Event Details</h3>

          {data.events.length === 0 ? (
            <p>No events available in this analysis.</p>
          ) : (
            <table
              border={1}
              cellPadding={8}
              style={{ width: '100%', background: 'white' }}
            >
              <thead>
                <tr>
                  <th>Timestamp</th>
                  <th>Source IP</th>
                  <th>Service</th>
                  <th>Event Type</th>
                  <th>Username</th>
                </tr>
              </thead>

              <tbody>
                {data.events.map((event, index) => (
                  <tr key={String(event.event_id ?? index)}>
                    <td>{String(event.timestamp ?? '-')}</td>
                    <td>{String(event.source_ip ?? '-')}</td>
                    <td>{String(event.service ?? '-')}</td>
                    <td>{String(event.event_type ?? '-')}</td>
                    <td>{String(event.username ?? '-')}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          )}
        </>
      )}
    </section>
  );
}
