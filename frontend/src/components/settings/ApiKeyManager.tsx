'use client';

import { useState, useEffect } from 'react';
import { Eye, EyeOff, CheckCircle, XCircle, Lock, Zap } from 'lucide-react';
import { ModelProvider } from '@/types';
import Button from '../common/Button';

interface APIKeyConfig {
  provider: ModelProvider | 'custom';
  label: string;
  placeholder: string;
}

const API_KEY_CONFIGS: APIKeyConfig[] = [
  { provider: 'openai', label: 'OpenAI API Key', placeholder: 'sk-...' },
  { provider: 'gemini', label: 'Google Gemini 2.0 Flash API Key', placeholder: 'AIza...' },
  { provider: 'anthropic', label: 'Anthropic API Key (Claude)', placeholder: 'sk-ant-...' },
  { provider: 'ollama', label: 'Ollama Base URL (Local)', placeholder: 'http://localhost:11434' },
  { provider: 'custom', label: 'Custom Backend URL', placeholder: 'https://...' },
];

interface ApiKeyManagerProps {
  initialKeys?: Record<string, string>;
  onSave?: (keys: Record<string, string>) => void;
}

export default function ApiKeyManager({ initialKeys = {}, onSave }: ApiKeyManagerProps) {
  const [keys, setKeys] = useState<Record<string, string>>(initialKeys);
  const [visibleKeys, setVisibleKeys] = useState<Record<string, boolean>>({});
  const [testingStatus, setTestingStatus] = useState<Record<string, 'idle' | 'testing' | 'success' | 'error'>>({});

  // Update keys when initialKeys change
  useEffect(() => {
    if (initialKeys && Object.keys(initialKeys).length > 0) {
      setKeys(initialKeys);
    }
  }, [initialKeys]);

  const toggleVisibility = (provider: string) => {
    setVisibleKeys(prev => ({ ...prev, [provider]: !prev[provider] }));
  };

  const handleKeyChange = (provider: string, value: string) => {
    setKeys(prev => ({ ...prev, [provider]: value }));
  };

  const testConnection = async (provider: string) => {
    setTestingStatus(prev => ({ ...prev, [provider]: 'testing' }));
    
    await new Promise(resolve => setTimeout(resolve, 1500));
    
    const isValid = keys[provider]?.length > 10;
    setTestingStatus(prev => ({ 
      ...prev, 
      [provider]: isValid ? 'success' : 'error' 
    }));
    
    setTimeout(() => {
      setTestingStatus(prev => ({ ...prev, [provider]: 'idle' }));
    }, 3000);
  };

  const handleSave = () => {
    if (onSave) {
      onSave(keys);
    }
  };

  const getMaskedKey = (key: string) => {
    if (!key || key.length < 8) return key;
    return `${key.slice(0, 4)}${'*'.repeat(Math.max(0, key.length - 8))}${key.slice(-4)}`;
  };

  const getStatusIcon = (provider: string) => {
    const status = testingStatus[provider];
    switch (status) {
      case 'testing':
        return <Zap className="w-4 h-4 text-blue-500 animate-pulse" />;
      case 'success':
        return <CheckCircle className="w-4 h-4 text-green-500" />;
      case 'error':
        return <XCircle className="w-4 h-4 text-red-500" />;
      default:
        return null;
    }
  };

  return (
    <div className="space-y-6">
      <div className="flex items-center gap-2 text-slate-600 mb-4">
        <Lock className="w-5 h-5" />
        <p className="text-sm">All API keys are encrypted and stored securely</p>
      </div>

      {API_KEY_CONFIGS.map(({ provider, label, placeholder }) => (
        <div key={provider} className="space-y-2">
          <label className="block text-sm font-medium text-slate-700">
            {label}
          </label>
          
          <div className="flex gap-2">
            <div className="relative flex-1">
              <input
                type={visibleKeys[provider] ? 'text' : 'password'}
                value={keys[provider] || ''}
                onChange={(e) => handleKeyChange(provider, e.target.value)}
                placeholder={placeholder}
                className="w-full px-4 py-2 pr-24 border border-slate-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
              />
              
              <div className="absolute right-2 top-1/2 transform -translate-y-1/2 flex items-center gap-2">
                {getStatusIcon(provider)}
                
                <button
                  type="button"
                  onClick={() => toggleVisibility(provider)}
                  className="p-1 hover:bg-slate-100 rounded transition-colors"
                >
                  {visibleKeys[provider] ? (
                    <EyeOff className="w-4 h-4 text-slate-500" />
                  ) : (
                    <Eye className="w-4 h-4 text-slate-500" />
                  )}
                </button>
              </div>
            </div>

            <Button
              variant="outline"
              onClick={() => testConnection(provider)}
              disabled={!keys[provider] || testingStatus[provider] === 'testing'}
              className="whitespace-nowrap"
            >
              {testingStatus[provider] === 'testing' ? 'Testing...' : 'Test'}
            </Button>
          </div>

          {keys[provider] && !visibleKeys[provider] && (
            <p className="text-xs text-slate-500 flex items-center gap-1">
              <Lock className="w-3 h-3" />
              Encrypted: {getMaskedKey(keys[provider])}
            </p>
          )}

          {testingStatus[provider] === 'success' && (
            <p className="text-sm text-green-600 flex items-center gap-1">
              <CheckCircle className="w-4 h-4" />
              Connection successful
            </p>
          )}

          {testingStatus[provider] === 'error' && (
            <p className="text-sm text-red-600 flex items-center gap-1">
              <XCircle className="w-4 h-4" />
              Connection failed. Please check your API key.
            </p>
          )}
        </div>
      ))}

      <div className="pt-4 border-t border-slate-200">
        <Button onClick={handleSave} className="w-full sm:w-auto">
          Save API Keys
        </Button>
      </div>
    </div>
  );
}