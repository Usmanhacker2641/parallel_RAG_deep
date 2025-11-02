'use client';

import { motion } from 'framer-motion';
import { CheckCircle, XCircle, Loader2, X } from 'lucide-react';
import { UploadedDocument } from '@/types';

interface UploadProgressProps {
  document: UploadedDocument;
  onCancel?: (id: string) => void;
}

export default function UploadProgress({ document, onCancel }: UploadProgressProps) {
  const getStatusColor = () => {
    switch (document.status) {
      case 'completed':
        return 'bg-green-500';
      case 'error':
        return 'bg-red-500';
      case 'uploading':
      case 'processing':
        return 'bg-blue-500';
      default:
        return 'bg-slate-300';
    }
  };

  const getStatusText = () => {
    switch (document.status) {
      case 'uploading':
        return 'Uploading...';
      case 'processing':
        return 'Processing...';
      case 'completed':
        return 'Complete';
      case 'error':
        return 'Error';
      default:
        return 'Pending';
    }
  };

  const getStatusIcon = () => {
    switch (document.status) {
      case 'completed':
        return <CheckCircle className="w-5 h-5 text-green-500" />;
      case 'error':
        return <XCircle className="w-5 h-5 text-red-500" />;
      case 'uploading':
      case 'processing':
        return <Loader2 className="w-5 h-5 text-blue-500 animate-spin" />;
      default:
        return null;
    }
  };

  return (
    <div className="p-4 bg-white rounded-lg border border-slate-200 shadow-sm">
      <div className="flex items-center justify-between mb-2">
        <div className="flex items-center gap-3 flex-1">
          <div className="flex-shrink-0">
            {getStatusIcon()}
          </div>
          <div className="flex-1 min-w-0">
            <p className="text-sm font-medium text-slate-700 truncate">
              {document.name}
            </p>
            <p className="text-xs text-slate-500">{getStatusText()}</p>
          </div>
        </div>
        
        <div className="flex items-center gap-2">
          <span className={`
            px-2 py-1 rounded-full text-xs font-medium
            ${document.status === 'completed' ? 'bg-green-100 text-green-700' : ''}
            ${document.status === 'error' ? 'bg-red-100 text-red-700' : ''}
            ${document.status === 'uploading' || document.status === 'processing' ? 'bg-blue-100 text-blue-700' : ''}
          `}>
            {Math.round(document.progress)}%
          </span>
          
          {(document.status === 'uploading' || document.status === 'processing') && onCancel && (
            <button
              onClick={() => onCancel(document.id)}
              className="p-1 hover:bg-slate-100 rounded transition-colors"
            >
              <X className="w-4 h-4 text-slate-500" />
            </button>
          )}
        </div>
      </div>

      <div className="relative w-full h-2 bg-slate-100 rounded-full overflow-hidden">
        <motion.div
          className={`absolute top-0 left-0 h-full rounded-full ${getStatusColor()}`}
          initial={{ width: 0 }}
          animate={{ width: `${document.progress}%` }}
          transition={{ duration: 0.3, ease: 'easeOut' }}
        />
      </div>

      {document.error && (
        <p className="text-xs text-red-600 mt-2">{document.error}</p>
      )}
    </div>
  );
}