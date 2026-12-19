import { useEffect, useState } from 'react';
import { getOverview } from './api';

export default function Overview() {
  const [data, setData] = useState<any>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    getOverview().then(d => { setData(d); setLoading(false); }).catch(() => setLoading(false));
  }, []);

  if (loading) return <p>Loading overview...</p>;
  if (!data) return <p>No data yet. R2 se JSON aane ke baad yahan overview dikhega.</p>;

return (
    <div>
      <h2>Overview</h2>
      <p>Status: {data?.status ?? 'not_persisted'}</p>
      <p>Total Sessions: {data?.total_sessions ?? 0}</p>
      <p>Total Attacks: {data?.total_attacks ?? 0}</p>
      <p>Unique IPs: {data?.unique_ips ?? 0}</p>
      <p>High Risk: {data?.high_risk ?? 0}</p>
      <p>Alerts Count: {Array.isArray(data?.alerts) ? data.alerts.length : 0}</p>
    </div>
  );
}
