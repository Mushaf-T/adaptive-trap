import { useEffect, useState } from 'react';
import { getRisk } from './api';

export default function RiskAnalysis() {
  const [data, setData] = useState<any[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
  getRisk().then(d => { setData(Array.isArray(d) ? d : (d?.risk ?? d?.items ?? [])); setLoading(false); }).catch(() => setLoading(false));

  if (loading) return <p>Loading risk analysis...</p>;
  if (data.length === 0) return <p>No risk data yet. R2 se JSON aane ke baad yahan risk dikhega.</p>;

  return (
    <div>
      <h2>Risk Analysis</h2>
      <table border={1} cellPadding={8} style={{ width: '100%', background: 'white' }}>
        <thead><tr><th>IP</th><th>Risk Score</th><th>Level</th></tr></thead>
        <tbody>
         (Array.isArray(data) ? data : []).map((r: any, i: number) => (
            <tr key={i}><td>{r.ip || r.attacker_ip}</td><td>{r.score || r.risk_score}</td><td>{r.level || '-'}</td></tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
