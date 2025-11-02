'use client';

import React, { useState, useMemo } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import ReactMarkdown from 'react-markdown';
import { Prism as SyntaxHighlighter } from 'react-syntax-highlighter';
import { vscDarkPlus } from 'react-syntax-highlighter/dist/esm/styles/prism';
import {
  Copy,
  Check,
  ThumbsUp,
  ThumbsDown,
  Clock,
  AlertCircle,
  Grid3x3,
  List,
  Layers,
} from 'lucide-react';
import { ModelResponse } from '@/types';
import { getModelById } from '@/lib/models';
import { formatLatency, getProviderColor, cn } from '@/lib/utils';
import Card from '@/components/common/Card';
import Button from '@/components/common/Button';
import { containerVariants, itemVariants } from '@/lib/animations';

interface ResponseComparisonProps {
  responses: ModelResponse[];
  isLoading?: boolean;
}

type ViewMode = 'grid' | 'list' | 'tabs';

interface ResponseCardProps {
  response: ModelResponse;
  index: number;
  isCopied: boolean;
  userFeedback: 'up' | 'down' | null;
  onCopy: (text: string, modelId: string) => void;
  onFeedback: (modelId: string, type: 'up' | 'down') => void;
}

const ResponseCard: React.FC<ResponseCardProps> = ({
  response,
  index,
  isCopied,
  userFeedback,
  onCopy,
  onFeedback,
}) => {
  const model = getModelById(response.modelId);

  return (
    <motion.div
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ delay: index * 0.1 }}
    >
      <Card
        variant="bordered"
        className={cn(
          'relative overflow-hidden',
          response.status === 'success' && 'border-l-4 border-l-green-500',
          response.status === 'error' && 'border-l-4 border-l-red-500'
        )}
      >
        {/* Header */}
        <div className="mb-4 flex items-start justify-between">
          <div className="flex items-center gap-3">
            <span className="text-2xl">{model?.icon || '🤖'}</span>
            <div>
              <h3 className="font-semibold text-gray-900">{model?.name || response.modelId}</h3>
              <div className="flex items-center gap-2 mt-1">
                <span
                  className="rounded-full px-2 py-0.5 text-xs font-medium text-white"
                  style={{ backgroundColor: getProviderColor(model?.provider || '') }}
                >
                  {model?.provider}
                </span>
                {response.status === 'success' && (
                  <div className="flex items-center gap-1 text-xs text-gray-500">
                    <Clock className="h-3 w-3" />
                    {formatLatency(response.latency)}
                  </div>
                )}
              </div>
            </div>
          </div>

          <div className="flex items-center gap-2">
            <button
              onClick={() => onCopy(response.response, response.modelId)}
              className="rounded-lg p-2 text-gray-500 hover:bg-gray-100 hover:text-gray-700 transition-colors"
            >
              {isCopied ? (
                <Check className="h-4 w-4 text-green-600" />
              ) : (
                <Copy className="h-4 w-4" />
              )}
            </button>
          </div>
        </div>

        {/* Response Content */}
        {response.status === 'success' ? (
          <div className="prose prose-sm max-w-none">
            <ReactMarkdown
              components={{
                code({ node, inline, className, children, ...props }: any) {
                  const match = /language-(\w+)/.exec(className || '');
                  return !inline && match ? (
                    <SyntaxHighlighter
                      style={vscDarkPlus as any}
                      language={match[1]}
                      PreTag="div"
                      {...props}
                    >
                      {String(children).replace(/\n$/, '')}
                    </SyntaxHighlighter>
                  ) : (
                    <code className={className} {...props}>
                      {children}
                    </code>
                  );
                },
              }}
            >
              {response.response}
            </ReactMarkdown>
          </div>
        ) : (
          <div className="flex items-center gap-2 rounded-lg bg-red-50 p-4 text-red-700">
            <AlertCircle className="h-5 w-5 flex-shrink-0" />
            <p className="text-sm">{response.error || 'An error occurred'}</p>
          </div>
        )}

        {/* Sources */}
        {response.sources && response.sources.length > 0 && (
          <div className="mt-4 border-t border-gray-200 pt-4">
            <h4 className="mb-2 text-sm font-medium text-gray-700">Sources</h4>
            <div className="flex flex-wrap gap-2">
              {response.sources.map((source, idx) => (
                <span
                  key={idx}
                  className="rounded-full bg-blue-50 px-3 py-1 text-xs text-blue-700"
                >
                  {source}
                </span>
              ))}
            </div>
          </div>
        )}

        {/* Feedback */}
        <div className="mt-4 flex items-center gap-2 border-t border-gray-200 pt-4">
          <span className="text-xs text-gray-500">Was this helpful?</span>
          <button
            onClick={() => onFeedback(response.modelId, 'up')}
            className={cn(
              'rounded-lg p-1.5 transition-colors',
              userFeedback === 'up'
                ? 'bg-green-100 text-green-700'
                : 'text-gray-400 hover:bg-gray-100 hover:text-gray-600'
            )}
          >
            <ThumbsUp className="h-4 w-4" />
          </button>
          <button
            onClick={() => onFeedback(response.modelId, 'down')}
            className={cn(
              'rounded-lg p-1.5 transition-colors',
              userFeedback === 'down'
                ? 'bg-red-100 text-red-700'
                : 'text-gray-400 hover:bg-gray-100 hover:text-gray-600'
            )}
          >
            <ThumbsDown className="h-4 w-4" />
          </button>
        </div>
      </Card>
    </motion.div>
  );
};

