import { useState } from 'react';
import Overview from './components/Overview';
import AttackSessions from './components/AttackSessions';
import RiskAnalysis from './components/RiskAnalysis';
import ThreatIntel from './components/ThreatIntel';
import Evaluation from './components/Evaluation';

type Tab = 'overview' | 'sessions' | 'risk' | 'threat' | 'evaluation';

export default function App() {
  const [tab, setTab] = useState<Tab>('overview');
  return (
    <div style={{ fontFamily: 'Arial', background: '#f4f6f8', minHeight: '100vh' }}>
      <header style={{ background: '#1a1a2e', color: 'white', padding: '20px' }}>
        <h1>Adaptive Trap - Dashboard</h1>
        <p>R5 - Frontend Dashboard | FYP</p>
      </header>
      <nav style={{ display: 'flex', gap: 10, padding: 15, flexWrap: 'wrap' }}>
        <button onClick={() => setTab('overview')}>1. Overview</button>
        <button onClick={() => setTab('sessions')}>2. Attack Sessions</button>
        <button onClick={() => setTab('risk')}>3. Risk Analysis</button>
        <button onClick={() => setTab('threat')}>4. Threat Intelligence</button>
        <button onClick={() => setTab('evaluation')}>5. Evaluation</button>
      </nav>
      <main style={{ padding: 20 }}>
        {tab === 'overview' && <Overview />}
        {tab === 'sessions' && <AttackSessions />}
        {tab === 'risk' && <RiskAnalysis />}
        {tab === 'threat' && <ThreatIntel />}
        {tab === 'evaluation' && <Evaluation />}
      </main>
    </div>
  );
}
