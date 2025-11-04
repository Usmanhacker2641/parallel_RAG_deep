'use client';

import { useState, useEffect } from 'react';
import { Plus, Trash2, Edit2, Save, X } from 'lucide-react';
import { motion, AnimatePresence } from 'framer-motion';
import Button from '../common/Button';
import Input from '../common/Input';
import { CustomModel } from '@/types';
import { useCustomModelStore } from '@/stores/customModelStore';

interface CustomModelManagerProps {
  customModels?: CustomModel[];
  onSave?: (models: CustomModel[]) => void;
}

export default function CustomModelManager({ 
  customModels = [],
  onSave 
}: CustomModelManagerProps) {
  const { customModels: storedModels, setCustomModels: setStoredModels } = useCustomModelStore();
  const [models, setModels] = useState<CustomModel[]>(customModels.length > 0 ? customModels : storedModels);
  const [isAdding, setIsAdding] = useState(false);
  const [editingId, setEditingId] = useState<string | null>(null);
  const [formData, setFormData] = useState<Partial<CustomModel>>({
    name: '',
    provider: 'openai',
    description: '',
    apiEndpoint: '',
    apiKey: '',
    maxTokens: 4096,
  });

  // Sync with customModels prop when it changes
  useEffect(() => {
    if (customModels && customModels.length > 0) {
      setModels(customModels);
    }
  }, [customModels]);

  // Sync with store on mount only if customModels is empty
  useEffect(() => {
    if (customModels.length === 0 && storedModels.length > 0) {
      setModels(storedModels);
    }
  }, [customModels, storedModels]);

  const handleAddModel = () => {
    if (!formData.name || !formData.apiEndpoint || !formData.apiKey) {
      return;
    }

    const newModel: CustomModel = {
      id: `custom-${Date.now()}`,
      name: formData.name,
      provider: formData.provider || 'openai',
      description: formData.description || '',
      maxTokens: formData.maxTokens || 4096,
      icon: '🤖',
      apiEndpoint: formData.apiEndpoint,
      apiKey: formData.apiKey,
      isCustom: true,
    };

    const updatedModels = [...models, newModel];
    setModels(updatedModels);
    setStoredModels(updatedModels); // Save to store
    setIsAdding(false);
    setFormData({
      name: '',
      provider: 'openai',
      description: '',
      apiEndpoint: '',
      apiKey: '',
      maxTokens: 4096,
    });

    if (onSave) {
      onSave(updatedModels);
    }
  };

  const handleUpdateModel = () => {
    if (!editingId || !formData.name || !formData.apiEndpoint || !formData.apiKey) {
      return;
    }

    const updatedModels = models.map(model => {
      if (model.id === editingId) {
        return {
          ...model,
          name: formData.name!,
          provider: formData.provider || model.provider,
          description: formData.description || '',
          apiEndpoint: formData.apiEndpoint!,
          apiKey: formData.apiKey!,
          maxTokens: formData.maxTokens || 4096,
        };
      }
      return model;
    });

    setModels(updatedModels);
    setStoredModels(updatedModels); // Save to store
    setEditingId(null);
    setFormData({
      name: '',
      provider: 'openai',
      description: '',
      apiEndpoint: '',
      apiKey: '',
      maxTokens: 4096,
    });

    if (onSave) {
      onSave(updatedModels);
    }
  };

  const handleDeleteModel = (id: string) => {
    const updatedModels = models.filter(model => model.id !== id);
    setModels(updatedModels);
    setStoredModels(updatedModels); // Save to store
    
    if (onSave) {
      onSave(updatedModels);
    }
  };

  const handleEditModel = (model: CustomModel) => {
    setEditingId(model.id);
    setFormData({
      name: model.name,
      provider: model.provider,
      description: model.description,
      apiEndpoint: model.apiEndpoint,
      apiKey: model.apiKey,
      maxTokens: model.maxTokens,
    });
    setIsAdding(false);
  };

  const handleCancel = () => {
    setIsAdding(false);
    setEditingId(null);
    setFormData({
      name: '',
      provider: 'openai',
      description: '',
      apiEndpoint: '',
      apiKey: '',
      maxTokens: 4096,
    });
  };

  return (
    <div className="space-y-4">
      <div className="flex items-center justify-between">
        <div>
          <h3 className="text-lg font-semibold text-slate-900 dark:text-slate-100">
            Custom AI Models
          </h3>
          <p className="text-sm text-slate-600 dark:text-slate-400 mt-1">
            Add your favorite AI models with custom API configurations
          </p>
        </div>
        {!isAdding && !editingId && (
          <Button
            onClick={() => setIsAdding(true)}
            variant="primary"
            size="sm"
            icon={<Plus className="w-4 h-4" />}
          >
            Add Model
          </Button>
        )}
      </div>

      {/* Add/Edit Form */}
      <AnimatePresence>
        {(isAdding || editingId) && (
          <motion.div
            initial={{ opacity: 0, height: 0 }}
            animate={{ opacity: 1, height: 'auto' }}
            exit={{ opacity: 0, height: 0 }}
            className="overflow-hidden"
          >
            <div className="border-2 border-dashed border-slate-300 dark:border-slate-600 rounded-lg p-6 space-y-4 bg-slate-50 dark:bg-slate-800/50">
              <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                <Input
                  label="Model Name"
                  placeholder="e.g., My Custom GPT"
                  value={formData.name}
                  onChange={(e) => setFormData({ ...formData, name: e.target.value })}
                  required
                />

                <div>
                  <label className="block text-sm font-medium text-slate-700 dark:text-slate-300 mb-2">
                    Provider Type
                  </label>
                  <select
                    value={formData.provider}
                    onChange={(e) => setFormData({ ...formData, provider: e.target.value as any })}
                    className="w-full rounded-lg border border-slate-300 dark:border-slate-600 bg-white dark:bg-slate-700 px-4 py-2 text-slate-900 dark:text-slate-100 focus:border-primary-600 focus:outline-none focus:ring-2 focus:ring-primary-500/20"
                  >
                    <option value="openai">OpenAI</option>
                    <option value="google">Google</option>
                    <option value="anthropic">Anthropic</option>
                    <option value="meta">Meta</option>
                    <option value="mistral">Mistral</option>
                  </select>
                </div>

                <Input
                  label="API Endpoint"
                  placeholder="https://api.example.com/v1/chat/completions"
                  value={formData.apiEndpoint}
                  onChange={(e) => setFormData({ ...formData, apiEndpoint: e.target.value })}
                  required
                />

                <Input
                  label="API Key"
                  type="password"
                  placeholder="sk-..."
                  value={formData.apiKey}
                  onChange={(e) => setFormData({ ...formData, apiKey: e.target.value })}
                  required
                />

                <Input
                  label="Max Tokens"
                  type="number"
                  placeholder="4096"
                  value={formData.maxTokens?.toString()}
                  onChange={(e) => setFormData({ ...formData, maxTokens: parseInt(e.target.value) })}
                />
              </div>

              <Input
                label="Description (Optional)"
                placeholder="Describe what this model is best for..."
                value={formData.description}
                onChange={(e) => setFormData({ ...formData, description: e.target.value })}
              />

              <div className="flex gap-2 justify-end">
                <Button
                  onClick={handleCancel}
                  variant="outline"
                  icon={<X className="w-4 h-4" />}
                >
                  Cancel
                </Button>
                <Button
                  onClick={editingId ? handleUpdateModel : handleAddModel}
                  variant="primary"
                  icon={<Save className="w-4 h-4" />}
                >
                  {editingId ? 'Update Model' : 'Add Model'}
                </Button>
              </div>
            </div>
          </motion.div>
        )}
      </AnimatePresence>

      {/* Models List */}
      {models.length > 0 ? (
        <div className="space-y-3">
          <AnimatePresence>
            {models.map((model) => (
              <motion.div
                key={model.id}
                initial={{ opacity: 0, y: -10 }}
                animate={{ opacity: 1, y: 0 }}
                exit={{ opacity: 0, x: -100 }}
                className="border border-slate-200 dark:border-slate-700 rounded-lg p-4 bg-white dark:bg-slate-800 hover:shadow-md transition-shadow"
              >
                <div className="flex items-start justify-between">
                  <div className="flex-1">
                    <div className="flex items-center gap-2">
                      <span className="text-2xl">{model.icon}</span>
                      <div>
                        <h4 className="font-semibold text-slate-900 dark:text-slate-100">
                          {model.name}
                        </h4>
                        <p className="text-xs text-slate-500 dark:text-slate-400">
                          {model.provider} • Max Tokens: {model.maxTokens}
                        </p>
                      </div>
                    </div>
                    {model.description && (
                      <p className="text-sm text-slate-600 dark:text-slate-400 mt-2">
                        {model.description}
                      </p>
                    )}
                    <div className="mt-2 space-y-1">
                      <p className="text-xs text-slate-500 dark:text-slate-400">
                        <span className="font-medium">Endpoint:</span> {model.apiEndpoint}
                      </p>
                      <p className="text-xs text-slate-500 dark:text-slate-400">
                        <span className="font-medium">API Key:</span> {model.apiKey.substring(0, 10)}...
                      </p>
                    </div>
                  </div>
                  <div className="flex gap-2 ml-4">
                    <button
                      onClick={() => handleEditModel(model)}
                      className="p-2 text-slate-600 dark:text-slate-400 hover:text-primary-600 dark:hover:text-primary-500 hover:bg-slate-100 dark:hover:bg-slate-700 rounded-lg transition-colors"
                      title="Edit model"
                    >
                      <Edit2 className="w-4 h-4" />
                    </button>
                    <button
                      onClick={() => handleDeleteModel(model.id)}
                      className="p-2 text-slate-600 dark:text-slate-400 hover:text-red-600 dark:hover:text-red-500 hover:bg-red-50 dark:hover:bg-red-900/20 rounded-lg transition-colors"
                      title="Delete model"
                    >
                      <Trash2 className="w-4 h-4" />
                    </button>
                  </div>
                </div>
              </motion.div>
            ))}
          </AnimatePresence>
        </div>
      ) : (
        <div className="text-center py-12 border-2 border-dashed border-slate-200 dark:border-slate-700 rounded-lg bg-slate-50 dark:bg-slate-800/50">
          <div className="text-4xl mb-3">🤖</div>
          <p className="text-slate-600 dark:text-slate-400 mb-2">No custom models yet</p>
          <p className="text-sm text-slate-500 dark:text-slate-500">
            Click "Add Model" to add your favorite AI models
          </p>
        </div>
      )}
    </div>
  );
}
