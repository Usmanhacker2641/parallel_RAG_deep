'use client';

import { useState } from 'react';
import { useMutation } from '@tanstack/react-query';
import { toast } from 'sonner';
import Navigation from '@/components/layout/Navigation';
import Card from '@/components/common/Card';
import TestUploader from '@/components/evaluation/TestUploader';
import MetricsDisplay from '@/components/evaluation/MetricsDisplay';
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

  const handleTestsUploaded = (tests: TestCase[]) => {
    setTestCases(tests);
  };

  const handleRunEvaluation = () => {
    if (testCases.length === 0) {
      toast.error('Please upload test cases first');
      return;
    }
    runMutation.mutate({ testSetId: 'default', models: selectedModels });
  };

  return (
    <div className="min-h-screen bg-background-light dark:bg-background-dark">
      <Navigation />

      <main className="mx-auto max-w-7xl px-4 py-6 sm:py-8 sm:px-6 lg:px-8">
        <div className="mb-6 sm:mb-8">
          <h1 className="text-2xl sm:text-3xl font-bold text-text-primary-light dark:text-text-primary-dark">
            Evaluation Dashboard
          </h1>
          <p className="mt-2 text-sm sm:text-base text-text-secondary-light dark:text-text-secondary-dark">
            Test your RAG system with predefined test sets and compare model performance
          </p>
        </div>

        <div className="grid gap-6 lg:gap-8 lg:grid-cols-3">
          <aside className="lg:col-span-1" aria-label="Test set configuration">
            <Card>
              <h2 className="text-xl font-semibold text-slate-900 dark:text-slate-100 mb-6">Test Set Upload</h2>
              <TestUploader
                onTestsUploaded={handleTestsUploaded}
                onRunEvaluation={handleRunEvaluation}
              />
            </Card>
          </aside>

          <div className="lg:col-span-2">
            <Card>
              <h2 className="text-xl font-semibold text-slate-900 dark:text-slate-100 mb-6">Performance Metrics</h2>
              {results.length > 0 ? (
                <MetricsDisplay />
              ) : (
                <div className="text-center py-12">
                  <p className="text-slate-500 dark:text-slate-400">Upload a test set and run evaluation to see metrics</p>
                </div>
              )}
            </Card>
          </div>
        </div>
      </main>
    </div>
  );
}