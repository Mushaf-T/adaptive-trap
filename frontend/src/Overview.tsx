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
      <p>Total Sessions: {data.total_sessions}</p>
      <p>Total Attacks: {data.total_attacks}</p>
      <p>Unique IPs: {data.unique_ips}</p>
      <p>High Risk: {data.high_risk}</p>
    </div>
  );
}
