import { ModelConfig } from '@/types';

export const AVAILABLE_MODELS: ModelConfig[] = [
  {
    id: 'gpt-4-turbo',
    name: 'GPT-4 Turbo',
    provider: 'openai',
    description: 'Most capable GPT-4 model with 128k context',
    maxTokens: 4096,
    icon: '🤖',
  },
  {
    id: 'gpt-3.5-turbo',
    name: 'GPT-3.5 Turbo',
    provider: 'openai',
    description: 'Fast and efficient for most tasks',
    maxTokens: 4096,
    icon: '⚡',
  },
  {
    id: 'gemini-2.0-flash',
    name: 'Gemini 2.0 Flash',
    provider: 'gemini',
    description: 'Google\'s latest and fastest Gemini model',
    maxTokens: 8192,
    icon: '🔷',
  },
  {
    id: 'claude-3-opus',
    name: 'Claude 3 Opus',
    provider: 'anthropic',
    description: 'Anthropic\'s most intelligent model',
    maxTokens: 4096,
    icon: '🟠',
  },
  {
    id: 'claude-3-sonnet',
    name: 'Claude 3 Sonnet',
    provider: 'anthropic',
    description: 'Balance of intelligence and speed',
    maxTokens: 4096,
    icon: '🟡',
  },
  {
    id: 'llama-3-70b',
    name: 'Llama 3 70B',
    provider: 'meta',
    description: 'Meta\'s open-source powerhouse',
    maxTokens: 2048,
    icon: '🦙',
  },
  {
    id: 'mistral-large',
    name: 'Mistral Large',
    provider: 'mistral',
    description: 'High-performance European model',
    maxTokens: 4096,
    icon: '🌪️',
  },
  {
    id: 'phi4-mini',
    name: 'Phi-4 Mini',
    provider: 'ollama',
    description: 'Fast local model (requires Ollama)',
    maxTokens: 2048,
    icon: '🏠',
  },
  {
    id: 'llama2',
    name: 'Llama 2',
    provider: 'ollama',
    description: 'Popular local model (requires Ollama)',
    maxTokens: 2048,
    icon: '🏠',
  },
  {
    id: 'mistral',
    name: 'Mistral (Local)',
    provider: 'ollama',
    description: 'Local Mistral model (requires Ollama)',
    maxTokens: 2048,
    icon: '🏠',
  },
];

export const getModelById = (id: string): ModelConfig | undefined => {
  return AVAILABLE_MODELS.find((model) => model.id === id);
};

export const getModelsByProvider = (provider: string): ModelConfig[] => {
  return AVAILABLE_MODELS.filter((model) => model.provider === provider);
};
