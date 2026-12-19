import { useEffect, useState } from 'react';
import { getThreatIntel } from './api';

export default function ThreatIntel() {
  const [data, setData] = useState<any[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
   getThreatIntel().then(d => { setData(Array.isArray(d) ? d : (d?.threats ?? d?.items ?? [])); setLoading(false); }).catch(() => setLoading(false));

  if (loading) return <p>Loading threat intel...</p>;
  if (data.length === 0) return <p>No threat intel yet. R2 se JSON aane ke baad yahan threats dikhenge.</p>;

  return (
    <div>
      <h2>Threat Intelligence</h2>
      <table border={1} cellPadding={8} style={{ width: '100%', background: 'white' }}>
        <thead><tr><th>IP</th><th>Type</th><th>Severity</th></tr></thead>
        <tbody>
         {(Array.isArray(data) ? data : []).map((t: any, i: number) => (
            <tr key={i}><td>{t.ip || t.attacker_ip}</td><td>{t.type || t.threat_type}</td><td>{t.severity || '-'}</td></tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
