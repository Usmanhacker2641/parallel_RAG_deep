'use client';

import React from 'react';
import { RotateCcw, Info } from 'lucide-react';
import { QueryParameters } from '@/types';
import Slider from '@/components/common/Slider';
import Button from '@/components/common/Button';

interface ParameterControlsProps {
  parameters: QueryParameters;
  onChange: <K extends keyof QueryParameters>(
    key: K,
    value: QueryParameters[K]
  ) => void;
  onReset: () => void;
}

const ParameterControls: React.FC<ParameterControlsProps> = ({
  parameters,
  onChange,
  onReset,
}) => {
  const parameterConfig = [
    {
      key: 'temperature' as const,
      label: 'Temperature',
      min: 0,
      max: 2,
      step: 0.1,
      tooltip: 'Controls randomness. Lower = more focused, Higher = more creative',
    },
    {
      key: 'topP' as const,
      label: 'Top-p',
      min: 0,
      max: 1,
      step: 0.05,
      tooltip: 'Nucleus sampling. Controls diversity of output',
    },
    {
      key: 'frequencyPenalty' as const,
      label: 'Frequency Penalty',
      min: -2,
      max: 2,
      step: 0.1,
      tooltip: 'Penalizes repeated tokens. Positive = less repetition',
    },
    {
      key: 'maxTokens' as const,
      label: 'Max Tokens',
      min: 1,
      max: 4096,
      step: 64,
      tooltip: 'Maximum length of the response',
    },
    {
      key: 'topK' as const,
      label: 'Top-K Retrieval',
      min: 1,
      max: 20,
      step: 1,
      tooltip: 'Number of relevant chunks to retrieve from the knowledge base',
    },
  ];

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <h3 className="text-lg font-semibold text-gray-900">Parameters</h3>
        <Button
          variant="ghost"
          size="sm"
          onClick={onReset}
          icon={<RotateCcw className="h-4 w-4" />}
        >
          Reset
        </Button>
      </div>

      <div className="space-y-5">
        {parameterConfig.map((config) => (
          <div key={config.key} className="space-y-2">
            <div className="flex items-center gap-2">
              <label className="text-sm font-medium text-gray-700">
                {config.label}
              </label>
              <div className="group relative">
                <Info className="h-4 w-4 cursor-help text-gray-400" />
                <div className="invisible absolute bottom-full left-1/2 z-10 mb-2 w-48 -translate-x-1/2 rounded-lg bg-gray-900 p-2 text-xs text-white opacity-0 transition-all group-hover:visible group-hover:opacity-100">
                  {config.tooltip}
                  <div className="absolute left-1/2 top-full h-0 w-0 -translate-x-1/2 border-4 border-transparent border-t-gray-900"></div>
                </div>
              </div>
            </div>

            <Slider
              value={parameters[config.key]}
              min={config.min}
              max={config.max}
              step={config.step}
              onChange={(e) =>
                onChange(config.key, parseFloat(e.target.value) as any)
              }
              showValue
            />
          </div>
        ))}
      </div>

      {/* Parameter Summary */}
      <div className="rounded-lg bg-gray-50 p-4">
        <h4 className="mb-2 text-sm font-medium text-gray-700">Current Settings</h4>
        <div className="grid grid-cols-2 gap-2 text-xs text-gray-600">
          <div>Temp: <span className="font-semibold">{parameters.temperature}</span></div>
          <div>Top-p: <span className="font-semibold">{parameters.topP}</span></div>
          <div>Freq Pen: <span className="font-semibold">{parameters.frequencyPenalty}</span></div>
          <div>Tokens: <span className="font-semibold">{parameters.maxTokens}</span></div>
          <div>Top-K: <span className="font-semibold">{parameters.topK}</span></div>
        </div>
      </div>
    </div>
  );
};

export default ParameterControls;
