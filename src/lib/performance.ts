export const measurePerformance = (name: string) => {
  const startTime = performance.now();

  return {
    end: () => {
      const endTime = performance.now();
      const duration = endTime - startTime;
      
      if (process.env.NODE_ENV === 'development') {
        console.log(`[Performance] ${name}: ${duration.toFixed(2)}ms`);
      }

      return duration;
    },
  };
};

export const trackQueryPerformance = (
  modelCount: number,
  duration: number,
  success: boolean
) => {
  if (typeof window !== 'undefined' && (window as any).analytics) {
    (window as any).analytics.track('Query Submitted', {
      duration,
      modelCount,
      success,
      timestamp: new Date().toISOString(),
    });
  }
};

export const reportWebVitals = (metric: any) => {
  if (process.env.NODE_ENV === 'production') {
    const body = JSON.stringify(metric);
    const url = '/api/analytics';

    if (navigator.sendBeacon) {
      navigator.sendBeacon(url, body);
    } else {
      fetch(url, { body, method: 'POST', keepalive: true });
    }
  }
};
