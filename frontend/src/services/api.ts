import axios from 'axios';
import type { AnalysisResponse } from '../types/analysis';

const API_BASE_URL = 'http://localhost:8000';

export const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

export const analysisService = {
  analyzeSystem: async (code: string): Promise<AnalysisResponse> => {
    const response = await api.post('/analyze', { code });
    return response.data;
  }
};
