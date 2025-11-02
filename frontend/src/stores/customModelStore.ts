import { create } from 'zustand';
import { persist } from 'zustand/middleware';
import { CustomModel } from '@/types';

interface CustomModelStore {
  customModels: CustomModel[];
  addCustomModel: (model: CustomModel) => void;
  updateCustomModel: (id: string, model: Partial<CustomModel>) => void;
  deleteCustomModel: (id: string) => void;
  setCustomModels: (models: CustomModel[]) => void;
}

export const useCustomModelStore = create<CustomModelStore>()(
  persist(
    (set) => ({
      customModels: [],
      
      addCustomModel: (model) =>
        set((state) => ({
          customModels: [...state.customModels, model],
        })),
      
      updateCustomModel: (id, update) =>
        set((state) => ({
          customModels: state.customModels.map((model) =>
            model.id === id ? { ...model, ...update } : model
          ),
        })),
      
      deleteCustomModel: (id) =>
        set((state) => ({
          customModels: state.customModels.filter((model) => model.id !== id),
        })),
      
      setCustomModels: (models) =>
        set({ customModels: models }),
    }),
    {
      name: 'custom-models-storage',
    }
  )
);
