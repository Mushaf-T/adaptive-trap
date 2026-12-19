const API_BASE = 'http://localhost:5000/api';

async function getJson(path: string) {
  const res = await fetch(`${API_BASE}${path}`);
  if (!res.ok) throw new Error('API failed');
  return res.json();
}

export const fetchOverview = () => getJson('/overview');
export const fetchSessions = () => getJson('/sessions');
export const fetchRisk = () => getJson('/risk');
export const fetchThreatIntel = () => getJson('/threat-intel');
export const fetchEvaluation = () => getJson('/evaluation');

export const getOverview = fetchOverview;
export const getSessions = fetchSessions;
export const getRisk = fetchRisk;
export const getThreats = fetchThreatIntel;
export const getThreatIntel = fetchThreatIntel;
export const getEvaluation = fetchEvaluation;
