'use client';

import { TrendingUp, TrendingDown, Zap, Target, CheckCircle } from 'lucide-react';
import { BarChart, Bar, LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer } from 'recharts';

interface MetricData {
  name: string;
  value: number;
  previous?: number;
  unit?: string;
  icon: typeof Target;
}

interface ChartDataPoint {
  name: string;
  [key: string]: string | number;
}

interface MetricsDisplayProps {
  f1Score?: number;
  cosineSimilarity?: number;
  pearsonCorrelation?: number;
  averageLatency?: number;
  successRate?: number;
  chartData?: ChartDataPoint[];
  comparisonData?: ChartDataPoint[];
}

export default function MetricsDisplay({
  f1Score = 0.87,
  cosineSimilarity = 0.92,
  pearsonCorrelation = 0.85,
  averageLatency = 1247,
  successRate = 0.96,
  chartData = [],
  comparisonData = []
}: MetricsDisplayProps) {
  const metrics: MetricData[] = [
    {
      name: 'F1 Score',
      value: f1Score,
      previous: 0.83,
      icon: Target,
    },
    {
      name: 'Cosine Similarity',
      value: cosineSimilarity,
      previous: 0.89,
      icon: Zap,
    },
    {
      name: 'Pearson Correlation',
      value: pearsonCorrelation,
      previous: 0.81,
      icon: TrendingUp,
    },
    {
      name: 'Avg Latency',
      value: averageLatency,
      previous: 1589,
      unit: 'ms',
      icon: Zap,
    },
    {
      name: 'Success Rate',
      value: successRate * 100,
      previous: 94,
      unit: '%',
      icon: CheckCircle,
    },
  ];

  const getChangeIndicator = (current: number, previous?: number) => {
    if (!previous) return null;
    
    const isLatency = current > 100;
    const change = isLatency 
      ? ((previous - current) / previous) * 100
      : ((current - previous) / previous) * 100;
    
    const isPositive = change > 0;
    const Icon = isPositive ? TrendingUp : TrendingDown;
    
    return (
      <div className={`flex items-center gap-1 text-sm ${isPositive ? 'text-green-600' : 'text-red-600'}`}>
        <Icon className="w-4 h-4" />
        <span>{Math.abs(change).toFixed(1)}%</span>
      </div>
    );
  };

  const sampleChartData = chartData.length > 0 ? chartData : [
    { name: 'GPT-4', accuracy: 89, latency: 1200, f1: 0.87 },
    { name: 'GPT-3.5', accuracy: 82, latency: 800, f1: 0.79 },
    { name: 'Gemini', accuracy: 85, latency: 950, f1: 0.83 },
    { name: 'Claude', accuracy: 88, latency: 1100, f1: 0.86 },
    { name: 'Llama', accuracy: 79, latency: 700, f1: 0.75 },
  ];

  const sampleComparisonData = comparisonData.length > 0 ? comparisonData : [
    { query: 'Q1', gpt4: 0.92, gemini: 0.88, claude: 0.90 },
    { query: 'Q2', gpt4: 0.85, gemini: 0.82, claude: 0.87 },
    { query: 'Q3', gpt4: 0.91, gemini: 0.89, claude: 0.88 },
    { query: 'Q4', gpt4: 0.88, gemini: 0.85, claude: 0.90 },
    { query: 'Q5', gpt4: 0.93, gemini: 0.91, claude: 0.92 },
  ];

  return (
    <div className="space-y-6">
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-5 gap-4">
        {metrics.map((metric) => {
          const Icon = metric.icon;
          return (
            <div 
              key={metric.name}
              className="p-6 bg-white rounded-lg border border-slate-200 shadow-sm hover:shadow-md transition-shadow"
            >
              <div className="flex items-start justify-between mb-3">
                <Icon className="w-6 h-6 text-blue-500" />
                {getChangeIndicator(metric.value, metric.previous)}
              </div>
              
              <p className="text-sm text-slate-600 mb-1">{metric.name}</p>
              
              <div className="flex items-baseline gap-1">
                <p className="text-4xl font-bold text-slate-900">
                  {metric.unit === 'ms' 
                    ? metric.value.toFixed(0)
                    : metric.unit === '%'
                    ? metric.value.toFixed(0)
                    : metric.value.toFixed(2)
                  }
                </p>
                {metric.unit && (
                  <span className="text-sm text-slate-500">{metric.unit}</span>
                )}
              </div>
              
              {metric.previous !== undefined && (
                <p className="text-xs text-slate-500 mt-2">
                  Previous: {metric.unit === 'ms' || metric.unit === '%' 
                    ? metric.previous.toFixed(0) 
                    : metric.previous.toFixed(2)
                  }{metric.unit || ''}
                </p>
              )}
            </div>
          );
        })}
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <div className="p-6 bg-white rounded-lg border border-slate-200 shadow-sm">
          <h3 className="text-lg font-semibold text-slate-900 mb-4">Model Performance Comparison</h3>
          <ResponsiveContainer width="100%" height={300}>
            <BarChart data={sampleChartData}>
              <CartesianGrid strokeDasharray="3 3" stroke="#e2e8f0" />
              <XAxis dataKey="name" stroke="#64748b" fontSize={12} />
              <YAxis stroke="#64748b" fontSize={12} />
              <Tooltip 
                contentStyle={{ 
                  backgroundColor: 'white', 
                  border: '1px solid #e2e8f0',
                  borderRadius: '8px'
                }}
              />
              <Legend />
              <Bar dataKey="accuracy" fill="#3b82f6" name="Accuracy %" />
              <Bar dataKey="f1" fill="#8b5cf6" name="F1 Score" />
            </BarChart>
          </ResponsiveContainer>
        </div>

        <div className="p-6 bg-white rounded-lg border border-slate-200 shadow-sm">
          <h3 className="text-lg font-semibold text-slate-900 mb-4">Latency Trends</h3>
          <ResponsiveContainer width="100%" height={300}>
            <LineChart data={sampleChartData}>
              <CartesianGrid strokeDasharray="3 3" stroke="#e2e8f0" />
              <XAxis dataKey="name" stroke="#64748b" fontSize={12} />
              <YAxis stroke="#64748b" fontSize={12} />
              <Tooltip 
                contentStyle={{ 
                  backgroundColor: 'white', 
                  border: '1px solid #e2e8f0',
                  borderRadius: '8px'
                }}
              />
              <Legend />
              <Line 
                type="monotone" 
                dataKey="latency" 
                stroke="#10b981" 
                strokeWidth={2}
                name="Latency (ms)"
              />
            </LineChart>
          </ResponsiveContainer>
        </div>
      </div>

      <div className="p-6 bg-white rounded-lg border border-slate-200 shadow-sm">
        <h3 className="text-lg font-semibold text-slate-900 mb-4">Query-Level Performance</h3>
        <ResponsiveContainer width="100%" height={300}>
          <LineChart data={sampleComparisonData}>
            <CartesianGrid strokeDasharray="3 3" stroke="#e2e8f0" />
            <XAxis dataKey="query" stroke="#64748b" fontSize={12} />
            <YAxis stroke="#64748b" fontSize={12} domain={[0, 1]} />
            <Tooltip 
              contentStyle={{ 
                backgroundColor: 'white', 
                border: '1px solid #e2e8f0',
                borderRadius: '8px'
              }}
            />
            <Legend />
            <Line type="monotone" dataKey="gpt4" stroke="#3b82f6" strokeWidth={2} name="GPT-4" />
            <Line type="monotone" dataKey="gemini" stroke="#8b5cf6" strokeWidth={2} name="Gemini" />
            <Line type="monotone" dataKey="claude" stroke="#ec4899" strokeWidth={2} name="Claude" />
          </LineChart>
        </ResponsiveContainer>
      </div>
    </div>
  );
}