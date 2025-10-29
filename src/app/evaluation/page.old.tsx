'use client';

import React, { useState } from 'react';
import { useMutation } from '@tanstack/react-query';
import { toast } from 'sonner';
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer } from 'recharts';
import { Upload, Play, TrendingUp } from 'lucide-react';
import Navigation from '@/components/layout/Navigation';
import Card from '@/components/common/Card';
import Button from '@/components/common/Button';
import { evaluationAPI } from '@/lib/api';
import { TestCase, EvaluationResult } from '@/types';

export default function Evaluation() {
  const [testCases, setTestCases] = useState<TestCase[]>([]);
  const [results, setResults] = useState<EvaluationResult[]>([]);
  const [selectedModels, setSelectedModels] = useState<string[]>([]);

  const uploadMutation = useMutation({
    mutationFn: evaluationAPI.uploadTestSet,
    onSuccess: (data: any) => {
      toast.success(`Uploaded ${data.count} test cases`);
    },
    onError: () => {
      toast.error('Failed to upload test set');
    },
  });

  const runMutation = useMutation({
    mutationFn: ({ testSetId, models }: { testSetId: string; models: string[] }) =>
      evaluationAPI.runEvaluation(testSetId, models),
    onSuccess: (data: any) => {
      setResults(data);
      toast.success('Evaluation completed!');
    },
    onError: () => {
      toast.error('Evaluation failed');
    },
  });

  const handleFileUpload = (e: React.ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files?.[0];
    if (!file) return;

    const reader = new FileReader();
    reader.onload = (event) => {
      try {
        const json = JSON.parse(event.target?.result as string);
        setTestCases(json);
        uploadMutation.mutate(json);
      } catch (error) {
        toast.error('Invalid JSON file');
      }
    };
    reader.readAsText(file);
  };

  const handleRunEvaluation = () => {
    if (testCases.length === 0) {
      toast.error('Please upload test cases first');
      return;
    }
    if (selectedModels.length === 0) {
      toast.error('Please select at least one model');
      return;
    }
    runMutation.mutate({ testSetId: 'default', models: selectedModels });
  };

  // Calculate performance metrics
  const metricsData = results.reduce((acc: any[], result) => {
    const existing = acc.find((item) => item.model === result.modelId);
    if (existing) {
      existing.totalLatency += result.latency;
      existing.count += 1;
      existing.avgLatency = existing.totalLatency / existing.count;
    } else {
      acc.push({
        model: result.modelId,
        totalLatency: result.latency,
        count: 1,
        avgLatency: result.latency,
        accuracy: result.accuracy || 0,
        relevance: result.relevance || 0,
      });
    }
    return acc;
  }, []);

  return (
    <div className="min-h-screen bg-gray-50">
      <Navigation />

      <div className="mx-auto max-w-7xl px-4 py-8 sm:px-6 lg:px-8">
        <div className="mb-8">
          <h1 className="text-3xl font-bold text-gray-900">Evaluation</h1>
          <p className="mt-2 text-gray-600">
            Test your RAG system with predefined test sets and compare model performance
          </p>
        </div>

        <div className="grid gap-8 lg:grid-cols-3">
          {/* Test Set Upload */}
          <Card className="lg:col-span-1">
            <div className="mb-4 flex items-center gap-2">
              <Upload className="h-5 w-5 text-primary-600" />
              <h2 className="text-lg font-semibold text-gray-900">Test Set</h2>
            </div>

            <div className="space-y-4">
              <div>
                <label
                  htmlFor="test-upload"
                  className="flex cursor-pointer flex-col items-center rounded-lg border-2 border-dashed border-gray-300 bg-gray-50 p-6 text-center transition-all hover:border-gray-400"
                >
                  <Upload className="h-8 w-8 text-gray-400" />
                  <span className="mt-2 text-sm font-medium text-gray-900">
                    Upload Test Cases (JSON)
                  </span>
                  <span className="mt-1 text-xs text-gray-500">
                    Click to browse
                  </span>
                </label>
                <input
                  id="test-upload"
                  type="file"
                  accept=".json"
                  className="hidden"
                  onChange={handleFileUpload}
                />
              </div>

              {testCases.length > 0 && (
                <div className="rounded-lg bg-green-50 p-4">
                  <p className="text-sm text-green-800">
                    <strong>{testCases.length}</strong> test cases loaded
                  </p>
                </div>
              )}

              <div className="space-y-2">
                <label className="block text-sm font-medium text-gray-700">
                  Select Models to Test
                </label>
                {['gpt-4-turbo', 'gemini-pro', 'claude-3-opus'].map((model) => (
                  <label key={model} className="flex items-center gap-2">
                    <input
                      type="checkbox"
                      checked={selectedModels.includes(model)}
                      onChange={(e) => {
                        if (e.target.checked) {
                          setSelectedModels([...selectedModels, model]);
                        } else {
                          setSelectedModels(selectedModels.filter((m) => m !== model));
                        }
                      }}
                      className="h-4 w-4 rounded border-gray-300 text-primary-600 focus:ring-primary-500"
                    />
                    <span className="text-sm text-gray-700">{model}</span>
                  </label>
                ))}
              </div>

              <Button
                variant="primary"
                onClick={handleRunEvaluation}
                isLoading={runMutation.isPending}
                icon={<Play className="h-4 w-4" />}
              >
                Run Evaluation
              </Button>
            </div>
          </Card>

          {/* Results */}
          <Card className="lg:col-span-2">
            <div className="mb-4 flex items-center gap-2">
              <TrendingUp className="h-5 w-5 text-primary-600" />
              <h2 className="text-lg font-semibold text-gray-900">
                Performance Metrics
              </h2>
            </div>

            {metricsData.length > 0 ? (
              <div className="space-y-6">
                {/* Latency Chart */}
                <div>
                  <h3 className="mb-4 text-sm font-medium text-gray-700">
                    Average Latency (ms)
                  </h3>
                  <ResponsiveContainer width="100%" height={250}>
                    <BarChart data={metricsData}>
                      <CartesianGrid strokeDasharray="3 3" />
                      <XAxis dataKey="model" />
                      <YAxis />
                      <Tooltip />
                      <Legend />
                      <Bar dataKey="avgLatency" fill="#3b82f6" name="Avg Latency (ms)" />
                    </BarChart>
                  </ResponsiveContainer>
                </div>

                {/* Metrics Table */}
                <div className="overflow-x-auto">
                  <table className="w-full text-sm">
                    <thead>
                      <tr className="border-b border-gray-200 bg-gray-50">
                        <th className="px-4 py-3 text-left font-medium text-gray-900">
                          Model
                        </th>
                        <th className="px-4 py-3 text-left font-medium text-gray-900">
                          Queries
                        </th>
                        <th className="px-4 py-3 text-left font-medium text-gray-900">
                          Avg Latency
                        </th>
                        <th className="px-4 py-3 text-left font-medium text-gray-900">
                          Accuracy
                        </th>
                        <th className="px-4 py-3 text-left font-medium text-gray-900">
                          Relevance
                        </th>
                      </tr>
                    </thead>
                    <tbody>
                      {metricsData.map((metric, index) => (
                        <tr
                          key={index}
                          className="border-b border-gray-100 hover:bg-gray-50"
                        >
                          <td className="px-4 py-3 font-medium text-gray-900">
                            {metric.model}
                          </td>
                          <td className="px-4 py-3 text-gray-600">{metric.count}</td>
                          <td className="px-4 py-3 text-gray-600">
                            {metric.avgLatency.toFixed(0)}ms
                          </td>
                          <td className="px-4 py-3 text-gray-600">
                            {(metric.accuracy * 100).toFixed(1)}%
                          </td>
                          <td className="px-4 py-3 text-gray-600">
                            {(metric.relevance * 100).toFixed(1)}%
                          </td>
                        </tr>
                      ))}
                    </tbody>
                  </table>
                </div>
              </div>
            ) : (
              <div className="rounded-lg border-2 border-dashed border-gray-300 bg-gray-50 p-12 text-center">
                <TrendingUp className="mx-auto h-12 w-12 text-gray-400" />
                <p className="mt-2 text-sm text-gray-500">
                  Run an evaluation to see performance metrics
                </p>
              </div>
            )}
          </Card>
        </div>
      </div>
    </div>
  );
}
