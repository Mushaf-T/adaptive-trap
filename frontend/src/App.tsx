
import { useState } from 'react';
import Overview from './Overview';
import LiveMonitoring from './LiveMonitoring';
import RiskAnalysis from './RiskAnalysis';
import AIReports from './AIReports';
import LogsHistory from './LogsHistory';

type Tab =
  | 'overview'
  | 'monitoring'
  | 'detection'
  | 'reports'
  | 'history';

export default function App() {
  const [tab, setTab] = useState<Tab>('overview');

  const buttonStyle = (active: boolean) => ({
    padding: '12px 18px',
    border: 'none',
    borderRadius: 6,
    cursor: 'pointer',
    background: active ? '#3949ab' : '#e8eaf6',
    color: active ? 'white' : '#222',
    fontWeight: 600 as const,
  });

  return (
    <div
      style={{
        fontFamily: 'Arial, sans-serif',
        background: '#f4f6f8',
        minHeight: '100vh',
      }}
    >
      <header
        style={{
          background: '#1a1a2e',
          color: 'white',
          padding: '22px',
        }}
      >
        <h1>Adaptive Trap</h1>
        <p>Adaptive Hybrid Honeypot — Security Dashboard</p>
      </header>

      <nav
        style={{
          display: 'flex',
          gap: 10,
          padding: 15,
          flexWrap: 'wrap',
        }}
      >
        <button style={buttonStyle(tab === 'overview')} onClick={() => setTab('overview')}>
          Overview
        </button>

        <button style={buttonStyle(tab === 'monitoring')} onClick={() => setTab('monitoring')}>
          Live Monitoring
        </button>

        <button style={buttonStyle(tab === 'detection')} onClick={() => setTab('detection')}>
          Detection Analysis
        </button>

        <button style={buttonStyle(tab === 'reports')} onClick={() => setTab('reports')}>
          AI Reports
        </button>

        <button style={buttonStyle(tab === 'history')} onClick={() => setTab('history')}>
          Logs and History
        </button>
      </nav>

      <main style={{ padding: 20 }}>
        {tab === 'overview' && <Overview />}
        {tab === 'monitoring' && <LiveMonitoring />}
        {tab === 'detection' && <RiskAnalysis />}
        {tab === 'reports' && <AIReports />}
        {tab === 'history' && <LogsHistory />}
      </main>
    </div>
  );
}
