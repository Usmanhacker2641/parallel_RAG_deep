import { create } from 'zustand';
import { QueryParameters, ModelResponse, Chunk } from '@/types';

interface QueryStore {
  // Current query state
  currentQuery: string;
  selectedModels: string[];
  parameters: QueryParameters;
  
  // Response state
  responses: ModelResponse[];
  retrievedChunks: Chunk[];
  
  // UI state
  isLoading: boolean;
  error: string | null;
  
  // Query history
  queryHistory: string[];
  
  // Actions
  setCurrentQuery: (query: string) => void;
  setSelectedModels: (models: string[]) => void;
  updateParameter: <K extends keyof QueryParameters>(
    key: K,
    value: QueryParameters[K]
  ) => void;
  resetParameters: () => void;
  setResponses: (responses: ModelResponse[]) => void;
  updateResponse: (modelId: string, update: Partial<ModelResponse>) => void;
  setRetrievedChunks: (chunks: Chunk[]) => void;
  setLoading: (loading: boolean) => void;
  setError: (error: string | null) => void;
  addToHistory: (query: string) => void;
  clearHistory: () => void;
  reset: () => void;
}

const defaultParameters: QueryParameters = {
  temperature: 0.7,
  topP: 0.9,
  frequencyPenalty: 0,
  maxTokens: 512,
  topK: 5,
};

export const useQueryStore = create<QueryStore>((set) => ({
  // Initial state
  currentQuery: '',
  selectedModels: [],
  parameters: defaultParameters,
  responses: [],
  retrievedChunks: [],
  isLoading: false,
  error: null,
  queryHistory: [],

  // Actions
  setCurrentQuery: (query) => set({ currentQuery: query }),
  
  setSelectedModels: (models) => {
    if (models.length <= 5) {
      set({ selectedModels: models });
    }
  },
  
  updateParameter: (key, value) =>
    set((state) => ({
      parameters: { ...state.parameters, [key]: value },
    })),
  
  resetParameters: () => set({ parameters: defaultParameters }),
  
  setResponses: (responses) => set({ responses }),
  
  updateResponse: (modelId, update) =>
    set((state) => ({
      responses: state.responses.map((r) =>
        r.modelId === modelId ? { ...r, ...update } : r
      ),
    })),
  
  setRetrievedChunks: (chunks) => set({ retrievedChunks: chunks }),
  
  setLoading: (loading) => set({ isLoading: loading }),
  
  setError: (error) => set({ error }),
  
  addToHistory: (query) =>
    set((state) => ({
      queryHistory: [query, ...state.queryHistory.filter((q) => q !== query)].slice(0, 20),
    })),
  
  clearHistory: () => set({ queryHistory: [] }),
  
  reset: () =>
    set({
      currentQuery: '',
      responses: [],
      retrievedChunks: [],
      isLoading: false,
      error: null,
    }),
}));
