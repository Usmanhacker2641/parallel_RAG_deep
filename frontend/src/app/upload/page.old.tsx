'use client';

import { useState } from 'react';
import { useMutation, useQuery } from '@tantml:react-query';
import { toast } from 'sonner';
import Navigation from '@/components/layout/Navigation';
import Card from '@/components/common/Card';
import DragDropZone from '@/components/upload/DragDropZone';
import UploadProgress from '@/components/upload/UploadProgress';
import FileList from '@/components/upload/FileList';
import { uploadAPI } from '@/lib/api';
import { UploadedDocument } from '@/types';

export default function Upload() {
  const [activeUploads, setActiveUploads] = useState<UploadedDocument[]>([]);

  const { data: documents = [], refetch } = useQuery({
    queryKey: ['documents'],
    queryFn: uploadAPI.getDocuments,
  });

  const uploadMutation = useMutation({
    mutationFn: uploadAPI.uploadDocument,
    onSuccess: () => {
      toast.success('Document uploaded successfully!');
      refetch();
    },
    onError: (error: any) => {
      toast.error(error.response?.data?.message || 'Upload failed');
    },
  });

  const deleteMutation = useMutation({
    mutationFn: uploadAPI.deleteDocument,
    onSuccess: () => {
      toast.success('Document deleted');
      refetch();
    },
    onError: () => {
      toast.error('Failed to delete document');
    },
  });

  const onDrop = useCallback((acceptedFiles: File[]) => {
    acceptedFiles.forEach((file) => {
      uploadMutation.mutate({ file, type: 'file' });
    });
  }, []);

  const { getRootProps, getInputProps, isDragActive } = useDropzone({
    onDrop,
    accept: {
      'text/plain': ['.txt'],
      'application/pdf': ['.pdf'],
      'application/vnd.openxmlformats-officedocument.wordprocessingml.document': ['.docx'],
      'image/*': ['.png', '.jpg', '.jpeg'],
      'audio/*': ['.mp3', '.wav', '.m4a'],
    },
  });

  const handleUrlSubmit = () => {
    if (!urlInput.trim()) {
      toast.error('Please enter a URL');
      return;
    }
    uploadMutation.mutate({ url: urlInput, type: 'url' });
  };

  const handleTextSubmit = () => {
    if (!textInput.trim()) {
      toast.error('Please enter some text');
      return;
    }
    uploadMutation.mutate({ text: textInput, type: 'text' });
  };

  const getFileIcon = (type: string) => {
    switch (type) {
      case 'pdf':
      case 'docx':
        return <FileText className="h-8 w-8 text-blue-500" />;
      case 'image':
        return <FileImage className="h-8 w-8 text-green-500" />;
      case 'audio':
        return <FileAudio className="h-8 w-8 text-purple-500" />;
      default:
        return <File className="h-8 w-8 text-gray-500" />;
    }
  };

  const getStatusIcon = (status: string) => {
    switch (status) {
      case 'completed':
        return <CheckCircle className="h-5 w-5 text-green-500" />;
      case 'error':
        return <AlertCircle className="h-5 w-5 text-red-500" />;
      case 'uploading':
      case 'processing':
        return <Loader2 className="h-5 w-5 animate-spin text-primary-600" />;
      default:
        return null;
    }
  };

  return (
    <div className="min-h-screen bg-gray-50">
      <Navigation />

      <div className="mx-auto max-w-6xl px-4 py-8 sm:px-6 lg:px-8">
        <div className="mb-8">
          <h1 className="text-3xl font-bold text-gray-900">Upload Documents</h1>
          <p className="mt-2 text-gray-600">
            Add documents to your knowledge base. Supports text, PDF, Word, images, and audio files.
          </p>
        </div>

        <div className="grid gap-8 lg:grid-cols-2">
          {/* Upload Section */}
          <div className="space-y-6">
            {/* Mode Selector */}
            <div className="flex gap-2">
              <Button
                variant={uploadMode === 'file' ? 'primary' : 'outline'}
                onClick={() => setUploadMode('file')}
                icon={<UploadIcon className="h-4 w-4" />}
              >
                File Upload
              </Button>
              <Button
                variant={uploadMode === 'url' ? 'primary' : 'outline'}
                onClick={() => setUploadMode('url')}
                icon={<LinkIcon className="h-4 w-4" />}
              >
                URL
              </Button>
              <Button
                variant={uploadMode === 'text' ? 'primary' : 'outline'}
                onClick={() => setUploadMode('text')}
                icon={<FileText className="h-4 w-4" />}
              >
                Text
              </Button>
            </div>

            {/* File Upload */}
            {uploadMode === 'file' && (
              <Card>
                <div
                  {...getRootProps()}
                  className={cn(
                    'cursor-pointer rounded-xl border-2 border-dashed p-12 text-center transition-all',
                    isDragActive
                      ? 'border-primary-600 bg-primary-50'
                      : 'border-gray-300 bg-gray-50 hover:border-gray-400'
                  )}
                >
                  <input {...getInputProps()} />
                  <UploadIcon
                    className={cn(
                      'mx-auto h-12 w-12 transition-colors',
                      isDragActive ? 'text-primary-600' : 'text-gray-400'
                    )}
                  />
                  <h3 className="mt-4 text-lg font-medium text-gray-900">
                    {isDragActive ? 'Drop files here' : 'Drag & drop files here'}
                  </h3>
                  <p className="mt-2 text-sm text-gray-500">
                    or click to browse your files
                  </p>
                  <p className="mt-4 text-xs text-gray-400">
                    Supports: TXT, PDF, DOCX, Images (PNG, JPG), Audio (MP3, WAV)
                  </p>
                </div>
              </Card>
            )}

            {/* URL Upload */}
            {uploadMode === 'url' && (
              <Card>
                <h3 className="mb-4 text-lg font-semibold text-gray-900">
                  Upload from URL
                </h3>
                <div className="space-y-4">
                  <Input
                    label="Document URL"
                    placeholder="https://example.com/document.pdf"
                    value={urlInput}
                    onChange={(e) => setUrlInput(e.target.value)}
                  />
                  <Button
                    variant="primary"
                    onClick={handleUrlSubmit}
                    isLoading={uploadMutation.isPending}
                    icon={<LinkIcon className="h-4 w-4" />}
                  >
                    Fetch Document
                  </Button>
                </div>
              </Card>
            )}

            {/* Text Upload */}
            {uploadMode === 'text' && (
              <Card>
                <h3 className="mb-4 text-lg font-semibold text-gray-900">
                  Add Text Directly
                </h3>
                <div className="space-y-4">
                  <div>
                    <label className="mb-2 block text-sm font-medium text-gray-700">
                      Text Content
                    </label>
                    <textarea
                      className="w-full rounded-lg border border-gray-300 p-3 text-gray-900 focus:border-primary-600 focus:outline-none focus:ring-2 focus:ring-primary-500/20"
                      rows={10}
                      placeholder="Paste your text content here..."
                      value={textInput}
                      onChange={(e) => setTextInput(e.target.value)}
                    />
                  </div>
                  <Button
                    variant="primary"
                    onClick={handleTextSubmit}
                    isLoading={uploadMutation.isPending}
                    icon={<FileText className="h-4 w-4" />}
                  >
                    Add Text
                  </Button>
                </div>
              </Card>
            )}
          </div>

          {/* Documents List */}
          <div>
            <Card>
              <div className="mb-4 flex items-center justify-between">
                <h3 className="text-lg font-semibold text-gray-900">
                  Uploaded Documents
                </h3>
                <span className="rounded-full bg-primary-100 px-3 py-1 text-sm font-medium text-primary-700">
                  {documents.length} documents
                </span>
              </div>

              <div className="max-h-[600px] space-y-3 overflow-y-auto scrollbar-thin">
                <AnimatePresence>
                  {documents.map((doc) => (
                    <motion.div
                      key={doc.id}
                      initial={{ opacity: 0, x: -20 }}
                      animate={{ opacity: 1, x: 0 }}
                      exit={{ opacity: 0, x: 20 }}
                      className="flex items-center gap-4 rounded-lg border border-gray-200 bg-white p-4 transition-all hover:shadow-md"
                    >
                      {getFileIcon(doc.type)}
                      <div className="flex-1 min-w-0">
                        <h4 className="truncate font-medium text-gray-900">
                          {doc.name}
                        </h4>
                        <div className="mt-1 flex items-center gap-2 text-xs text-gray-500">
                          <span>{formatBytes(doc.size)}</span>
                          <span>•</span>
                          <span>
                            {new Date(doc.uploadedAt).toLocaleDateString()}
                          </span>
                        </div>
                      </div>
                      <div className="flex items-center gap-2">
                        {getStatusIcon(doc.status)}
                        <button
                          onClick={() => deleteMutation.mutate(doc.id)}
                          className="rounded-lg p-2 text-gray-400 hover:bg-red-50 hover:text-red-600 transition-colors"
                        >
                          <Trash2 className="h-4 w-4" />
                        </button>
                      </div>
                    </motion.div>
                  ))}
                </AnimatePresence>

                {documents.length === 0 && (
                  <div className="rounded-lg border-2 border-dashed border-gray-300 bg-gray-50 p-12 text-center">
                    <File className="mx-auto h-12 w-12 text-gray-400" />
                    <p className="mt-2 text-sm text-gray-500">
                      No documents uploaded yet
                    </p>
                  </div>
                )}
              </div>
            </Card>
          </div>
        </div>
      </div>
    </div>
  );
}
