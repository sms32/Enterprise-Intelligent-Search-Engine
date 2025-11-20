"""
Evaluation service for calculating IR metrics
"""

import json
from typing import List, Dict, Tuple
from collections import defaultdict
from app.services.indexer import InvertedIndex


class Evaluator:
    """
    Calculate Information Retrieval evaluation metrics
    """
    
    def __init__(self, index: InvertedIndex, test_queries_path: str):
        """
        Initialize evaluator with index and test queries
        
        Args:
            index: InvertedIndex instance
            test_queries_path: Path to test_queries.json
        """
        self.index = index
        self.test_queries = self._load_test_queries(test_queries_path)
    
    def _load_test_queries(self, path: str) -> List[Dict]:
        """Load test queries from JSON file"""
        try:
            with open(path, 'r', encoding='utf-8') as f:
                data = json.load(f)
                return data.get('queries', [])
        except FileNotFoundError:
            print(f"Warning: Test queries file not found at {path}")
            return []
    
    def precision_at_k(self, retrieved: List[str], relevant: List[str], k: int) -> float:
        """
        Calculate Precision@K
        
        Precision@K = (Relevant documents in top K) / K
        
        Args:
            retrieved: List of retrieved document IDs (ranked)
            relevant: List of relevant document IDs
            k: Number of top documents to consider
        
        Returns:
            Precision@K score (0.0 to 1.0)
        """
        if k == 0:
            return 0.0
        
        top_k = retrieved[:k]
        relevant_set = set(relevant)
        relevant_retrieved = sum(1 for doc_id in top_k if doc_id in relevant_set)
        
        return relevant_retrieved / k
    
    def recall_at_k(self, retrieved: List[str], relevant: List[str], k: int) -> float:
        """
        Calculate Recall@K
        
        Recall@K = (Relevant documents in top K) / Total relevant documents
        
        Args:
            retrieved: List of retrieved document IDs (ranked)
            relevant: List of relevant document IDs
            k: Number of top documents to consider
        
        Returns:
            Recall@K score (0.0 to 1.0)
        """
        if len(relevant) == 0:
            return 0.0
        
        top_k = retrieved[:k]
        relevant_set = set(relevant)
        relevant_retrieved = sum(1 for doc_id in top_k if doc_id in relevant_set)
        
        return relevant_retrieved / len(relevant)
    
    def f1_score_at_k(self, retrieved: List[str], relevant: List[str], k: int) -> float:
        """
        Calculate F1-Score@K
        
        F1 = 2 * (Precision * Recall) / (Precision + Recall)
        
        Args:
            retrieved: List of retrieved document IDs (ranked)
            relevant: List of relevant document IDs
            k: Number of top documents to consider
        
        Returns:
            F1-Score@K (0.0 to 1.0)
        """
        precision = self.precision_at_k(retrieved, relevant, k)
        recall = self.recall_at_k(retrieved, relevant, k)
        
        if precision + recall == 0:
            return 0.0
        
        return 2 * (precision * recall) / (precision + recall)
    
    def average_precision(self, retrieved: List[str], relevant: List[str]) -> float:
        """
        Calculate Average Precision (AP)
        
        AP = (Sum of P@k for each relevant doc) / Total relevant docs
        
        Args:
            retrieved: List of retrieved document IDs (ranked)
            relevant: List of relevant document IDs
        
        Returns:
            Average Precision score (0.0 to 1.0)
        """
        if len(relevant) == 0:
            return 0.0
        
        relevant_set = set(relevant)
        score = 0.0
        num_relevant_found = 0
        
        for i, doc_id in enumerate(retrieved):
            if doc_id in relevant_set:
                num_relevant_found += 1
                precision_at_i = num_relevant_found / (i + 1)
                score += precision_at_i
        
        return score / len(relevant)
    
    def reciprocal_rank(self, retrieved: List[str], relevant: List[str]) -> float:
        """
        Calculate Reciprocal Rank (RR)
        
        RR = 1 / rank of first relevant document
        
        Args:
            retrieved: List of retrieved document IDs (ranked)
            relevant: List of relevant document IDs
        
        Returns:
            Reciprocal Rank (0.0 to 1.0)
        """
        relevant_set = set(relevant)
        
        for i, doc_id in enumerate(retrieved):
            if doc_id in relevant_set:
                return 1.0 / (i + 1)
        
        return 0.0
    
    def evaluate_query(self, query: str, relevant_docs: List[str], algorithm: str = 'bm25') -> Dict:
        """
        Evaluate a single query
        
        Args:
            query: Search query
            relevant_docs: List of relevant document IDs
            algorithm: Ranking algorithm to use
        
        Returns:
            Dictionary with all metrics
        """
        # Get search results
        results = self.index.search(query, algorithm=algorithm)
        retrieved_docs = [doc_id for doc_id, _ in results]
        
        # Calculate metrics at different K values
        metrics = {
            'precision_at_5': self.precision_at_k(retrieved_docs, relevant_docs, 5),
            'precision_at_10': self.precision_at_k(retrieved_docs, relevant_docs, 10),
            'recall_at_5': self.recall_at_k(retrieved_docs, relevant_docs, 5),
            'recall_at_10': self.recall_at_k(retrieved_docs, relevant_docs, 10),
            'f1_at_5': self.f1_score_at_k(retrieved_docs, relevant_docs, 5),
            'f1_at_10': self.f1_score_at_k(retrieved_docs, relevant_docs, 10),
            'average_precision': self.average_precision(retrieved_docs, relevant_docs),
            'reciprocal_rank': self.reciprocal_rank(retrieved_docs, relevant_docs),
            'num_retrieved': len(retrieved_docs),
            'num_relevant': len(relevant_docs)
        }
        
        return metrics
    
    def evaluate_all(self, algorithm: str = 'bm25') -> Dict:
        """
        Evaluate all test queries
        
        Args:
            algorithm: Ranking algorithm to use
        
        Returns:
            Dictionary with aggregated metrics and per-query results
        """
        if not self.test_queries:
            return {
                'error': 'No test queries available',
                'mean_metrics': {},
                'query_results': []
            }
        
        all_metrics = defaultdict(list)
        query_results = []
        
        for test_query in self.test_queries:
            query_id = test_query['id']
            query = test_query['query']
            relevant_docs = test_query['relevant_docs']
            description = test_query.get('description', '')
            
            # Evaluate this query
            metrics = self.evaluate_query(query, relevant_docs, algorithm)
            
            # Store results
            query_result = {
                'query_id': query_id,
                'query': query,
                'description': description,
                'metrics': metrics
            }
            query_results.append(query_result)
            
            # Accumulate for mean calculation
            for metric_name, value in metrics.items():
                if isinstance(value, (int, float)):
                    all_metrics[metric_name].append(value)
        
        # Calculate mean metrics
        mean_metrics = {
            metric_name: sum(values) / len(values) if values else 0.0
            for metric_name, values in all_metrics.items()
        }
        
        return {
            'algorithm': algorithm,
            'num_queries': len(self.test_queries),
            'mean_metrics': mean_metrics,
            'query_results': query_results
        }
    
    def compare_algorithms(self, algorithms: List[str] = None) -> Dict:
        """
        Compare multiple ranking algorithms
        
        Args:
            algorithms: List of algorithms to compare (default: ['tfidf', 'bm25'])
        
        Returns:
            Dictionary with comparison results
        """
        if algorithms is None:
            algorithms = ['tfidf', 'bm25']
        
        comparison = {
            'algorithms': algorithms,
            'results': {}
        }
        
        for algorithm in algorithms:
            comparison['results'][algorithm] = self.evaluate_all(algorithm)
        
        # Determine winner for each metric
        comparison['winners'] = self._determine_winners(comparison['results'])
        
        return comparison
    
    def _determine_winners(self, results: Dict) -> Dict:
        """
        Determine which algorithm wins for each metric
        
        Args:
            results: Results from compare_algorithms
        
        Returns:
            Dictionary with winner for each metric
        """
        winners = {}
        
        # Get all metric names
        first_algo = list(results.keys())[0]
        metric_names = results[first_algo]['mean_metrics'].keys()
        
        for metric_name in metric_names:
            best_algo = None
            best_value = -1
            
            for algo, algo_results in results.items():
                value = algo_results['mean_metrics'].get(metric_name, 0)
                if value > best_value:
                    best_value = value
                    best_algo = algo
            
            winners[metric_name] = {
                'algorithm': best_algo,
                'value': best_value
            }
        
        return winners


# Test function
if __name__ == "__main__":
    from app.services.indexer import InvertedIndex
    from app.services.document_processor import DocumentProcessor
    import os
    
    # Build a simple index for testing
    index = InvertedIndex()
    
    # This is just for testing the evaluator logic
    print("Evaluator module loaded successfully")
    print("To use: evaluator = Evaluator(index, 'data/test_queries.json')")
