'use client';

import { useState, useCallback } from 'react';
import { useDropzone } from 'react-dropzone';
import { Upload, FileSpreadsheet, X } from 'lucide-react';
import { motion } from 'framer-motion';
import Button from '../common/Button';
import { TestCase } from '@/types';

interface TestUploaderProps {
  onTestsUploaded?: (tests: TestCase[]) => void;
  onRunEvaluation?: () => void;
}

export default function TestUploader({ onTestsUploaded, onRunEvaluation }: TestUploaderProps) {
  const [testCases, setTestCases] = useState<TestCase[]>([]);
  const [error, setError] = useState<string | null>(null);

  const parseCSV = (text: string): TestCase[] => {
    const lines = text.split('\n').filter(line => line.trim());
    if (lines.length < 2) {
      throw new Error('CSV must contain at least a header and one data row');
    }

    const headers = lines[0].split(',').map(h => h.trim().toLowerCase());
    const queryIndex = headers.indexOf('query');
    const answerIndex = headers.indexOf('expected_answer') !== -1 
      ? headers.indexOf('expected_answer') 
      : headers.indexOf('answer');
    const contextIndex = headers.indexOf('context');

    if (queryIndex === -1) {
      throw new Error('CSV must contain a "query" column');
    }

    const cases: TestCase[] = [];
    for (let i = 1; i < lines.length; i++) {
      const values = lines[i].split(',').map(v => v.trim());
      if (values[queryIndex]) {
        cases.push({
          id: `test-${i}`,
          query: values[queryIndex],
          expectedAnswer: answerIndex !== -1 ? values[answerIndex] : undefined,
          context: contextIndex !== -1 ? values[contextIndex] : undefined,
        });
      }
    }

    return cases;
  };

  const onDrop = useCallback((acceptedFiles: File[]) => {
    setError(null);
    const file = acceptedFiles[0];
    
    if (!file) return;

    const reader = new FileReader();
    reader.onload = (e) => {
      try {
        const text = e.target?.result as string;
        const cases = parseCSV(text);
        setTestCases(cases);
        if (onTestsUploaded) {
          onTestsUploaded(cases);
        }
      } catch (err) {
        setError(err instanceof Error ? err.message : 'Failed to parse CSV file');
      }
    };
    reader.readAsText(file);
  }, [onTestsUploaded]);

  const { getRootProps, getInputProps, isDragActive } = useDropzone({
    onDrop,
    accept: {
      'text/csv': ['.csv'],
      'text/plain': ['.txt'],
    },
    maxFiles: 1,
  });

  return (
    <div className="space-y-4">
      <div {...getRootProps()}>
        <motion.div
          className={`
            relative min-h-[200px] border-2 border-dashed rounded-lg
            transition-all duration-300 cursor-pointer
            flex flex-col items-center justify-center p-8
            ${isDragActive 
              ? 'border-blue-500 bg-blue-50' 
              : error 
              ? 'border-red-400 bg-red-50' 
              : 'border-slate-300 bg-slate-50 hover:border-blue-400 hover:bg-blue-50'
            }
          `}
          animate={{
            scale: isDragActive ? 1.02 : 1,
          }}
          transition={{ duration: 0.2 }}
        >
        <input {...getInputProps()} />
        
        <FileSpreadsheet 
          className={`w-12 h-12 mb-3 ${
            isDragActive ? 'text-blue-500' : error ? 'text-red-500' : 'text-slate-400'
          }`}
        />
        
        <h3 className="text-lg font-semibold mb-2 text-slate-700">
          {isDragActive ? 'Drop CSV here' : 'Upload Test Set'}
        </h3>
        
        <p className="text-sm text-slate-500 text-center max-w-md">
          Upload a CSV file with test queries. Required column: <code className="px-1 bg-slate-200 rounded">query</code>. 
          Optional: <code className="px-1 bg-slate-200 rounded">expected_answer</code>, <code className="px-1 bg-slate-200 rounded">context</code>
        </p>
        </motion.div>
      </div>

      {error && (
        <div className="p-4 bg-red-50 border border-red-200 rounded-lg flex items-center justify-between">
          <p className="text-sm text-red-700">{error}</p>
          <button onClick={() => setError(null)} className="text-red-500 hover:text-red-700">
            <X className="w-5 h-5" />
          </button>
        </div>
      )}

      {testCases.length > 0 && (
        <div className="space-y-3">
          <div className="flex items-center justify-between">
            <h4 className="text-sm font-semibold text-slate-700">
              Preview ({testCases.length} test cases)
            </h4>
            <Button onClick={() => setTestCases([])}>Clear</Button>
          </div>

          <div className="max-h-64 overflow-auto border border-slate-200 rounded-lg">
            <table className="w-full text-sm">
              <thead className="bg-slate-50 sticky top-0">
                <tr>
                  <th className="text-left p-2 font-medium text-slate-700">Query</th>
                  <th className="text-left p-2 font-medium text-slate-700">Expected Answer</th>
                  <th className="text-left p-2 font-medium text-slate-700">Context</th>
                </tr>
              </thead>
              <tbody>
                {testCases.slice(0, 10).map((testCase) => (
                  <tr key={testCase.id} className="border-t border-slate-100">
                    <td className="p-2 text-slate-600">{testCase.query}</td>
                    <td className="p-2 text-slate-600">
                      {testCase.expectedAnswer ? testCase.expectedAnswer.substring(0, 50) + '...' : '-'}
                    </td>
                    <td className="p-2 text-slate-600">
                      {testCase.context ? testCase.context.substring(0, 30) + '...' : '-'}
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
            {testCases.length > 10 && (
              <div className="p-2 bg-slate-50 text-center text-xs text-slate-600">
                ... and {testCases.length - 10} more
              </div>
            )}
          </div>

          <Button 
            onClick={onRunEvaluation}
            disabled={!onRunEvaluation}
            className="w-full"
          >
            <Upload className="w-4 h-4 mr-2" />
            Run Evaluation on {testCases.length} Test Cases
          </Button>
        </div>
      )}
    </div>
  );
}