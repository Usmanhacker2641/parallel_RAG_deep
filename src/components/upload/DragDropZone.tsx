'use client';

import { useCallback, useState } from 'react';
import { useDropzone } from 'react-dropzone';
import { Upload, File, X } from 'lucide-react';
import { motion, AnimatePresence } from 'framer-motion';

interface DragDropZoneProps {
  onFileAccepted: (files: File[]) => void;
  maxSize?: number;
  acceptedTypes?: string[];
}

const MAX_FILE_SIZE = 100 * 1024 * 1024;

const ACCEPTED_TYPES = {
  'application/pdf': ['.pdf'],
  'application/vnd.openxmlformats-officedocument.wordprocessingml.document': ['.docx'],
  'text/plain': ['.txt'],
  'image/png': ['.png'],
  'image/jpeg': ['.jpg', '.jpeg'],
  'audio/wav': ['.wav'],
  'audio/mpeg': ['.mp3'],
};

export default function DragDropZone({
  onFileAccepted,
  maxSize = MAX_FILE_SIZE,
  acceptedTypes = Object.keys(ACCEPTED_TYPES)
}: DragDropZoneProps) {
  const [error, setError] = useState<string | null>(null);

  const onDrop = useCallback((acceptedFiles: File[], rejectedFiles: any[]) => {
    setError(null);
    
    if (rejectedFiles.length > 0) {
      const rejection = rejectedFiles[0];
      if (rejection.errors[0]?.code === 'file-too-large') {
        setError(`File is too large. Maximum size is ${maxSize / 1024 / 1024}MB`);
      } else if (rejection.errors[0]?.code === 'file-invalid-type') {
        setError('Invalid file type. Please upload PDF, DOCX, TXT, PNG, JPG, WAV, or MP3 files.');
      } else {
        setError('Failed to upload file. Please try again.');
      }
      return;
    }

    if (acceptedFiles.length > 0) {
      onFileAccepted(acceptedFiles);
    }
  }, [onFileAccepted, maxSize]);

  const { getRootProps, getInputProps, isDragActive } = useDropzone({
    onDrop,
    maxSize,
    accept: ACCEPTED_TYPES,
    multiple: true,
  });

  return (
    <div className="w-full">
      <div {...getRootProps()}>
        <motion.div
          className={`
            relative min-h-[400px] border-2 border-dashed rounded-lg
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
        
        <motion.div
          animate={{
            y: isDragActive ? -10 : 0,
          }}
          transition={{ duration: 0.2 }}
          className="flex flex-col items-center"
        >
          <Upload 
            className={`w-16 h-16 mb-4 ${
              isDragActive ? 'text-blue-500' : error ? 'text-red-500' : 'text-slate-400'
            }`}
          />
          
          <h3 className="text-xl font-semibold mb-2 text-slate-700">
            {isDragActive ? 'Drop files here' : 'Upload Documents'}
          </h3>
          
          <p className="text-sm text-slate-500 text-center max-w-md mb-4">
            Drag and drop your files here, or click to browse
          </p>
          
          <div className="flex flex-wrap gap-2 justify-center">
            <span className="px-2 py-1 bg-white rounded text-xs text-slate-600 border border-slate-200">
              PDF
            </span>
            <span className="px-2 py-1 bg-white rounded text-xs text-slate-600 border border-slate-200">
              DOCX
            </span>
            <span className="px-2 py-1 bg-white rounded text-xs text-slate-600 border border-slate-200">
              TXT
            </span>
            <span className="px-2 py-1 bg-white rounded text-xs text-slate-600 border border-slate-200">
              PNG/JPG
            </span>
            <span className="px-2 py-1 bg-white rounded text-xs text-slate-600 border border-slate-200">
              WAV/MP3
            </span>
          </div>
          
          <p className="text-xs text-slate-400 mt-4">
            Maximum file size: 100MB
          </p>
        </motion.div>
      </motion.div>
      </div>

      <AnimatePresence>
        {error && (
          <motion.div
            initial={{ opacity: 0, y: -10 }}
            animate={{ opacity: 1, y: 0 }}
            exit={{ opacity: 0, y: -10 }}
            className="mt-4 p-4 bg-red-50 border border-red-200 rounded-lg flex items-center justify-between"
          >
            <div className="flex items-center gap-2">
              <File className="w-5 h-5 text-red-500" />
              <p className="text-sm text-red-700">{error}</p>
            </div>
            <button
              onClick={() => setError(null)}
              className="text-red-500 hover:text-red-700"
            >
              <X className="w-5 h-5" />
            </button>
          </motion.div>
        )}
      </AnimatePresence>
    </div>
  );
}