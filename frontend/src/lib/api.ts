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
    const response = await apiClient.post<QueryResponse>('/api/v1/query/', request);
    return response.data;
  },

  getHistory: async (): Promise<string[]> => {
    const response = await apiClient.get<string[]>('/api/v1/query/history');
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
    request: UploadRequest | FormData,
    onProgress?: (progress: number) => void
  ): Promise<UploadedDocument> => {
    let formData: FormData;
    
    if (request instanceof FormData) {
      formData = request;
    } else {
      formData = new FormData();
      if (request.file) {
        formData.append('file', request.file);
      } else if (request.url) {
        formData.append('url', request.url);
      } else if (request.text) {
        formData.append('text', request.text);
      }
      formData.append('type', request.type);
    }

    const response = await apiClient.post<any>(
      '/api/v1/ingest/file',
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

    // Convert backend response to UploadedDocument format
    const data = response.data;
    return {
      id: data.document_id,
      name: data.filename,
      type: 'text',
      size: 0,
      uploadedAt: new Date(),
      status: data.status === 'success' ? 'completed' : 'processing',
      progress: 100
    };
  },

  getDocuments: async (): Promise<UploadedDocument[]> => {
    const response = await apiClient.get<any[]>('/api/v1/documents/list');
    
    // Convert backend format to frontend format
    return response.data.map((doc: any) => ({
      id: doc.id,
      name: doc.filename,
      type: doc.mime_type?.startsWith('image') ? 'image' as const : 
            doc.mime_type?.startsWith('audio') ? 'audio' as const : 'text' as const,
      size: doc.file_size || 0,
      uploadedAt: new Date(doc.uploaded_at),
      status: doc.status === 'completed' ? 'completed' as const :
              doc.status === 'error' ? 'error' as const :
              doc.status === 'processing' ? 'processing' as const : 'uploading' as const,
      progress: doc.status === 'completed' ? 100 : 0,
      chunks: doc.chunk_count
    }));
  },

  deleteDocument: async (documentId: string): Promise<void> => {
    await apiClient.delete(`/api/v1/documents/${documentId}`);
  },
};

// Settings endpoints
export const settingsAPI = {
  getSettings: async (): Promise<SystemSettings> => {
    try {
      const response = await apiClient.get<any>('/api/v1/config/api-keys');
      const apiKeys: any[] = [];
      
      if (response.data.configured) {
        for (const provider of response.data.configured) {
          apiKeys.push({
            provider: provider as any,
            key: response.data.api_keys[provider] || '',
            isValid: true
          });
        }
      }
      
      return {
        apiKeys,
        defaultParameters: {
          topK: 5,
          temperature: 0.7,
          maxTokens: 2000,
          topP: 0.9,
          frequencyPenalty: 0
        },
        indexName: 'default',
        chunkSize: 512,
        chunkOverlap: 50
      };
    } catch (error) {
      return {
        apiKeys: [],
        defaultParameters: {
          topK: 5,
          temperature: 0.7,
          maxTokens: 2000,
          topP: 0.9,
          frequencyPenalty: 0
        },
        indexName: 'default',
        chunkSize: 512,
        chunkOverlap: 50
      };
    }
  },

  updateSettings: async (settings: Partial<SystemSettings>): Promise<SystemSettings> => {
    // Save API keys if provided
    if (settings.apiKeys) {
      for (const apiKey of settings.apiKeys) {
        if (apiKey.key) {
          await apiClient.post('/api/v1/config/api-keys', null, {
            params: { provider: apiKey.provider, api_key: apiKey.key }
          });
        }
      }
    }
    return settings as SystemSettings;
  },

  validateAPIKey: async (provider: string, key: string): Promise<boolean> => {
    try {
      await apiClient.post('/api/v1/config/api-keys', null, {
        params: { provider, api_key: key }
      });
      return true;
    } catch (error) {
      return false;
    }
  },

  rebuildIndex: async (): Promise<{ success: boolean; message: string }> => {
    return { success: true, message: 'Index rebuild not implemented yet' };
  },
};

// Evaluation endpoints
export const evaluationAPI = {
  uploadTestSet: async (testCases: TestCase[]): Promise<{ count: number }> => {
    const response = await apiClient.post<{ count: number }>(
      '/api/v1/evaluate/test-set',
      { testCases }
    );
    return response.data;
  },

  runEvaluation: async (
    testSetId: string,
    models: string[]
  ): Promise<EvaluationResult[]> => {
    const response = await apiClient.post<EvaluationResult[]>(
      '/api/v1/evaluate/run',
      { testSetId, models }
    );
    return response.data;
  },

  getMetrics: async (): Promise<any> => {
    const response = await apiClient.get('/api/v1/evaluate/metrics');
    return response.data;
  },
};
