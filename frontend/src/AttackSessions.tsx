import { useEffect, useState } from 'react';
import { getSessions } from './api';

export default function AttackSessions() {
  const [sessions, setSessions] = useState<any[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
   getSessions().then(d => { setSessions(Array.isArray(d) ? d : (d?.sessions ?? [])); setLoading(false); }).catch(() => setLoading(false));

  if (loading) return <p>Loading sessions...</p>;
  if (sessions.length === 0) return <p>No attack sessions yet. Backend se data aayega jab honeypot chalega.</p>;

  return (
    <div>
      <h2>Attack Sessions</h2>
      <table border={1} cellPadding={8} style={{ width: '100%', background: 'white' }}>
        <thead><tr><th>ID</th><th>Attacker IP</th><th>Country</th><th>Start Time</th></tr></thead>
        <tbody>
          {sessions.map((s: any) => (
            <tr key={s.id}><td>{s.id}</td><td>{s.attacker_ip}</td><td>{s.country || '-'}</td><td>{s.start_time}</td></tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
