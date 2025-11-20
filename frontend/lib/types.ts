export interface SearchResult {
  doc_id: string;
  title: string;
  snippet: string;
  score: number;
  metadata?: {
    file_path?: string;
    file_size?: number;
    created_at?: string;
    department?: string;
    document_type?: string;
    author?: string;
    document_date?: string;
  };
}

export interface SearchFilters {
  departments?: string[];
  document_types?: string[];
  authors?: string[];
  date_from?: string;
  date_to?: string;
}

export interface SearchResponse {
  results: SearchResult[];
  total: number;
  query: string;
  algorithm: string;
  search_time_ms: number;
  filters_applied?: SearchFilters;
}

export interface FilterOptions {
  departments: string[];
  document_types: string[];
  authors: string[];
  date_range: {
    min: string | null;
    max: string | null;
  };
}

export type Algorithm = 'simple' | 'tfidf' | 'bm25' | 'fusion';


// Evaluation types
export interface QueryMetrics {
  precision_at_5: number;
  precision_at_10: number;
  recall_at_5: number;
  recall_at_10: number;
  f1_at_5: number;
  f1_at_10: number;
  average_precision: number;
  reciprocal_rank: number;
  num_retrieved: number;
  num_relevant: number;
}

export interface QueryResult {
  query_id: string;
  query: string;
  description: string;
  metrics: QueryMetrics;
}

export interface EvaluationResponse {
  algorithm: string;
  num_queries: number;
  mean_metrics: QueryMetrics;
  query_results: QueryResult[];
}

export interface ComparisonResponse {
  algorithms: string[];
  results: {
    [algorithm: string]: EvaluationResponse;
  };
  winners: {
    [metric: string]: {
      algorithm: string;
      value: number;
    };
  };
}
