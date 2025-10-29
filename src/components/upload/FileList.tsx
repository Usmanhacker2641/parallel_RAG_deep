'use client';

import { useState } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import { 
  FileText, Image, Music, Trash2, Eye, Search,
  ChevronDown, ChevronUp, Download, MoreVertical
} from 'lucide-react';
import { UploadedDocument, DocumentType } from '@/types';
import { formatBytes } from '@/lib/utils';

interface FileListProps {
  documents: UploadedDocument[];
  onDelete?: (id: string) => void;
  onPreview?: (id: string) => void;
  onBatchDelete?: (ids: string[]) => void;
}

const ITEMS_PER_PAGE = 20;

export default function FileList({ 
  documents, 
  onDelete, 
  onPreview,
  onBatchDelete 
}: FileListProps) {
  const [searchQuery, setSearchQuery] = useState('');
  const [sortBy, setSortBy] = useState<'name' | 'size' | 'date'>('date');
  const [sortOrder, setSortOrder] = useState<'asc' | 'desc'>('desc');
  const [currentPage, setCurrentPage] = useState(1);
  const [selectedIds, setSelectedIds] = useState<Set<string>>(new Set());

  const getFileIcon = (type: DocumentType) => {
    switch (type) {
      case 'pdf':
      case 'docx':
      case 'text':
        return <FileText className="w-5 h-5 text-blue-500" />;
      case 'image':
        return <Image className="w-5 h-5 text-green-500" />;
      case 'audio':
        return <Music className="w-5 h-5 text-purple-500" />;
      default:
        return <FileText className="w-5 h-5 text-slate-500" />;
    }
  };

  const filteredDocuments = documents.filter(doc =>
    doc.name.toLowerCase().includes(searchQuery.toLowerCase())
  );

  const sortedDocuments = [...filteredDocuments].sort((a, b) => {
    let comparison = 0;
    switch (sortBy) {
      case 'name':
        comparison = a.name.localeCompare(b.name);
        break;
      case 'size':
        comparison = a.size - b.size;
        break;
      case 'date':
        comparison = new Date(a.uploadedAt).getTime() - new Date(b.uploadedAt).getTime();
        break;
    }
    return sortOrder === 'asc' ? comparison : -comparison;
  });

  const totalPages = Math.ceil(sortedDocuments.length / ITEMS_PER_PAGE);
  const paginatedDocuments = sortedDocuments.slice(
    (currentPage - 1) * ITEMS_PER_PAGE,
    currentPage * ITEMS_PER_PAGE
  );

  const toggleSort = (field: 'name' | 'size' | 'date') => {
    if (sortBy === field) {
      setSortOrder(sortOrder === 'asc' ? 'desc' : 'asc');
    } else {
      setSortBy(field);
      setSortOrder('asc');
    }
  };

  const toggleSelectAll = () => {
    if (selectedIds.size === paginatedDocuments.length) {
      setSelectedIds(new Set());
    } else {
      setSelectedIds(new Set(paginatedDocuments.map(doc => doc.id)));
    }
  };

  const toggleSelect = (id: string) => {
    const newSelectedIds = new Set(selectedIds);
    if (newSelectedIds.has(id)) {
      newSelectedIds.delete(id);
    } else {
      newSelectedIds.add(id);
    }
    setSelectedIds(newSelectedIds);
  };

  const handleBatchDelete = () => {
    if (onBatchDelete && selectedIds.size > 0) {
      onBatchDelete(Array.from(selectedIds));
      setSelectedIds(new Set());
    }
  };

  return (
    <div className="space-y-4">
      <div className="flex flex-col sm:flex-row gap-4 items-start sm:items-center justify-between">
        <div className="relative flex-1 max-w-md w-full">
          <Search className="absolute left-3 top-1/2 transform -translate-y-1/2 w-5 h-5 text-slate-400" />
          <input
            type="text"
            placeholder="Search files..."
            value={searchQuery}
            onChange={(e) => setSearchQuery(e.target.value)}
            className="w-full pl-10 pr-4 py-2 border border-slate-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
          />
        </div>

        {selectedIds.size > 0 && (
          <button
            onClick={handleBatchDelete}
            className="px-4 py-2 bg-red-500 text-white rounded-lg hover:bg-red-600 transition-colors flex items-center gap-2"
          >
            <Trash2 className="w-4 h-4" />
            Delete {selectedIds.size} selected
          </button>
        )}
      </div>

      <div className="hidden md:block overflow-x-auto">
        <table className="w-full">
          <thead>
            <tr className="border-b border-slate-200">
              <th className="text-left p-4">
                <input
                  type="checkbox"
                  checked={selectedIds.size === paginatedDocuments.length && paginatedDocuments.length > 0}
                  onChange={toggleSelectAll}
                  className="rounded"
                />
              </th>
              <th className="text-left p-4">
                <button
                  onClick={() => toggleSort('name')}
                  className="flex items-center gap-2 font-semibold text-slate-700 hover:text-blue-500"
                >
                  Name
                  {sortBy === 'name' && (
                    sortOrder === 'asc' ? <ChevronUp className="w-4 h-4" /> : <ChevronDown className="w-4 h-4" />
                  )}
                </button>
              </th>
              <th className="text-left p-4">
                <button
                  onClick={() => toggleSort('size')}
                  className="flex items-center gap-2 font-semibold text-slate-700 hover:text-blue-500"
                >
                  Size
                  {sortBy === 'size' && (
                    sortOrder === 'asc' ? <ChevronUp className="w-4 h-4" /> : <ChevronDown className="w-4 h-4" />
                  )}
                </button>
              </th>
              <th className="text-left p-4">Status</th>
              <th className="text-left p-4">
                <button
                  onClick={() => toggleSort('date')}
                  className="flex items-center gap-2 font-semibold text-slate-700 hover:text-blue-500"
                >
                  Date
                  {sortBy === 'date' && (
                    sortOrder === 'asc' ? <ChevronUp className="w-4 h-4" /> : <ChevronDown className="w-4 h-4" />
                  )}
                </button>
              </th>
              <th className="text-left p-4">Actions</th>
            </tr>
          </thead>
          <tbody>
            <AnimatePresence>
              {paginatedDocuments.map((doc) => (
                <motion.tr
                  key={doc.id}
                  initial={{ opacity: 0 }}
                  animate={{ opacity: 1 }}
                  exit={{ opacity: 0 }}
                  className="border-b border-slate-100 hover:bg-slate-50"
                >
                  <td className="p-4">
                    <input
                      type="checkbox"
                      checked={selectedIds.has(doc.id)}
                      onChange={() => toggleSelect(doc.id)}
                      className="rounded"
                    />
                  </td>
                  <td className="p-4">
                    <div className="flex items-center gap-3">
                      {getFileIcon(doc.type)}
                      <span className="text-sm font-medium text-slate-700">{doc.name}</span>
                    </div>
                  </td>
                  <td className="p-4 text-sm text-slate-600">{formatBytes(doc.size)}</td>
                  <td className="p-4">
                    <span className={`
                      px-2 py-1 rounded-full text-xs font-medium
                      ${doc.status === 'completed' ? 'bg-green-100 text-green-700' : ''}
                      ${doc.status === 'error' ? 'bg-red-100 text-red-700' : ''}
                      ${doc.status === 'uploading' || doc.status === 'processing' ? 'bg-blue-100 text-blue-700' : ''}
                    `}>
                      {doc.status}
                    </span>
                  </td>
                  <td className="p-4 text-sm text-slate-600">
                    {new Date(doc.uploadedAt).toLocaleDateString()}
                  </td>
                  <td className="p-4">
                    <div className="flex items-center gap-2">
                      {onPreview && (
                        <button
                          onClick={() => onPreview(doc.id)}
                          className="p-2 hover:bg-slate-100 rounded transition-colors"
                          title="Preview"
                        >
                          <Eye className="w-4 h-4 text-slate-600" />
                        </button>
                      )}
                      {onDelete && (
                        <button
                          onClick={() => onDelete(doc.id)}
                          className="p-2 hover:bg-red-50 rounded transition-colors"
                          title="Delete"
                        >
                          <Trash2 className="w-4 h-4 text-red-500" />
                        </button>
                      )}
                    </div>
                  </td>
                </motion.tr>
              ))}
            </AnimatePresence>
          </tbody>
        </table>
      </div>

      <div className="md:hidden space-y-3">
        {paginatedDocuments.map((doc) => (
          <motion.div
            key={doc.id}
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            className="p-4 bg-white rounded-lg border border-slate-200 shadow-sm"
          >
            <div className="flex items-start justify-between mb-3">
              <div className="flex items-center gap-3 flex-1">
                <input
                  type="checkbox"
                  checked={selectedIds.has(doc.id)}
                  onChange={() => toggleSelect(doc.id)}
                  className="rounded mt-1"
                />
                {getFileIcon(doc.type)}
                <div className="flex-1 min-w-0">
                  <p className="font-medium text-slate-700 truncate">{doc.name}</p>
                  <p className="text-sm text-slate-500">{formatBytes(doc.size)}</p>
                </div>
              </div>
              <span className={`
                px-2 py-1 rounded-full text-xs font-medium
                ${doc.status === 'completed' ? 'bg-green-100 text-green-700' : ''}
                ${doc.status === 'error' ? 'bg-red-100 text-red-700' : ''}
                ${doc.status === 'uploading' || doc.status === 'processing' ? 'bg-blue-100 text-blue-700' : ''}
              `}>
                {doc.status}
              </span>
            </div>
            <div className="flex items-center justify-between text-sm text-slate-600">
              <span>{new Date(doc.uploadedAt).toLocaleDateString()}</span>
              <div className="flex items-center gap-2">
                {onPreview && (
                  <button
                    onClick={() => onPreview(doc.id)}
                    className="p-2 hover:bg-slate-100 rounded"
                  >
                    <Eye className="w-4 h-4" />
                  </button>
                )}
                {onDelete && (
                  <button
                    onClick={() => onDelete(doc.id)}
                    className="p-2 hover:bg-red-50 rounded"
                  >
                    <Trash2 className="w-4 h-4 text-red-500" />
                  </button>
                )}
              </div>
            </div>
          </motion.div>
        ))}
      </div>

      {totalPages > 1 && (
        <div className="flex items-center justify-center gap-2 pt-4">
          <button
            onClick={() => setCurrentPage(Math.max(1, currentPage - 1))}
            disabled={currentPage === 1}
            className="px-4 py-2 border border-slate-300 rounded-lg hover:bg-slate-50 disabled:opacity-50 disabled:cursor-not-allowed"
          >
            Previous
          </button>
          <span className="text-sm text-slate-600">
            Page {currentPage} of {totalPages}
          </span>
          <button
            onClick={() => setCurrentPage(Math.min(totalPages, currentPage + 1))}
            disabled={currentPage === totalPages}
            className="px-4 py-2 border border-slate-300 rounded-lg hover:bg-slate-50 disabled:opacity-50 disabled:cursor-not-allowed"
          >
            Next
          </button>
        </div>
      )}
    </div>
  );
}