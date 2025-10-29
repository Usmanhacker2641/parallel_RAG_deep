import axios from 'axios';
import type { 
  QueryParameters, 
  ModelResponse, 
  Chunk, 
  UploadedDocument,
  SystemSettings,
  TestCase,
  EvaluationResult 
} from '@/types';

const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';

export const apiClient = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
  timeout: 120000, // 2 minutes for long-running queries
});

// Query endpoints
export interface QueryRequest {
  query: string;
  models: string[];
  parameters: QueryParameters;
}

export interface QueryResponse {
  responses: ModelResponse[];
  chunks: Chunk[];
  queryId: string;
}

export const queryAPI = {
  execute: async (request: QueryRequest): Promise<QueryResponse> => {
    const response = await apiClient.post<QueryResponse>('/api/query', request);
    return response.data;
  },

  getHistory: async (): Promise<string[]> => {
    const response = await apiClient.get<string[]>('/api/query/history');
    return response.data;
  },
};

// Upload endpoints
export interface UploadRequest {
  file?: File;
  url?: string;
  text?: string;
  type: 'file' | 'url' | 'text';
}

export const uploadAPI = {
  uploadDocument: async (
    request: UploadRequest,
    onProgress?: (progress: number) => void
  ): Promise<UploadedDocument> => {
    const formData = new FormData();
    
    if (request.file) {
      formData.append('file', request.file);
    } else if (request.url) {
      formData.append('url', request.url);
    } else if (request.text) {
      formData.append('text', request.text);
    }
    
    formData.append('type', request.type);

    const response = await apiClient.post<UploadedDocument>(
      '/api/upload',
      formData,
      {
        headers: {
          'Content-Type': 'multipart/form-data',
        },
        onUploadProgress: (progressEvent) => {
          if (onProgress && progressEvent.total) {
            const progress = (progressEvent.loaded / progressEvent.total) * 100;
            onProgress(progress);
          }
        },
      }
    );

    return response.data;
  },

  getDocuments: async (): Promise<UploadedDocument[]> => {
    const response = await apiClient.get<UploadedDocument[]>('/api/upload/documents');
    return response.data;
  },

  deleteDocument: async (documentId: string): Promise<void> => {
    await apiClient.delete(`/api/upload/documents/${documentId}`);
  },
};

// Settings endpoints
export const settingsAPI = {
  getSettings: async (): Promise<SystemSettings> => {
    const response = await apiClient.get<SystemSettings>('/api/settings');
    return response.data;
  },

  updateSettings: async (settings: Partial<SystemSettings>): Promise<SystemSettings> => {
    const response = await apiClient.put<SystemSettings>('/api/settings', settings);
    return response.data;
  },

  validateAPIKey: async (provider: string, key: string): Promise<boolean> => {
    const response = await apiClient.post<{ valid: boolean }>(
      '/api/settings/validate-key',
      { provider, key }
    );
    return response.data.valid;
  },

  rebuildIndex: async (): Promise<{ success: boolean; message: string }> => {
    const response = await apiClient.post<{ success: boolean; message: string }>(
      '/api/settings/rebuild-index'
    );
    return response.data;
  },
};

// Evaluation endpoints
export const evaluationAPI = {
  uploadTestSet: async (testCases: TestCase[]): Promise<{ count: number }> => {
    const response = await apiClient.post<{ count: number }>(
      '/api/evaluation/test-set',
      { testCases }
    );
    return response.data;
  },

  runEvaluation: async (
    testSetId: string,
    models: string[]
  ): Promise<EvaluationResult[]> => {
    const response = await apiClient.post<EvaluationResult[]>(
      '/api/evaluation/run',
      { testSetId, models }
    );
    return response.data;
  },

  getMetrics: async (): Promise<any> => {
    const response = await apiClient.get('/api/evaluation/metrics');
    return response.data;
  },
};
