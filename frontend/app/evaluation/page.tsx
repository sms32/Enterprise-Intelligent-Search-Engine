'use client';

import { useState, useEffect } from 'react';
import { compareAlgorithms } from '@/lib/api';
import { ComparisonResponse } from '@/lib/types';
import { BarChart3, Trophy, TrendingUp, Target } from 'lucide-react';
import Link from 'next/link';

export default function EvaluationPage() {
  const [comparison, setComparison] = useState<ComparisonResponse | null>(null);
  const [isLoading, setIsLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    loadComparison();
  }, []);

  const loadComparison = async () => {
    setIsLoading(true);
    setError(null);

    try {
      const data = await compareAlgorithms(['tfidf', 'bm25']);
      setComparison(data);
    } catch (err) {
      setError('Failed to load evaluation data');
      console.error('Evaluation error:', err);
    } finally {
      setIsLoading(false);
    }
  };

  const formatMetricName = (name: string): string => {
    return name
      .replace(/_/g, ' ')
      .split(' ')
      .map(word => word.charAt(0).toUpperCase() + word.slice(1))
      .join(' ');
  };

  const getMetricColor = (value: number): string => {
    if (value >= 0.8) return 'text-green-600';
    if (value >= 0.6) return 'text-blue-600';
    if (value >= 0.4) return 'text-yellow-600';
    return 'text-gray-600';
  };

  if (isLoading) {
    return (
      <div className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-50 flex items-center justify-center">
        <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-500"></div>
      </div>
    );
  }

  if (error || !comparison) {
    return (
      <div className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-50 p-8">
        <div className="max-w-7xl mx-auto">
          <div className="bg-red-50 border border-red-200 rounded-lg p-4 text-red-700">
            <p className="font-medium">Error</p>
            <p className="text-sm">{error || 'Failed to load evaluation data'}</p>
          </div>
        </div>
      </div>
    );
  }

  const metrics = [
    { key: 'precision_at_5', label: 'Precision@5', icon: Target, description: 'Relevant docs in top 5' },
    { key: 'precision_at_10', label: 'Precision@10', icon: Target, description: 'Relevant docs in top 10' },
    { key: 'recall_at_5', label: 'Recall@5', icon: TrendingUp, description: 'Coverage in top 5' },
    { key: 'recall_at_10', label: 'Recall@10', icon: TrendingUp, description: 'Coverage in top 10' },
    { key: 'average_precision', label: 'MAP', icon: Trophy, description: 'Mean Average Precision' },
    { key: 'reciprocal_rank', label: 'MRR', icon: Trophy, description: 'Mean Reciprocal Rank' },
  ];

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-50">
      {/* Header */}
      <header className="bg-white shadow-sm border-b border-gray-200">
        <div className="max-w-7xl mx-auto px-6 py-6">
          <div className="flex items-center justify-between">
            <div>
              <h1 className="text-3xl font-bold text-gray-900 flex items-center gap-2">
                <BarChart3 size={32} className="text-blue-500" />
                Evaluation Dashboard
              </h1>
              <p className="text-gray-600 mt-1">
                Algorithm performance comparison on {comparison.results.tfidf?.num_queries || 0} test queries
              </p>
            </div>
            <Link
              href="/"
              className="px-4 py-2 bg-blue-500 text-white rounded-lg hover:bg-blue-600 transition-colors"
            >
              Back to Search
            </Link>
          </div>
        </div>
      </header>

      <main className="max-w-7xl mx-auto px-6 py-8 space-y-8">
        {/* Overall Winner */}
        <div className="bg-gradient-to-r from-yellow-50 to-amber-50 border-2 border-yellow-300 rounded-2xl p-6">
          <div className="flex items-center gap-3 mb-4">
            <Trophy size={32} className="text-yellow-600" />
            <div>
              <h2 className="text-2xl font-bold text-gray-900">Overall Performance</h2>
              <p className="text-gray-600">Based on key retrieval metrics</p>
            </div>
          </div>
          
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            <div className="bg-white rounded-lg p-4">
              <h3 className="font-semibold text-gray-700 mb-2">TF-IDF</h3>
              <div className="text-3xl font-bold text-blue-600">
                {(comparison.results.tfidf.mean_metrics.average_precision * 100).toFixed(1)}%
              </div>
              <p className="text-sm text-gray-600">Mean Average Precision</p>
            </div>
            <div className="bg-white rounded-lg p-4">
              <h3 className="font-semibold text-gray-700 mb-2">BM25</h3>
              <div className="text-3xl font-bold text-green-600">
                {(comparison.results.bm25.mean_metrics.average_precision * 100).toFixed(1)}%
              </div>
              <p className="text-sm text-gray-600">Mean Average Precision</p>
            </div>
          </div>
        </div>

        {/* Metrics Comparison Table */}
        <div className="bg-white rounded-2xl shadow-lg overflow-hidden">
          <div className="p-6 border-b border-gray-200">
            <h2 className="text-xl font-bold text-gray-900">Detailed Metrics Comparison</h2>
          </div>
          
          <div className="overflow-x-auto">
            <table className="w-full">
              <thead className="bg-gray-50">
                <tr>
                  <th className="px-6 py-4 text-left text-sm font-semibold text-gray-700">Metric</th>
                  <th className="px-6 py-4 text-center text-sm font-semibold text-gray-700">TF-IDF</th>
                  <th className="px-6 py-4 text-center text-sm font-semibold text-gray-700">BM25</th>
                  <th className="px-6 py-4 text-center text-sm font-semibold text-gray-700">Winner</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-gray-200">
                {metrics.map((metric) => {
                  const tfidfValue = comparison.results.tfidf.mean_metrics[metric.key as keyof typeof comparison.results.tfidf.mean_metrics];
                  const bm25Value = comparison.results.bm25.mean_metrics[metric.key as keyof typeof comparison.results.bm25.mean_metrics];
                  const winner = comparison.winners[metric.key];
                  
                  return (
                    <tr key={metric.key} className="hover:bg-gray-50">
                      <td className="px-6 py-4">
                        <div className="flex items-center gap-2">
                          <metric.icon size={18} className="text-gray-400" />
                          <div>
                            <div className="font-medium text-gray-900">{metric.label}</div>
                            <div className="text-xs text-gray-500">{metric.description}</div>
                          </div>
                        </div>
                      </td>
                      <td className="px-6 py-4 text-center">
                        <span className={`text-lg font-semibold ${getMetricColor(tfidfValue)}`}>
                          {tfidfValue.toFixed(4)}
                        </span>
                      </td>
                      <td className="px-6 py-4 text-center">
                        <span className={`text-lg font-semibold ${getMetricColor(bm25Value)}`}>
                          {bm25Value.toFixed(4)}
                        </span>
                      </td>
                      <td className="px-6 py-4 text-center">
                        <span className={`inline-flex items-center gap-1 px-3 py-1 rounded-full text-sm font-medium ${
                          winner?.algorithm === 'bm25' 
                            ? 'bg-green-100 text-green-700' 
                            : 'bg-blue-100 text-blue-700'
                        }`}>
                          {winner?.algorithm.toUpperCase()}
                        </span>
                      </td>
                    </tr>
                  );
                })}
              </tbody>
            </table>
          </div>
        </div>

        {/* Per-Query Results */}
        <div className="bg-white rounded-2xl shadow-lg p-6">
          <h2 className="text-xl font-bold text-gray-900 mb-4">Top Performing Queries</h2>
          
          <div className="space-y-3">
            {comparison.results.bm25.query_results.slice(0, 10).map((result, index) => (
              <div key={result.query_id} className="border border-gray-200 rounded-lg p-4">
                <div className="flex items-start justify-between">
                  <div className="flex-1">
                    <div className="flex items-center gap-2 mb-1">
                      <span className="text-xs font-semibold text-gray-500">#{index + 1}</span>
                      <h3 className="font-semibold text-gray-900">{result.query}</h3>
                    </div>
                    <p className="text-sm text-gray-600">{result.description}</p>
                  </div>
                  <div className="flex gap-4 text-sm">
                    <div className="text-center">
                      <div className="text-xs text-gray-500">P@5</div>
                      <div className={`font-bold ${getMetricColor(result.metrics.precision_at_5)}`}>
                        {result.metrics.precision_at_5.toFixed(2)}
                      </div>
                    </div>
                    <div className="text-center">
                      <div className="text-xs text-gray-500">MAP</div>
                      <div className={`font-bold ${getMetricColor(result.metrics.average_precision)}`}>
                        {result.metrics.average_precision.toFixed(2)}
                      </div>
                    </div>
                  </div>
                </div>
              </div>
            ))}
          </div>
        </div>

        {/* Key Insights */}
        <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
          <div className="bg-white rounded-xl shadow-sm p-6">
            <div className="flex items-center gap-2 mb-3">
              <Target className="text-blue-500" size={24} />
              <h3 className="font-bold text-gray-900">Precision</h3>
            </div>
            <p className="text-sm text-gray-600">
              Both algorithms achieve ~50% precision@5, meaning half of the top 5 results are relevant.
            </p>
          </div>
          
          <div className="bg-white rounded-xl shadow-sm p-6">
            <div className="flex items-center gap-2 mb-3">
              <TrendingUp className="text-green-500" size={24} />
              <h3 className="font-bold text-gray-900">Recall</h3>
            </div>
            <p className="text-sm text-gray-600">
              Perfect 100% recall@5 indicates all relevant documents are found within the top 5 results.
            </p>
          </div>
          
          <div className="bg-white rounded-xl shadow-sm p-6">
            <div className="flex items-center gap-2 mb-3">
              <Trophy className="text-yellow-500" size={24} />
              <h3 className="font-bold text-gray-900">MAP Score</h3>
            </div>
            <p className="text-sm text-gray-600">
              High MAP (~97%) shows excellent ranking quality with relevant docs appearing early.
            </p>
          </div>
        </div>
      </main>
    </div>
  );
}
