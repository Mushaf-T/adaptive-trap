const API_BASE = '/api/v1';

export interface ApiEnvelope<T> {
  success: boolean;
  data: T | null;
  error: { code: string; message: string } | null;
}

async function requestJson<T>(path: string, init?: RequestInit): Promise<T> {
  const res = await fetch(`${API_BASE}${path}`, init);
  const payload: ApiEnvelope<T> = await res.json();
  if (!res.ok || !payload.success || payload.data === null) {
    throw new Error(payload.error?.message || `API failed (${res.status})`);
  }
  return payload.data;
}

export const parseLogsCsv = (file: File, sourceHint?: string) => {
  const formData = new FormData();
  formData.append('file', file);
  if (sourceHint) formData.append('source_hint', sourceHint);
  return requestJson('/logs/parse', { method: 'POST', body: formData });
};

export const createAnalysis = (events: Record<string, unknown>[]) =>
  requestJson('/analysis', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ events }),
  });

export const reconstructSessions = (events: Record<string, unknown>[]) =>
  requestJson('/sessions/reconstruct', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ events }),
  });

export const listAlerts = (analysisId?: string) => {
  const query = analysisId ? `?analysis_id=${encodeURIComponent(analysisId)}` : '';
  return requestJson(`/alerts${query}`);
};

export const queryAssistant = (question: string) =>
  requestJson('/assistant/query', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ question }),
  });

// Temporary compatibility adapters so existing dashboard tabs don't 404
export const fetchOverview = () => listAlerts();
export const fetchSessions = () => Promise.resolve({ sessions: [], status: 'requires_events' });
export const fetchRisk = () => Promise.resolve({ status: 'r3_pending_pr1' });
export const fetchThreatIntel = () => listAlerts();
export const fetchEvaluation = () => Promise.resolve({ status: 'not_available_in_v1' });

export const getOverview = fetchOverview;
export const getSessions = fetchSessions;
export const getRisk = fetchRisk;
export const getThreats = fetchThreatIntel;
export const getThreatIntel = fetchThreatIntel;
export const getEvaluation = fetchEvaluation;
