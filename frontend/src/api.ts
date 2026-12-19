import axios from 'axios';

const API_BASE = 'http://localhost:5000/api';

export const api = axios.create({
  baseURL: API_BASE,
  timeout: 5000,
});

export const fetchOverview = () => api.get('/overview');
export const fetchSessions = () => api.get('/sessions');
export const fetchRisk = () => api.get('/risk');
export const fetchThreatIntel = () => api.get('/threat-intel');
export const fetchEvaluation = () => api.get('/evaluation');
