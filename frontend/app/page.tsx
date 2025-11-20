'use client';

import { useState, useEffect } from 'react';
import SearchBar from '@/components/SearchBar';
import AlgorithmSelector from '@/components/AlgorithmSelector';
import SearchStats from '@/components/SearchStats';
import ResultCard from '@/components/ResultCard';
import FilterPanel from '@/components/FilterPanel';
import { searchDocuments, getFilterOptions } from '@/lib/api';
import { SearchResponse, Algorithm, FilterOptions, SearchFilters } from '@/lib/types';
import { Search } from 'lucide-react';
import Link from 'next/link';
import { BarChart3 } from 'lucide-react';


export default function Home() {
  const [results, setResults] = useState<SearchResponse | null>(null);
  const [algorithm, setAlgorithm] = useState<Algorithm>('bm25');
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [filterOptions, setFilterOptions] = useState<FilterOptions | null>(null);
  const [activeFilters, setActiveFilters] = useState<SearchFilters>({});

  // Load filter options on mount
  useEffect(() => {
    const loadFilters = async () => {
      try {
        const options = await getFilterOptions();
        setFilterOptions(options);
      } catch (err) {
        console.error('Failed to load filter options:', err);
      }
    };
    loadFilters();
  }, []);

  const handleSearch = async (query: string) => {
    setIsLoading(true);
    setError(null);

    try {
      const data = await searchDocuments(query, algorithm, 20, activeFilters);
      setResults(data);
    } catch (err) {
      setError('Failed to search. Make sure the backend is running on http://localhost:8000');
      console.error('Search error:', err);
    } finally {
      setIsLoading(false);
    }
  };

  // Re-search when filters change
  useEffect(() => {
    if (results) {
      handleSearch(results.query);
    }
  }, [activeFilters, algorithm]);

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-50">
      {/* Header */}
      <header className="bg-white shadow-sm border-b border-gray-200">
        <div className="max-w-7xl mx-auto px-6 py-6">
    <div className="flex items-center justify-between">
      <div>
        <h1 className="text-3xl font-bold text-gray-900">
          🔍 Enterprise Search Engine
        </h1>
        <p className="text-gray-600 mt-1">
          Powered by TF-IDF and BM25 ranking algorithms
        </p>
      </div>
      <Link
        href="/evaluation"
        className="px-4 py-2 bg-blue-500 text-white rounded-lg hover:bg-blue-600 transition-colors flex items-center gap-2"
      >
        <BarChart3 size={20} />
        View Evaluation
      </Link>
    </div>
  </div>
      </header>

      {/* Main Content */}
      <main className="max-w-7xl mx-auto px-6 py-8">
        <div className="grid grid-cols-1 lg:grid-cols-4 gap-6">
          {/* Left Sidebar - Filters */}
          <div className="lg:col-span-1">
            {filterOptions && (
              <FilterPanel
                filterOptions={filterOptions}
                activeFilters={activeFilters}
                onChange={setActiveFilters}
              />
            )}
          </div>

          {/* Main Content */}
          <div className="lg:col-span-3 space-y-6">
            {/* Search Section */}
            <div className="bg-white rounded-2xl shadow-lg p-8">
              <div className="space-y-6">
                {/* Algorithm Selector */}
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-3">
                    Ranking Algorithm
                  </label>
                  <AlgorithmSelector selected={algorithm} onChange={setAlgorithm} />
                </div>

                {/* Search Bar */}
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-3">
                    Search Query
                  </label>
                  <SearchBar onSearch={handleSearch} isLoading={isLoading} />
                </div>
              </div>
            </div>

            {/* Loading State */}
            {isLoading && (
              <div className="flex items-center justify-center py-12">
                <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-500"></div>
              </div>
            )}

            {/* Error State */}
            {error && (
              <div className="bg-red-50 border border-red-200 rounded-lg p-4 text-red-700">
                <p className="font-medium">Error</p>
                <p className="text-sm">{error}</p>
              </div>
            )}

            {/* Results */}
            {!isLoading && results && (
              <div className="space-y-6">
                {/* Stats */}
                <div className="bg-white rounded-lg shadow-sm p-4 border border-gray-200">
                  <SearchStats
                    total={results.total}
                    searchTime={results.search_time_ms}
                    query={results.query}
                  />
                </div>

                {/* Results List */}
                {results.results.length > 0 ? (
                  <div className="space-y-4">
                    {results.results.map((result, index) => (
  <ResultCard 
    key={result.doc_id} 
    result={result} 
    rank={index + 1}
    query={results.query}  // ← ADD THIS
  />
))}

                  </div>
                ) : (
                  <div className="bg-white rounded-lg shadow-sm p-12 text-center">
                    <Search size={48} className="mx-auto text-gray-400 mb-4" />
                    <h3 className="text-xl font-semibold text-gray-700 mb-2">
                      No results found
                    </h3>
                    <p className="text-gray-500">
                      Try different keywords, adjust filters, or change the algorithm
                    </p>
                  </div>
                )}
              </div>
            )}

            {/* Empty State */}
            {!isLoading && !results && !error && (
              <div className="bg-white rounded-lg shadow-sm p-12 text-center">
                <Search size={64} className="mx-auto text-blue-500 mb-4" />
                <h3 className="text-2xl font-semibold text-gray-700 mb-2">
                  Start searching
                </h3>
                <p className="text-gray-500 mb-6">
                  Enter a query to search through 18 enterprise documents
                </p>
                <div className="flex flex-wrap justify-center gap-2">
                  {['Q4 budget', 'marketing ROI', 'API authentication', 'HR policy'].map((suggestion) => (
                    <button
                      key={suggestion}
                      onClick={() => handleSearch(suggestion)}
                      className="px-4 py-2 bg-blue-50 text-blue-600 rounded-lg hover:bg-blue-100 transition-colors text-sm"
                    >
                      {suggestion}
                    </button>
                  ))}
                </div>
              </div>
            )}
          </div>
        </div>
      </main>
    </div>
  );
}
