import { useEffect, useState } from 'react';
import { getEvaluation } from './api';

export default function Evaluation() {
  const [data, setData] = useState<any>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
   getEvaluation().then(d => { const payload = d && typeof d === 'object' ? (d.evaluation ?? d.metrics ?? d.data ?? d) : null; setData(payload); setLoading(false); }).catch(() => setLoading(false));
}, []);
  if (loading) return <p>Loading evaluation...</p>;
  if (!data) return <p>No evaluation data yet. R2 se JSON aane ke baad yahan evaluation dikhegi.</p>;

  return (
    <div>
      <h2>Evaluation</h2>
     <p>Accuracy: {data?.accuracy ?? '-'}</p>
      <p>Precision: {data?.precision ?? '-'}</p>
      <p>Recall: {data?.recall ?? '-'}</p>
      <p>F1 Score: {data?.f1_score ?? '-'}</p>
      <p>{data.summary || ''}</p>
    </div>
  );
}
