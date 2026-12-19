import { useEffect, useState } from 'react';
import { Bar } from 'react-chartjs-2';
import { Chart as ChartJS, CategoryScale, LinearScale, BarElement, Title } from 'chart.js';
import { fetchOverview } from '../api';

ChartJS.register(CategoryScale, LinearScale, BarElement, Title);

export default function Overview() {
  const [data, setData] = useState<any>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  useEffect(() => {
    fetchOverview()
      .then(res => { setData(res.data); setLoading(false); })
      .catch(() => { setError('Backend se connect nahi ho raha. Flask backend on hai?'); setLoading(false); });
  }, []);

  if (loading) return <p>Loading overview...</p>;
  if (error) return <p style={{color:'red'}}>{error}</p>;
  if (!data) return <p>No data available from backend.</p>;

  return (
    <div>
      <h2>Overview</h2>
      <p>Total Sessions: {data.total_sessions}</p>
      <p>Suspicious Activities: {data.suspicious_activities}</p>
      <p>Threats Blocked: {data.threats_blocked}</p>
      <Bar data={{
        labels: ['Sessions', 'Suspicious', 'Threats'],
        datasets: [{ label: 'Statistics', data: [data.total_sessions, data.suspicious_activities, data.threats_blocked], backgroundColor: '#4e73df' }]
      }} />
    </div>
  );
}