const ResponseComparison: React.FC<ResponseComparisonProps> = ({
  responses,
  isLoading = false,
}) => {
  const [viewMode, setViewMode] = useState<ViewMode>('grid');
  const [activeTab, setActiveTab] = useState(0);
  const [copiedId, setCopiedId] = useState<string | null>(null);
  const [feedback, setFeedback] = useState<Record<string, 'up' | 'down' | null>>({});

  const handleCopy = async (text: string, modelId: string) => {
    await navigator.clipboard.writeText(text);
    setCopiedId(modelId);
    setTimeout(() => setCopiedId(null), 2000);
  };

  const handleFeedback = (modelId: string, type: 'up' | 'down') => {
    setFeedback((prev) => ({
      ...prev,
      [modelId]: prev[modelId] === type ? null : type,
    }));
  };

  const sortedResponses = useMemo(() => {
    return [...responses].sort((a, b) => a.latency - b.latency);
  }, [responses]);

  if (isLoading) {
    return (
      <div className="space-y-4">
        {[1, 2, 3].map((i) => (
          <Card key={i} className="animate-pulse">
            <div className="h-4 w-1/4 rounded bg-gray-200"></div>
            <div className="mt-4 space-y-2">
              <div className="h-3 rounded bg-gray-200"></div>
              <div className="h-3 w-5/6 rounded bg-gray-200"></div>
              <div className="h-3 w-4/6 rounded bg-gray-200"></div>
            </div>
          </Card>
        ))}
      </div>
    );
  }

  if (responses.length === 0) {
    return (
      <div className="flex h-64 items-center justify-center rounded-xl border-2 border-dashed border-gray-300 bg-gray-50">
        <div className="text-center">
          <Layers className="mx-auto h-12 w-12 text-gray-400" />
          <h3 className="mt-2 text-sm font-medium text-gray-900">No responses yet</h3>
          <p className="mt-1 text-sm text-gray-500">
            Submit a query to see model responses here
          </p>
        </div>
      </div>
    );
  }

  const ViewModeToggle = () => (
    <div className="mb-4 flex items-center gap-2 flex-wrap">
      <Button
        variant={viewMode === 'grid' ? 'primary' : 'ghost'}
        size="sm"
        onClick={() => setViewMode('grid')}
        icon={<Grid3x3 className="h-4 w-4" />}
        aria-label="Grid view"
      >
        <span className="hidden sm:inline">Grid</span>
      </Button>
      <Button
        variant={viewMode === 'list' ? 'primary' : 'ghost'}
        size="sm"
        onClick={() => setViewMode('list')}
        icon={<List className="h-4 w-4" />}
        aria-label="List view"
      >
        <span className="hidden sm:inline">List</span>
      </Button>
      <Button
        variant={viewMode === 'tabs' ? 'primary' : 'ghost'}
        size="sm"
        onClick={() => setViewMode('tabs')}
        icon={<Layers className="h-4 w-4" />}
        aria-label="Tabs view"
      >
        <span className="hidden sm:inline">Tabs</span>
      </Button>
    </div>
  );

  return (
    <div>
      <ViewModeToggle />

      {viewMode === 'grid' && (
        <motion.div
          variants={containerVariants}
          initial="initial"
          animate="animate"
          className="grid gap-4 sm:grid-cols-1 md:grid-cols-2 lg:grid-cols-2 xl:grid-cols-3"
        >
          {sortedResponses.map((response, index) => (
            <motion.div key={response.modelId} variants={itemVariants}>
              <ResponseCard
                response={response}
                index={index}
                isCopied={copiedId === response.modelId}
                userFeedback={feedback[response.modelId] || null}
                onCopy={handleCopy}
                onFeedback={handleFeedback}
              />
            </motion.div>
          ))}
        </motion.div>
      )}

      {viewMode === 'list' && (
        <motion.div
          variants={containerVariants}
          initial="initial"
          animate="animate"
          className="space-y-4"
        >
          {sortedResponses.map((response, index) => (
            <motion.div key={response.modelId} variants={itemVariants}>
              <ResponseCard
                response={response}
                index={index}
                isCopied={copiedId === response.modelId}
                userFeedback={feedback[response.modelId] || null}
                onCopy={handleCopy}
                onFeedback={handleFeedback}
              />
            </motion.div>
          ))}
        </motion.div>
      )}

      {viewMode === 'tabs' && (
        <div>
          <div className="mb-4 flex gap-2 overflow-x-auto border-b border-gray-200 dark:border-slate-700">
            {sortedResponses.map((response, index) => {
              const model = getModelById(response.modelId);
              return (
                <button
                  key={response.modelId}
                  onClick={() => setActiveTab(index)}
                  className={cn(
                    'flex items-center gap-2 border-b-2 px-4 py-2 text-sm font-medium transition-colors whitespace-nowrap',
                    activeTab === index
                      ? 'border-primary-600 dark:border-primary-500 text-primary-600 dark:text-primary-400'
                      : 'border-transparent text-gray-500 dark:text-gray-400 hover:border-gray-300 dark:hover:border-gray-600 hover:text-gray-700 dark:hover:text-gray-300'
                  )}
                  aria-label={`View ${model?.name || response.modelId} response`}
                >
                  <span>{model?.icon || '🤖'}</span>
                  <span className="hidden sm:inline">{model?.name || response.modelId}</span>
                </button>
              );
            })}
          </div>
          <AnimatePresence mode="wait">
            {sortedResponses[activeTab] && (
              <ResponseCard
                key={sortedResponses[activeTab].modelId}
                response={sortedResponses[activeTab]}
                index={0}
                isCopied={copiedId === sortedResponses[activeTab].modelId}
                userFeedback={feedback[sortedResponses[activeTab].modelId] || null}
                onCopy={handleCopy}
                onFeedback={handleFeedback}
              />
            )}
          </AnimatePresence>
        </div>
      )}
    </div>
  );
};

export default ResponseComparison;
