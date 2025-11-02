'use client';

import React from 'react';
import { motion } from 'framer-motion';
import { Check } from 'lucide-react';
import { cn, getProviderColor } from '@/lib/utils';
import { AVAILABLE_MODELS } from '@/lib/models';
import { useCustomModelStore } from '@/stores/customModelStore';
import Card from '@/components/common/Card';

interface ModelSelectorProps {
  selectedModels: string[];
  onChange: (models: string[]) => void;
  maxModels?: number;
}

const ModelSelector: React.FC<ModelSelectorProps> = ({
  selectedModels,
  onChange,
  maxModels = 5,
}) => {
  const { customModels } = useCustomModelStore();
  
  // Combine default models with custom models
  const allModels = [...AVAILABLE_MODELS, ...customModels];
  
  const handleToggle = (modelId: string) => {
    if (selectedModels.includes(modelId)) {
      onChange(selectedModels.filter((id) => id !== modelId));
    } else if (selectedModels.length < maxModels) {
      onChange([...selectedModels, modelId]);
    }
  };

  const isMaxReached = selectedModels.length >= maxModels;

  return (
    <div className="space-y-4">
      <div className="flex items-center justify-between">
        <h3 className="text-lg font-semibold text-gray-900 dark:text-slate-100">Select Models</h3>
        <span className="text-sm text-gray-500 dark:text-slate-400">
          {selectedModels.length}/{maxModels} selected
        </span>
      </div>

      <div className="grid grid-cols-1 gap-3 sm:grid-cols-2 lg:grid-cols-1 xl:grid-cols-2 2xl:grid-cols-1">
        {allModels.map((model, index) => {
          const isSelected = selectedModels.includes(model.id);
          const isDisabled = !isSelected && isMaxReached;
          const isCustomModel = 'isCustom' in model && model.isCustom;

          return (
            <motion.button
              key={model.id}
              onClick={() => !isDisabled && handleToggle(model.id)}
              disabled={isDisabled}
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ delay: index * 0.05 }}
              whileHover={
                !isDisabled
                  ? { y: -4, boxShadow: '0 12px 24px rgba(0,0,0,0.15)' }
                  : {}
              }
              whileTap={!isDisabled ? { scale: 0.98 } : {}}
              className={cn(
                'relative overflow-hidden rounded-xl border-2 bg-white dark:bg-slate-800 p-4 text-left transition-all',
                isSelected
                  ? 'border-primary-600 shadow-md'
                  : 'border-gray-200 dark:border-slate-700 hover:border-gray-300 dark:hover:border-slate-600',
                isDisabled && 'cursor-not-allowed opacity-50'
              )}
            >
              {/* Provider Badge */}
              <div
                className={cn(
                  "absolute right-2 top-2 rounded-full px-2 py-0.5 text-xs font-medium text-white",
                  isCustomModel ? "bg-gradient-to-r from-purple-600 to-pink-600" : ""
                )}
                style={!isCustomModel ? { backgroundColor: getProviderColor(model.provider) } : {}}
              >
                {isCustomModel ? '⭐ Custom' : model.provider}
              </div>

              <div className="flex items-start gap-3">
                {/* Checkbox */}
                <div
                  className={cn(
                    'mt-0.5 flex h-5 w-5 flex-shrink-0 items-center justify-center rounded border-2 transition-all',
                    isSelected
                      ? 'border-primary-600 bg-primary-600'
                      : 'border-gray-300 bg-white'
                  )}
                >
                  {isSelected && (
                    <motion.div
                      initial={{ scale: 0 }}
                      animate={{ scale: 1 }}
                      transition={{ type: 'spring', stiffness: 500, damping: 30 }}
                    >
                      <Check className="h-3 w-3 text-white" />
                    </motion.div>
                  )}
                </div>

                <div className="flex-1 min-w-0">
                  <div className="flex items-center gap-2">
                    <span className="text-xl">{model.icon}</span>
                    <h4 className="font-semibold text-gray-900 dark:text-slate-100">{model.name}</h4>
                  </div>
                  <p className="mt-1 text-sm text-gray-500 dark:text-slate-400 line-clamp-2">
                    {model.description}
                  </p>
                  <div className="mt-2 flex items-center gap-2 text-xs text-gray-400 dark:text-slate-500">
                    <span>Max tokens: {model.maxTokens}</span>
                  </div>
                </div>
              </div>
            </motion.button>
          );
        })}
      </div>

      {selectedModels.length === 0 && (
        <div className="rounded-lg border-2 border-dashed border-gray-300 bg-gray-50 p-6 text-center">
          <p className="text-sm text-gray-500">
            Select at least one model to start querying
          </p>
        </div>
      )}
    </div>
  );
};

export default ModelSelector;
