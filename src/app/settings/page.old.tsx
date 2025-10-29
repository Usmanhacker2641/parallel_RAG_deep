'use client';

import React, { useState } from 'react';
import { useQuery, useMutation } from '@tanstack/react-query';
import { toast } from 'sonner';
import { Save, Key, RefreshCw, Database } from 'lucide-react';
import Navigation from '@/components/layout/Navigation';
import Card from '@/components/common/Card';
import Button from '@/components/common/Button';
import Input from '@/components/common/Input';
import Slider from '@/components/common/Slider';
import { settingsAPI } from '@/lib/api';
import { SystemSettings } from '@/types';

export default function Settings() {
  const [settings, setSettings] = useState<Partial<SystemSettings>>({});

  const { data, refetch } = useQuery({
    queryKey: ['settings'],
    queryFn: settingsAPI.getSettings,
    onSuccess: (data: SystemSettings) => setSettings(data),
  });

  const updateMutation = useMutation({
    mutationFn: settingsAPI.updateSettings,
    onSuccess: () => {
      toast.success('Settings saved successfully!');
      refetch();
    },
    onError: () => {
      toast.error('Failed to save settings');
    },
  });

  const rebuildIndexMutation = useMutation({
    mutationFn: settingsAPI.rebuildIndex,
    onSuccess: () => {
      toast.success('Index rebuilt successfully!');
    },
    onError: () => {
      toast.error('Failed to rebuild index');
    },
  });

  const handleSave = () => {
    updateMutation.mutate(settings);
  };

  const handleRebuildIndex = () => {
    if (confirm('Are you sure? This will rebuild the entire vector index.')) {
      rebuildIndexMutation.mutate();
    }
  };

  const updateApiKey = (provider: string, key: string) => {
    setSettings((prev) => ({
      ...prev,
      apiKeys: [
        ...(prev.apiKeys || []).filter((k: any) => k.provider !== provider),
        { provider, key, isValid: false },
      ],
    }));
  };

  return (
    <div className="min-h-screen bg-gray-50">
      <Navigation />

      <div className="mx-auto max-w-4xl px-4 py-8 sm:px-6 lg:px-8">
        <div className="mb-8">
          <h1 className="text-3xl font-bold text-gray-900">Settings</h1>
          <p className="mt-2 text-gray-600">
            Configure API keys, default parameters, and system settings
          </p>
        </div>

        <div className="space-y-6">
          {/* API Keys */}
          <Card>
            <div className="mb-4 flex items-center gap-2">
              <Key className="h-5 w-5 text-primary-600" />
              <h2 className="text-lg font-semibold text-gray-900">API Keys</h2>
            </div>

            <div className="space-y-4">
              {['openai', 'google', 'anthropic', 'meta', 'mistral'].map((provider) => (
                <Input
                  key={provider}
                  label={`${provider.charAt(0).toUpperCase() + provider.slice(1)} API Key`}
                  type="password"
                  placeholder={`Enter your ${provider} API key`}
                  value={
                    settings.apiKeys?.find((k: any) => k.provider === provider)?.key || ''
                  }
                  onChange={(e) => updateApiKey(provider, e.target.value)}
                />
              ))}
            </div>
          </Card>

          {/* Default Parameters */}
          <Card>
            <h2 className="mb-4 text-lg font-semibold text-gray-900">
              Default Query Parameters
            </h2>

            <div className="space-y-6">
              <Slider
                label="Temperature"
                value={settings.defaultParameters?.temperature || 0.7}
                min={0}
                max={2}
                step={0.1}
                onChange={(e) =>
                  setSettings((prev) => ({
                    ...prev,
                    defaultParameters: {
                      ...(prev.defaultParameters || {}),
                      temperature: parseFloat(e.target.value),
                    } as any,
                  }))
                }
              />

              <Slider
                label="Top-p"
                value={settings.defaultParameters?.topP || 0.9}
                min={0}
                max={1}
                step={0.05}
                onChange={(e) =>
                  setSettings((prev) => ({
                    ...prev,
                    defaultParameters: {
                      ...(prev.defaultParameters || {}),
                      topP: parseFloat(e.target.value),
                    } as any,
                  }))
                }
              />

              <Slider
                label="Max Tokens"
                value={settings.defaultParameters?.maxTokens || 512}
                min={1}
                max={4096}
                step={64}
                onChange={(e) =>
                  setSettings((prev) => ({
                    ...prev,
                    defaultParameters: {
                      ...(prev.defaultParameters || {}),
                      maxTokens: parseInt(e.target.value),
                    } as any,
                  }))
                }
              />

              <Slider
                label="Top-K Retrieval"
                value={settings.defaultParameters?.topK || 5}
                min={1}
                max={20}
                step={1}
                onChange={(e) =>
                  setSettings((prev) => ({
                    ...prev,
                    defaultParameters: {
                      ...(prev.defaultParameters || {}),
                      topK: parseInt(e.target.value),
                    } as any,
                  }))
                }
              />
            </div>
          </Card>

          {/* Vector Index Settings */}
          <Card>
            <div className="mb-4 flex items-center gap-2">
              <Database className="h-5 w-5 text-primary-600" />
              <h2 className="text-lg font-semibold text-gray-900">
                Vector Index Settings
              </h2>
            </div>

            <div className="space-y-4">
              <Input
                label="Index Name"
                placeholder="my-knowledge-base"
                value={settings.indexName || ''}
                onChange={(e) =>
                  setSettings((prev) => ({ ...prev, indexName: e.target.value }))
                }
              />

              <Slider
                label="Chunk Size"
                value={settings.chunkSize || 512}
                min={128}
                max={2048}
                step={128}
                onChange={(e) =>
                  setSettings((prev) => ({
                    ...prev,
                    chunkSize: parseInt(e.target.value),
                  }))
                }
              />

              <Slider
                label="Chunk Overlap"
                value={settings.chunkOverlap || 64}
                min={0}
                max={512}
                step={32}
                onChange={(e) =>
                  setSettings((prev) => ({
                    ...prev,
                    chunkOverlap: parseInt(e.target.value),
                  }))
                }
              />

              <div className="rounded-lg bg-yellow-50 p-4">
                <p className="text-sm text-yellow-800">
                  <strong>Warning:</strong> Rebuilding the index will re-process all
                  documents and may take several minutes.
                </p>
              </div>

              <Button
                variant="danger"
                onClick={handleRebuildIndex}
                isLoading={rebuildIndexMutation.isPending}
                icon={<RefreshCw className="h-4 w-4" />}
              >
                Rebuild Index
              </Button>
            </div>
          </Card>

          {/* Save Button */}
          <div className="flex justify-end">
            <Button
              variant="primary"
              size="lg"
              onClick={handleSave}
              isLoading={updateMutation.isPending}
              icon={<Save className="h-5 w-5" />}
            >
              Save Settings
            </Button>
          </div>
        </div>
      </div>
    </div>
  );
}
