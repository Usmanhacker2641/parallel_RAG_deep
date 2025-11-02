'use client';

import React, { useState, KeyboardEvent } from 'react';
import { motion } from 'framer-motion';
import { Search, Sparkles } from 'lucide-react';
import { cn } from '@/lib/utils';
import Button from '@/components/common/Button';

interface QueryInputProps {
  value: string;
  onChange: (value: string) => void;
  onSubmit: () => void;
  isLoading?: boolean;
  history?: string[];
  maxLength?: number;
}

const QueryInput: React.FC<QueryInputProps> = ({
  value,
  onChange,
  onSubmit,
  isLoading = false,
  history = [],
  maxLength = 500,
}) => {
  const [showHistory, setShowHistory] = useState(false);

  const handleKeyPress = (e: KeyboardEvent<HTMLTextAreaElement>) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      if (value.trim() && !isLoading) {
        onSubmit();
      }
    }
  };

  const handleHistorySelect = (query: string) => {
    onChange(query);
    setShowHistory(false);
  };

  const characterCount = value.length;
  const isOverLimit = characterCount > maxLength;

  return (
    <div className="relative w-full">
      <motion.div
        className="relative"
        initial={{ opacity: 0, y: -10 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.3 }}
      >
        <div
          className={cn(
            'relative rounded-2xl border-2 bg-white shadow-custom transition-all',
            'focus-within:border-primary-600 focus-within:shadow-elevated focus-within:scale-[1.01]',
            isOverLimit && 'border-red-500 focus-within:border-red-600'
          )}
        >
          <div className="flex items-start gap-3 p-6">
            <div className="mt-2 flex-shrink-0">
              <Sparkles className="h-6 w-6 text-primary-600" />
            </div>
            <textarea
              value={value}
              onChange={(e) => onChange(e.target.value)}
              onKeyDown={handleKeyPress}
              onFocus={() => setShowHistory(history.length > 0 && !value)}
              placeholder="Ask a question about your documents..."
              className={cn(
                'min-h-[60px] w-full resize-none bg-transparent text-lg text-gray-900',
                'placeholder:text-gray-400 focus:outline-none'
              )}
              rows={2}
              disabled={isLoading}
            />
            <div className="flex flex-col gap-2">
              <Button
                variant="primary"
                size="md"
                onClick={onSubmit}
                isLoading={isLoading}
                disabled={!value.trim() || isOverLimit}
                icon={<Search className="h-4 w-4" />}
              >
                Search
              </Button>
            </div>
          </div>

          {/* Character Counter */}
          <div className="border-t border-gray-100 px-6 py-2">
            <div className="flex items-center justify-between text-xs">
              <span className="text-gray-500">
                Press <kbd className="rounded bg-gray-100 px-1.5 py-0.5">Enter</kbd> to
                search, <kbd className="rounded bg-gray-100 px-1.5 py-0.5">Shift + Enter</kbd> for
                new line
              </span>
              <span
                className={cn(
                  'font-medium',
                  isOverLimit ? 'text-red-600' : 'text-gray-500'
                )}
              >
                {characterCount}/{maxLength}
              </span>
            </div>
          </div>
        </div>

        {/* Query History Dropdown */}
        {showHistory && history.length > 0 && (
          <motion.div
            initial={{ opacity: 0, y: -10 }}
            animate={{ opacity: 1, y: 0 }}
            exit={{ opacity: 0, y: -10 }}
            className="absolute z-10 mt-2 w-full rounded-xl border border-gray-200 bg-white shadow-elevated"
          >
            <div className="p-2">
              <div className="mb-2 px-3 py-1 text-xs font-semibold text-gray-500 uppercase">
                Recent Queries
              </div>
              {history.slice(0, 5).map((query, index) => (
                <button
                  key={index}
                  onClick={() => handleHistorySelect(query)}
                  className={cn(
                    'w-full rounded-lg px-3 py-2 text-left text-sm text-gray-700',
                    'hover:bg-primary-50 hover:text-primary-700 transition-colors'
                  )}
                >
                  <div className="flex items-center gap-2">
                    <Search className="h-3 w-3 flex-shrink-0 text-gray-400" />
                    <span className="truncate">{query}</span>
                  </div>
                </button>
              ))}
            </div>
          </motion.div>
        )}
      </motion.div>
    </div>
  );
};

export default QueryInput;
