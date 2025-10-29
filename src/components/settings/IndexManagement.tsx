'use client';

import { useState } from 'react';
import { 
  Database, RefreshCw, Trash2, Download, 
  BarChart3, AlertTriangle, CheckCircle 
} from 'lucide-react';
import Button from '../common/Button';
import { formatBytes } from '@/lib/utils';

interface IndexStats {
  vectorCount: number;
  diskSize: number;
  lastUpdated: Date;
  health: 'healthy' | 'warning' | 'error';
}

interface IndexManagementProps {
  stats?: IndexStats;
  onRebuild?: () => void;
  onClear?: () => void;
  onExport?: () => void;
}

const DEFAULT_STATS: IndexStats = {
  vectorCount: 12458,
  diskSize: 245 * 1024 * 1024,
  lastUpdated: new Date(),
  health: 'healthy',
};

export default function IndexManagement({ 
  stats = DEFAULT_STATS,
  onRebuild,
  onClear,
  onExport
}: IndexManagementProps) {
  const [showDangerZone, setShowDangerZone] = useState(false);
  const [isRebuilding, setIsRebuilding] = useState(false);
  const [showClearConfirm, setShowClearConfirm] = useState(false);

  const handleRebuild = async () => {
    setIsRebuilding(true);
    if (onRebuild) {
      await onRebuild();
    }
    setTimeout(() => setIsRebuilding(false), 3000);
  };

  const handleClear = () => {
    if (onClear) {
      onClear();
    }
    setShowClearConfirm(false);
  };

  const getHealthIcon = () => {
    switch (stats.health) {
      case 'healthy':
        return <CheckCircle className="w-5 h-5 text-green-500" />;
      case 'warning':
        return <AlertTriangle className="w-5 h-5 text-yellow-500" />;
      case 'error':
        return <AlertTriangle className="w-5 h-5 text-red-500" />;
    }
  };

  const getHealthText = () => {
    switch (stats.health) {
      case 'healthy':
        return 'Healthy';
      case 'warning':
        return 'Warning';
      case 'error':
        return 'Error';
    }
  };

  return (
    <div className="space-y-6">
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
        <div className="p-4 bg-white rounded-lg border border-slate-200 shadow-sm">
          <div className="flex items-center gap-2 mb-2">
            <Database className="w-5 h-5 text-blue-500" />
            <p className="text-sm text-slate-600">Vector Count</p>
          </div>
          <p className="text-2xl font-bold text-slate-900">
            {stats.vectorCount.toLocaleString()}
          </p>
        </div>

        <div className="p-4 bg-white rounded-lg border border-slate-200 shadow-sm">
          <div className="flex items-center gap-2 mb-2">
            <BarChart3 className="w-5 h-5 text-purple-500" />
            <p className="text-sm text-slate-600">Disk Size</p>
          </div>
          <p className="text-2xl font-bold text-slate-900">
            {formatBytes(stats.diskSize)}
          </p>
        </div>

        <div className="p-4 bg-white rounded-lg border border-slate-200 shadow-sm">
          <div className="flex items-center gap-2 mb-2">
            <RefreshCw className="w-5 h-5 text-green-500" />
            <p className="text-sm text-slate-600">Last Updated</p>
          </div>
          <p className="text-sm font-medium text-slate-900">
            {stats.lastUpdated.toLocaleDateString()}
          </p>
          <p className="text-xs text-slate-500">
            {stats.lastUpdated.toLocaleTimeString()}
          </p>
        </div>

        <div className="p-4 bg-white rounded-lg border border-slate-200 shadow-sm">
          <div className="flex items-center gap-2 mb-2">
            {getHealthIcon()}
            <p className="text-sm text-slate-600">Health Status</p>
          </div>
          <p className="text-2xl font-bold text-slate-900">
            {getHealthText()}
          </p>
        </div>
      </div>

      <div className="space-y-3">
        <h3 className="text-lg font-semibold text-slate-900">Index Actions</h3>
        
        <div className="flex flex-wrap gap-2">
          <Button
            variant="outline"
            onClick={handleRebuild}
            disabled={isRebuilding}
          >
            <RefreshCw className={`w-4 h-4 mr-2 ${isRebuilding ? 'animate-spin' : ''}`} />
            {isRebuilding ? 'Rebuilding...' : 'Rebuild Index'}
          </Button>

          <Button variant="outline" onClick={onExport}>
            <Download className="w-4 h-4 mr-2" />
            Export Metadata
          </Button>

          <Button
            variant="outline"
            onClick={() => window.open('/statistics', '_blank')}
          >
            <BarChart3 className="w-4 h-4 mr-2" />
            View Statistics
          </Button>
        </div>
      </div>

      <div className="pt-6 border-t border-slate-200">
        <button
          onClick={() => setShowDangerZone(!showDangerZone)}
          className="flex items-center gap-2 text-red-600 hover:text-red-700 font-medium"
        >
          <AlertTriangle className="w-5 h-5" />
          Danger Zone
        </button>

        {showDangerZone && (
          <div className="mt-4 p-4 bg-red-50 border border-red-200 rounded-lg">
            <h4 className="text-sm font-semibold text-red-900 mb-2">
              Clear Vector Index
            </h4>
            <p className="text-sm text-red-700 mb-4">
              This will permanently delete all vectors from the index. This action cannot be undone.
            </p>
            
            {!showClearConfirm ? (
              <Button
                variant="outline"
                onClick={() => setShowClearConfirm(true)}
                className="border-red-300 text-red-700 hover:bg-red-100"
              >
                <Trash2 className="w-4 h-4 mr-2" />
                Clear Index
              </Button>
            ) : (
              <div className="space-y-2">
                <p className="text-sm font-medium text-red-900">
                  Are you absolutely sure?
                </p>
                <div className="flex gap-2">
                  <Button
                    onClick={handleClear}
                    className="bg-red-600 hover:bg-red-700"
                  >
                    Yes, Clear Index
                  </Button>
                  <Button
                    variant="outline"
                    onClick={() => setShowClearConfirm(false)}
                  >
                    Cancel
                  </Button>
                </div>
              </div>
            )}
          </div>
        )}
      </div>
    </div>
  );
}