'use client';

import React, { useMemo, useCallback } from 'react';
import dynamic from 'next/dynamic';
import { useMutation } from '@tanstack/react-query';
import { toast } from 'sonner';
import Navigation from '@/components/layout/Navigation';
import QueryInput from '@/components/dashboard/QueryInput';
import ModelSelector from '@/components/dashboard/ModelSelector';
import ParameterControls from '@/components/dashboard/ParameterControls';
import { useQueryStore } from '@/stores/queryStore';
import { queryAPI } from '@/lib/api';
import { Layers } from 'lucide-react';
import Card from '@/components/common/Card';
import LoadingSpinner from '@/components/common/LoadingSpinner';
import { measurePerformance, trackQueryPerformance } from '@/lib/performance';

const ResponseComparison = dynamic(
  () => import('@/components/dashboard/ResponseComparison'),
  {
    loading: () => <LoadingSpinner message="Loading responses..." />,
    ssr: false,
  }
);

export default function Dashboard() {
  const {
    currentQuery,
    selectedModels,
    parameters,
    responses,
    retrievedChunks,
    isLoading,
    setCurrentQuery,
    setSelectedModels,
    updateParameter,
    resetParameters,
    setResponses,
    setRetrievedChunks,
    setLoading,
    setError,
    addToHistory,
    queryHistory,
  } = useQueryStore();

  const queryMutation = useMutation({
    mutationFn: queryAPI.execute,
    onMutate: () => {
      const perf = measurePerformance('Query Execution');
      setLoading(true);
      setError(null);
      const loadingResponses = selectedModels.map((modelId: string) => ({
        modelId,
        response: '',
        latency: 0,
        status: 'loading' as const,
        timestamp: new Date(),
      }));
      setResponses(loadingResponses);
      return { perf };
    },
    onSuccess: (data: any, _variables, context) => {
      const duration = context?.perf.end();
      setResponses(data.responses);
      setRetrievedChunks(data.chunks);
      setLoading(false);
      addToHistory(currentQuery);
      toast.success('Query completed successfully!');
      trackQueryPerformance(selectedModels.length, duration || 0, true);
    },
    onError: (error: any, _variables, context) => {
      const duration = context?.perf.end();
      setLoading(false);
      const errorMessage = error.response?.data?.message || error.message || 'Query failed';
      setError(errorMessage);
      toast.error(errorMessage);
      trackQueryPerformance(selectedModels.length, duration || 0, false);
    },
  });

  const handleSubmit = useCallback(() => {
    if (!currentQuery.trim()) {
      toast.error('Please enter a query');
      return;
    }

    if (selectedModels.length === 0) {
      toast.error('Please select at least one model');
      return;
    }

    queryMutation.mutate({
      query: currentQuery,
      models: selectedModels,
      parameters,
    });
  }, [currentQuery, selectedModels, parameters, queryMutation]);

  return (
    <div className="min-h-screen bg-gray-50">
      <Navigation />

      <div className="mx-auto max-w-7xl px-4 py-8 sm:px-6 lg:px-8">
        {/* Query Input Section */}
        <div className="mb-8">
          <QueryInput
            value={currentQuery}
            onChange={setCurrentQuery}
            onSubmit={handleSubmit}
            isLoading={isLoading}
            history={queryHistory}
          />
        </div>

        <div className="grid gap-8 lg:grid-cols-[300px_1fr]">
          {/* Sidebar */}
          <aside className="space-y-6">
            <Card>
              <ModelSelector
                selectedModels={selectedModels}
                onChange={setSelectedModels}
              />
            </Card>

            <Card>
              <ParameterControls
                parameters={parameters}
                onChange={updateParameter}
                onReset={resetParameters}
              />
            </Card>
          </aside>

          {/* Main Content */}
          <main className="space-y-6">
            {/* Retrieved Chunks */}
            {retrievedChunks.length > 0 && (
              <Card>
                <div className="mb-4 flex items-center gap-2">
                  <Layers className="h-5 w-5 text-primary-600" />
                  <h2 className="text-lg font-semibold text-gray-900">
                    Retrieved Context
                  </h2>
                  <span className="rounded-full bg-primary-100 px-2 py-0.5 text-xs font-medium text-primary-700">
                    {retrievedChunks.length} chunks
                  </span>
                </div>

                <div className="space-y-3">
                  {retrievedChunks.map((chunk, index) => (
                    <div
                      key={chunk.id}
                      className="rounded-lg border border-gray-200 bg-gray-50 p-4"
                    >
                      <div className="mb-2 flex items-center justify-between">
                        <span className="text-xs font-medium text-gray-500">
                          Source {index + 1}: {chunk.source}
                        </span>
                        <span className="rounded-full bg-blue-100 px-2 py-0.5 text-xs font-medium text-blue-700">
                          Score: {(chunk.score * 100).toFixed(1)}%
                        </span>
                      </div>
                      <p className="text-sm text-gray-700 line-clamp-3">
                        {chunk.content}
                      </p>
                    </div>
                  ))}
                </div>
              </Card>
            )}

            {/* Response Comparison */}
            <ResponseComparison responses={responses} isLoading={isLoading} />
          </main>
        </div>
      </div>
    </div>
  );
}
