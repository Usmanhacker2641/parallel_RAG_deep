'use client';

import { useState, useEffect } from 'react';
import { RotateCcw, Save, Eye } from 'lucide-react';
import { QueryParameters } from '@/types';
import Slider from '../common/Slider';
import Button from '../common/Button';

interface DefaultParametersProps {
  initialParameters?: QueryParameters;
  onSave?: (parameters: QueryParameters) => void;
}

const DEFAULT_SYSTEM_PARAMETERS: QueryParameters = {
  temperature: 0.7,
  topP: 0.9,
  frequencyPenalty: 0,
  maxTokens: 2048,
  topK: 40,
};

export default function DefaultParameters({ 
  initialParameters = DEFAULT_SYSTEM_PARAMETERS,
  onSave 
}: DefaultParametersProps) {
  const [parameters, setParameters] = useState<QueryParameters>(initialParameters);
  const [showPreview, setShowPreview] = useState(false);

  // Update parameters when initialParameters change
  useEffect(() => {
    if (initialParameters) {
      setParameters(initialParameters);
    }
  }, [initialParameters]);

  const handleParameterChange = (key: keyof QueryParameters, value: number) => {
    setParameters(prev => ({ ...prev, [key]: value }));
  };

  const handleSave = () => {
    if (onSave) {
      onSave(parameters);
    }
  };

  const handleReset = () => {
    setParameters(DEFAULT_SYSTEM_PARAMETERS);
  };

  return (
    <div className="space-y-6">
      <div className="space-y-4">
        <Slider
          label="Temperature"
          value={parameters.temperature}
          onChange={(value) => handleParameterChange('temperature', Number(value))}
          min={0}
          max={2}
          step={0.1}
        />

        <Slider
          label="Top P"
          value={parameters.topP}
          onChange={(value) => handleParameterChange('topP', Number(value))}
          min={0}
          max={1}
          step={0.1}
        />

        <Slider
          label="Frequency Penalty"
          value={parameters.frequencyPenalty}
          onChange={(value) => handleParameterChange('frequencyPenalty', Number(value))}
          min={0}
          max={2}
          step={0.1}
        />

        <Slider
          label="Max Tokens"
          value={parameters.maxTokens}
          onChange={(value) => handleParameterChange('maxTokens', Number(value))}
          min={256}
          max={4096}
          step={256}
        />

        <Slider
          label="Top K"
          value={parameters.topK}
          onChange={(value) => handleParameterChange('topK', Number(value))}
          min={1}
          max={100}
          step={1}
        />
      </div>

      <div className="pt-4 border-t border-slate-200">
        <div className="flex items-center gap-2 mb-4">
          <input
            type="checkbox"
            id="applyToAll"
            className="rounded"
          />
          <label htmlFor="applyToAll" className="text-sm text-slate-700">
            Apply these parameters to all new queries by default
          </label>
        </div>

        <button
          onClick={() => setShowPreview(!showPreview)}
          className="flex items-center gap-2 text-sm text-blue-600 hover:text-blue-700 mb-4"
        >
          <Eye className="w-4 h-4" />
          {showPreview ? 'Hide' : 'Show'} Preview
        </button>

        {showPreview && (
          <div className="p-4 bg-slate-50 rounded-lg border border-slate-200 mb-4">
            <h4 className="text-sm font-semibold text-slate-700 mb-2">Current Parameters</h4>
            <div className="grid grid-cols-2 gap-2 text-xs">
              <div className="flex justify-between">
                <span className="text-slate-600">Temperature:</span>
                <span className="font-mono text-slate-900">{parameters.temperature}</span>
              </div>
              <div className="flex justify-between">
                <span className="text-slate-600">Top P:</span>
                <span className="font-mono text-slate-900">{parameters.topP}</span>
              </div>
              <div className="flex justify-between">
                <span className="text-slate-600">Frequency Penalty:</span>
                <span className="font-mono text-slate-900">{parameters.frequencyPenalty}</span>
              </div>
              <div className="flex justify-between">
                <span className="text-slate-600">Max Tokens:</span>
                <span className="font-mono text-slate-900">{parameters.maxTokens}</span>
              </div>
              <div className="flex justify-between">
                <span className="text-slate-600">Top K:</span>
                <span className="font-mono text-slate-900">{parameters.topK}</span>
              </div>
            </div>
          </div>
        )}

        <div className="flex flex-wrap gap-2">
          <Button onClick={handleSave}>
            <Save className="w-4 h-4 mr-2" />
            Save as Defaults
          </Button>
          
          <Button variant="outline" onClick={handleReset}>
            <RotateCcw className="w-4 h-4 mr-2" />
            Reset to System Defaults
          </Button>
        </div>
      </div>
    </div>
  );
}