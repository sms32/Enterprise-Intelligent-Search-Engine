import { SearchResponse, Algorithm, FilterOptions, SearchFilters, EvaluationResponse, ComparisonResponse } from './types';

const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';

export async function searchDocuments(
  query: string,
  algorithm: Algorithm = 'bm25',
  limit: number = 20,
  filters?: SearchFilters
): Promise<SearchResponse> {
  const response = await fetch(`${API_BASE_URL}/api/search`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify({
      query,
      algorithm,
      limit,
      filters,
    }),
  });

  if (!response.ok) {
    throw new Error('Search request failed');
  }

  return response.json();
}

export async function getStats() {
  const response = await fetch(`${API_BASE_URL}/api/stats`);
  
  if (!response.ok) {
    throw new Error('Stats request failed');
  }

  return response.json();
}

export async function getFilterOptions(): Promise<FilterOptions> {
  const response = await fetch(`${API_BASE_URL}/api/filters`);
  
  if (!response.ok) {
    throw new Error('Filter options request failed');
  }

  return response.json();
}

// Evaluation API calls
export async function evaluateAlgorithm(algorithm: Algorithm): Promise<EvaluationResponse> {
  const response = await fetch(`${API_BASE_URL}/api/evaluation/evaluate/${algorithm}`);
  
  if (!response.ok) {
    throw new Error('Evaluation request failed');
  }

  return response.json();
}

export async function compareAlgorithms(algorithms?: string[]): Promise<ComparisonResponse> {
  const algorithmParam = algorithms ? algorithms.join(',') : 'tfidf,bm25';
  const response = await fetch(`${API_BASE_URL}/api/evaluation/compare?algorithms=${algorithmParam}`);
  
  if (!response.ok) {
    throw new Error('Comparison request failed');
  }

  return response.json();
}
