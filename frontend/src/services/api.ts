import axios from 'axios';
import type { AnalysisResponse, AvailableModelsResponse } from '../types';

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || '/api/v1';

const api = axios.create({
  baseURL: API_BASE_URL,
  timeout: 600000, // 10 minutes for long-running LLM analysis (first model load takes time)
});

export const apiService = {
  /**
   * Holt die Liste der verfügbaren LLM-Modelle
   */
  async getAvailableModels(): Promise<AvailableModelsResponse> {
    const response = await api.get<AvailableModelsResponse>('/models');
    return response.data;
  },

  /**
   * Startet die Analyse der Übersetzung
   */
  async analyzeTranslation(
    originalFile: File,
    translatedFile: File,
    selectedModels: string[]
  ): Promise<AnalysisResponse> {
    const formData = new FormData();
    formData.append('original_file', originalFile);
    formData.append('translated_file', translatedFile);
    formData.append('selected_models', selectedModels.join(','));

    const response = await api.post<AnalysisResponse>('/analyze', formData, {
      headers: {
        'Content-Type': 'multipart/form-data',
      },
    });

    return response.data;
  },

  /**
   * Health check
   */
  async healthCheck(): Promise<{ status: string; service: string }> {
    const response = await api.get('/health');
    return response.data;
  },
};
