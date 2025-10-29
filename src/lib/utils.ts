// Local fallback for twMerge to avoid external dependency
function twMerge(input: string): string {
  if (!input) return '';
  const parts = input.split(/\s+/).filter(Boolean);
  return Array.from(new Set(parts)).join(' ');
}

type ClassValue =
  | string
  | number
  | boolean
  | null
  | undefined
  | { [key: string]: any }
  | ClassValue[];

function clsx(...inputs: ClassValue[]): string {
  const classes: string[] = [];

  function handle(input: ClassValue) {
    if (!input && input !== 0) return;
    if (typeof input === 'string' || typeof input === 'number') {
      classes.push(String(input));
    } else if (Array.isArray(input)) {
      input.forEach(handle);
    } else if (typeof input === 'object') {
      for (const key in input as { [key: string]: any }) {
        if ((input as { [key: string]: any })[key]) {
          classes.push(key);
        }
      }
    }
  }

  inputs.forEach(handle);
  return classes.join(' ');
}

export function cn(...inputs: ClassValue[]) {
  return twMerge(clsx(...inputs));
}

export function formatBytes(bytes: number, decimals: number = 2): string {
  if (bytes === 0) return '0 Bytes';

  const k = 1024;
  const dm = decimals < 0 ? 0 : decimals;
  const sizes = ['Bytes', 'KB', 'MB', 'GB', 'TB'];

  const i = Math.floor(Math.log(bytes) / Math.log(k));

  return parseFloat((bytes / Math.pow(k, i)).toFixed(dm)) + ' ' + sizes[i];
}

export function formatLatency(ms: number): string {
  if (ms < 1000) {
    return `${ms.toFixed(0)}ms`;
  }
  return `${(ms / 1000).toFixed(2)}s`;
}

export function truncateText(text: string, maxLength: number): string {
  if (text.length <= maxLength) return text;
  return text.slice(0, maxLength) + '...';
}

export function debounce<T extends (...args: any[]) => any>(
  func: T,
  wait: number
): (...args: Parameters<T>) => void {
  let timeout: NodeJS.Timeout | null = null;

  return function executedFunction(...args: Parameters<T>) {
    const later = () => {
      timeout = null;
      func(...args);
    };

    if (timeout) {
      clearTimeout(timeout);
    }
    timeout = setTimeout(later, wait);
  };
}

export function getProviderColor(provider: string): string {
  const colors: Record<string, string> = {
    openai: '#10A37F',
    google: '#4285F4',
    anthropic: '#D97706',
    meta: '#0668E1',
    mistral: '#FF7000',
  };
  return colors[provider] || '#6B7280';
}

export function getProviderIcon(provider: string): string {
  const icons: Record<string, string> = {
    openai: '🤖',
    google: '🔷',
    anthropic: '🟠',
    meta: '🦙',
    mistral: '🌪️',
  };
  return icons[provider] || '📝';
}
