'use client';

import { useState, useEffect } from 'react';
import { useMutation, useQuery, useQueryClient } from '@tanstack/react-query';
import { toast } from 'sonner';
import Navigation from '@/components/layout/Navigation';
import Card from '@/components/common/Card';
import DragDropZone from '@/components/upload/DragDropZone';
import UploadProgress from '@/components/upload/UploadProgress';
import FileList from '@/components/upload/FileList';
import { uploadAPI, UploadRequest } from '@/lib/api';
import { UploadedDocument } from '@/types';

export default function Upload() {
  const [activeUploads, setActiveUploads] = useState<UploadedDocument[]>([]);
  const queryClient = useQueryClient();

  // Load active uploads from localStorage on mount
  useEffect(() => {
    const savedUploads = localStorage.getItem('activeUploads');
    if (savedUploads) {
      try {
        const uploads = JSON.parse(savedUploads);
        // Only restore completed uploads, remove in-progress ones
        const completedUploads = uploads.filter((u: UploadedDocument) => u.status === 'completed');
        setActiveUploads(completedUploads);
      } catch (error) {
        console.error('Failed to load active uploads:', error);
      }
    }
  }, []);

  // Save active uploads to localStorage whenever they change
  useEffect(() => {
    if (activeUploads.length > 0) {
      localStorage.setItem('activeUploads', JSON.stringify(activeUploads));
    }
  }, [activeUploads]);

  const { data: documents = [], refetch } = useQuery({
    queryKey: ['documents'],
    queryFn: uploadAPI.getDocuments,
  });

  const uploadMutation = useMutation({
    mutationFn: (request: UploadRequest) => uploadAPI.uploadDocument(request),
    onSuccess: (data, variables) => {
      toast.success('Document uploaded successfully!');
      // Invalidate and refetch documents
      queryClient.invalidateQueries({ queryKey: ['documents'] });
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
      // Invalidate and refetch documents
      queryClient.invalidateQueries({ queryKey: ['documents'] });
      refetch();
    },
    onError: () => {
      toast.error('Failed to delete document');
    },
  });

  const handleFileAccepted = (files: File[]) => {
    files.forEach((file) => {
      const newUpload: UploadedDocument = {
        id: `upload-${Date.now()}-${Math.random()}`,
        name: file.name,
        type: file.type.startsWith('image') ? 'image' : file.type.startsWith('audio') ? 'audio' : 'text',
        size: file.size,
        uploadedAt: new Date(),
        status: 'uploading',
        progress: 0,
      };
      
      setActiveUploads(prev => [...prev, newUpload]);
      
      const formData = new FormData();
      formData.append('file', file);
      uploadMutation.mutate(formData as any);
      
      simulateUploadProgress(newUpload.id);
    });
  };

  const simulateUploadProgress = (id: string) => {
    let progress = 0;
    const interval = setInterval(() => {
      progress += Math.random() * 20;
      if (progress >= 100) {
        progress = 100;
        clearInterval(interval);
        setActiveUploads(prev =>
          prev.map(upload =>
            upload.id === id
              ? { ...upload, progress: 100, status: 'completed' }
              : upload
          )
        );
      } else {
        setActiveUploads(prev =>
          prev.map(upload =>
            upload.id === id ? { ...upload, progress } : upload
          )
        );
      }
    }, 500);
  };

  const handleCancelUpload = (id: string) => {
    setActiveUploads(prev => prev.filter(upload => upload.id !== id));
  };

  const handleDeleteDocument = (id: string) => {
    // Remove from active uploads if it exists there
    setActiveUploads(prev => prev.filter(doc => doc.id !== id));
    // Delete from backend
    deleteMutation.mutate(id);
  };

  const handleBatchDelete = (ids: string[]) => {
    // Remove from active uploads
    setActiveUploads(prev => prev.filter(doc => !ids.includes(doc.id)));
    // Delete from backend
    ids.forEach(id => deleteMutation.mutate(id));
  };

  // Combine documents from backend and active uploads, avoiding duplicates
  const activeUploadIds = new Set(activeUploads.map(u => u.id));
  const allDocuments = [
    ...activeUploads,
    ...documents.filter((doc: UploadedDocument) => !activeUploadIds.has(doc.id))
  ];

  return (
    <div className="min-h-screen bg-background-light dark:bg-background-dark">
      <Navigation />

      <main className="mx-auto max-w-7xl px-4 py-6 sm:py-8 sm:px-6 lg:px-8">
        <div className="mb-6 sm:mb-8">
          <h1 className="text-2xl sm:text-3xl font-bold text-text-primary-light dark:text-text-primary-dark">
            Upload Documents
          </h1>
          <p className="mt-2 text-sm sm:text-base text-text-secondary-light dark:text-text-secondary-dark">
            Add documents to your knowledge base. Supports text, PDF, Word, images, and audio files.
          </p>
        </div>

        <div className="grid gap-6 lg:gap-8 lg:grid-cols-3">
          <div className="lg:col-span-2 space-y-6">
            <Card>
              <DragDropZone onFileAccepted={handleFileAccepted} />
            </Card>

            {activeUploads.length > 0 && (
              <Card>
                <h2 className="text-lg font-semibold text-slate-900 dark:text-slate-100 mb-4">Active Uploads</h2>
                <div className="space-y-3">
                  {activeUploads.map(upload => (
                    <UploadProgress
                      key={upload.id}
                      document={upload}
                      onCancel={handleCancelUpload}
                    />
                  ))}
                </div>
              </Card>
            )}
          </div>

          <aside className="lg:col-span-1" aria-label="Upload statistics">
            <Card>
              <div className="mb-4">
                <h2 className="text-lg font-semibold text-slate-900 dark:text-slate-100">Quick Stats</h2>
              </div>
              <div className="space-y-3">
                <div className="p-4 bg-blue-50 dark:bg-blue-900/20 rounded-lg border border-blue-100 dark:border-blue-800">
                  <p className="text-sm text-blue-600 dark:text-blue-400 font-medium">Total Documents</p>
                  <p className="text-2xl font-bold text-blue-900 dark:text-blue-300">{allDocuments.length}</p>
                </div>
                <div className="p-4 bg-green-50 dark:bg-green-900/20 rounded-lg border border-green-100 dark:border-green-800">
                  <p className="text-sm text-green-600 dark:text-green-400 font-medium">Completed</p>
                  <p className="text-2xl font-bold text-green-900 dark:text-green-300">
                    {allDocuments.filter(d => d.status === 'completed').length}
                  </p>
                </div>
                <div className="p-4 bg-yellow-50 dark:bg-yellow-900/20 rounded-lg border border-yellow-100 dark:border-yellow-800">
                  <p className="text-sm text-yellow-600 dark:text-yellow-400 font-medium">Processing</p>
                  <p className="text-2xl font-bold text-yellow-900 dark:text-yellow-300">
                    {activeUploads.filter(d => d.status === 'uploading' || d.status === 'processing').length}
                  </p>
                </div>
              </div>
            </Card>
          </aside>
        </div>

        {allDocuments.length > 0 && (
          <div className="mt-6 sm:mt-8">
            <Card>
              <h2 className="text-lg font-semibold text-slate-900 dark:text-slate-100 mb-4">Document Library</h2>
              <FileList
                documents={allDocuments}
                onDelete={handleDeleteDocument}
                onBatchDelete={handleBatchDelete}
              />
            </Card>
          </div>
        )}
      </main>
    </div>
  );
}