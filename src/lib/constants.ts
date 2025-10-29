export const COLORS = {
  light: {
    primary: {
      blue600: '#2563EB',
      blue500: '#3B82F6',
    },
    secondary: {
      purple600: '#7C3AED',
      purple500: '#8B5CF6',
    },
    accent: {
      green500: '#10B981',
      green400: '#34D399',
    },
    background: {
      gray50: '#F9FAFB',
    },
    surface: {
      white: '#FFFFFF',
    },
    text: {
      gray900: '#111827',
      gray500: '#6B7280',
    },
    border: {
      gray200: '#E5E7EB',
    },
    error: '#EF4444',
    warning: '#F59E0B',
  },
  dark: {
    primary: {
      blue500: '#3B82F6',
    },
    secondary: {
      purple500: '#8B5CF6',
    },
    accent: {
      green400: '#34D399',
    },
    background: {
      slate900: '#0F172A',
    },
    surface: {
      slate800: '#1E293B',
    },
    text: {
      slate100: '#F1F5F9',
      slate400: '#94A3B8',
    },
    border: {
      slate700: '#334155',
    },
  },
  gradients: {
    purple: 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)',
    pink: 'linear-gradient(135deg, #f093fb 0%, #f5576c 100%)',
    blue: 'linear-gradient(135deg, #4facfe 0%, #00f2fe 100%)',
    green: 'linear-gradient(135deg, #43e97b 0%, #38f9d7 100%)',
  },
};

export const API_CONFIG = {
  BASE_URL: process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000/api/v1',
  TIMEOUT: 120000,
  RETRY_ATTEMPTS: 3,
};

export const MODEL_LIMITS = {
  MAX_SELECTED_MODELS: 5,
  MAX_TOKENS_DEFAULT: 2048,
  MAX_FILE_SIZE: 100 * 1024 * 1024,
};

export const FILE_TYPES = {
  DOCUMENT: ['pdf', 'docx', 'txt'],
  IMAGE: ['png', 'jpg', 'jpeg'],
  AUDIO: ['mp3', 'wav', 'm4a'],
};

export const PAGINATION = {
  ITEMS_PER_PAGE: 20,
  DEFAULT_PAGE: 1,
};

export const ANIMATION_DURATIONS = {
  FAST: 0.2,
  NORMAL: 0.3,
  SLOW: 0.5,
};

export const STAGGER_DELAY = 0.1;

export const TOAST_DURATION = 3000;

export const QUERY_CACHE_TIME = 10 * 60 * 1000;
export const QUERY_STALE_TIME = 5 * 60 * 1000;
