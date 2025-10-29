'use client';

import { Moon, Sun, Monitor } from 'lucide-react';
import { motion } from 'framer-motion';
import { useTheme } from '@/hooks/useTheme';

export default function ThemeSelector() {
  const { theme, setLightTheme, setDarkTheme, mounted } = useTheme();

  if (!mounted) {
    return null;
  }

  return (
    <div className="space-y-4">
      <h3 className="text-sm font-medium text-text-primary-light dark:text-text-primary-dark">
        Theme Preference
      </h3>
      
      <div className="grid grid-cols-2 gap-3">
        <motion.button
          whileHover={{ scale: 1.02 }}
          whileTap={{ scale: 0.98 }}
          onClick={setLightTheme}
          className={`p-4 rounded-lg border-2 transition-all ${
            theme === 'light'
              ? 'border-primary-600 bg-primary-50 dark:bg-primary-900/20'
              : 'border-border-light dark:border-border-dark hover:border-primary-300'
          }`}
        >
          <Sun className={`w-6 h-6 mx-auto mb-2 ${
            theme === 'light' ? 'text-primary-600' : 'text-text-secondary-light dark:text-text-secondary-dark'
          }`} />
          <p className={`text-sm font-medium ${
            theme === 'light' ? 'text-primary-700 dark:text-primary-400' : 'text-text-secondary-light dark:text-text-secondary-dark'
          }`}>
            Light Mode
          </p>
        </motion.button>

        <motion.button
          whileHover={{ scale: 1.02 }}
          whileTap={{ scale: 0.98 }}
          onClick={setDarkTheme}
          className={`p-4 rounded-lg border-2 transition-all ${
            theme === 'dark'
              ? 'border-primary-600 bg-primary-50 dark:bg-primary-900/20'
              : 'border-border-light dark:border-border-dark hover:border-primary-300'
          }`}
        >
          <Moon className={`w-6 h-6 mx-auto mb-2 ${
            theme === 'dark' ? 'text-primary-600' : 'text-text-secondary-light dark:text-text-secondary-dark'
          }`} />
          <p className={`text-sm font-medium ${
            theme === 'dark' ? 'text-primary-700 dark:text-primary-400' : 'text-text-secondary-light dark:text-text-secondary-dark'
          }`}>
            Dark Mode
          </p>
        </motion.button>
      </div>

      <div className="p-4 bg-background-light dark:bg-surface-dark rounded-lg border border-border-light dark:border-border-dark">
        <div className="flex items-center gap-2 mb-2">
          <Monitor className="w-4 h-4 text-text-secondary-light dark:text-text-secondary-dark" />
          <p className="text-sm font-medium text-text-primary-light dark:text-text-primary-dark">
            Current Theme
          </p>
        </div>
        <p className="text-xs text-text-secondary-light dark:text-text-secondary-dark">
          {theme === 'light' ? 'Using light color scheme' : 'Using dark color scheme'}
        </p>
      </div>
    </div>
  );
}
