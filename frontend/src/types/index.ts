export type ModelProvider = 'openai' | 'google' | 'gemini' | 'anthropic' | 'meta' | 'mistral' | 'ollama';

export interface ModelConfig {
  id: string;
  name: string;
  provider: ModelProvider;
  description: string;
  maxTokens: number;
  icon: string;
}

export interface CustomModel extends ModelConfig {
  apiEndpoint: string;
  apiKey: string;
  isCustom: true;
}

export interface QueryParameters {
  temperature: number;
  topP: number;
  frequencyPenalty: number;
  maxTokens: number;
  topK: number;
}

export interface ModelResponse {
  modelId: string;
  response: string;
  latency: number;
  status: 'success' | 'error' | 'loading';
  error?: string;
  sources?: string[];
  timestamp: Date;
}

export interface Chunk {
  id: string;
  content: string;
  source: string;
  score: number;
  metadata?: Record<string, any>;
}

export type DocumentType = 'text' | 'pdf' | 'docx' | 'image' | 'audio';

export interface UploadedDocument {
  id: string;
  name: string;
  type: DocumentType;
  size: number;
  uploadedAt: Date;
  status: 'uploading' | 'processing' | 'completed' | 'error';
  progress: number;
  error?: string;
}

export interface APIKey {
  provider: ModelProvider;
  key: string;
  isValid: boolean;
}

export interface SystemSettings {
  apiKeys: APIKey[];
  defaultParameters: QueryParameters;
  indexName: string;
  chunkSize: number;
  chunkOverlap: number;
  customModels?: CustomModel[];
}

export interface TestCase {
  id: string;
  query: string;
  expectedAnswer?: string;
  context?: string;
}

export interface EvaluationResult {
  testCaseId: string;
  modelId: string;
  response: string;
  latency: number;
  accuracy?: number;
  relevance?: number;
}

export interface PerformanceMetrics {
  modelId: string;
  averageLatency: number;
  successRate: number;
  averageAccuracy?: number;
  totalQueries: number;
}
