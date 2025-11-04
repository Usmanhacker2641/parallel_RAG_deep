'use client';

import React, { useState, useEffect } from 'react';
import { useQuery, useMutation } from '@tanstack/react-query';
import { toast } from 'sonner';
import Navigation from '@/components/layout/Navigation';
import Card from '@/components/common/Card';
import ApiKeyManager from '@/components/settings/ApiKeyManager';
import DefaultParameters from '@/components/settings/DefaultParameters';
import IndexManagement from '@/components/settings/IndexManagement';
import ThemeSelector from '@/components/settings/ThemeSelector';
import CustomModelManager from '@/components/settings/CustomModelManager';
import { settingsAPI } from '@/lib/api';
import { SystemSettings, QueryParameters, CustomModel } from '@/types';

export default function Settings() {
  const [settings, setSettings] = useState<Partial<SystemSettings>>({});

  const { data, refetch, isLoading } = useQuery({
    queryKey: ['settings'],
    queryFn: settingsAPI.getSettings,
  });

  // Update settings when data changes
  useEffect(() => {
    if (data) {
      setSettings(data);
    }
  }, [data]);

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

  const handleSaveApiKeys = (keys: Record<string, string>) => {
    const apiKeys = Object.entries(keys).map(([provider, key]) => ({
      provider: provider as any,
      key,
      isValid: false,
    }));
    updateMutation.mutate({ ...settings, apiKeys } as any);
  };

  const handleSaveParameters = (parameters: QueryParameters) => {
    updateMutation.mutate({ ...settings, defaultParameters: parameters } as any);
  };

  const handleSaveCustomModels = (customModels: CustomModel[]) => {
    updateMutation.mutate({ ...settings, customModels } as any);
    toast.success('Custom models saved!');
  };

  const handleRebuildIndex = () => {
    rebuildIndexMutation.mutate();
  };

  const handleClearIndex = () => {
    toast.info('Clear index functionality will be implemented');
  };

  const handleExportMetadata = () => {
    toast.info('Export metadata functionality will be implemented');
  };

  return (
    <div className="min-h-screen bg-background-light dark:bg-background-dark">
      <Navigation />

      <main className="mx-auto max-w-6xl px-4 py-6 sm:py-8 sm:px-6 lg:px-8">
        <div className="mb-6 sm:mb-8">
          <h1 className="text-2xl sm:text-3xl font-bold text-text-primary-light dark:text-text-primary-dark">
            Settings
          </h1>
          <p className="mt-2 text-sm sm:text-base text-text-secondary-light dark:text-text-secondary-dark">
            Configure API keys, default parameters, and system settings
          </p>
        </div>

        <div className="space-y-6 sm:space-y-8">
          <Card>
            <h2 className="text-xl font-semibold text-slate-900 dark:text-slate-100 mb-6">API Keys</h2>
            <ApiKeyManager
              initialKeys={
                settings.apiKeys?.reduce((acc, k: any) => ({
                  ...acc,
                  [k.provider]: k.key,
                }), {}) || {}
              }
              onSave={handleSaveApiKeys}
            />
          </Card>

          <Card>
            <CustomModelManager
              customModels={settings.customModels || []}
              onSave={handleSaveCustomModels}
            />
          </Card>

          <Card>
            <h2 className="text-xl font-semibold text-slate-900 dark:text-slate-100 mb-6">Default Query Parameters</h2>
            <DefaultParameters
              initialParameters={settings.defaultParameters}
              onSave={handleSaveParameters}
            />
          </Card>

          <Card>
            <h2 className="text-xl font-semibold text-slate-900 dark:text-slate-100 mb-6">Vector Index Management</h2>
            <IndexManagement
              onRebuild={handleRebuildIndex}
              onClear={handleClearIndex}
              onExport={handleExportMetadata}
            />
          </Card>

          <Card>
            <h2 className="text-xl font-semibold text-slate-900 dark:text-slate-100 mb-6">Appearance</h2>
            <ThemeSelector />
          </Card>
        </div>
      </main>
    </div>
  );
}