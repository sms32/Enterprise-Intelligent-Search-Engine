"""
Rank Fusion: Combines Simple, TF-IDF, and BM25 rankings
"""

import math
from typing import List, Dict, Tuple
from collections import defaultdict


class RankFusion:
    """
    Reciprocal Rank Fusion (RRF)
    Combines rankings from multiple algorithms without score scaling issues
    
    Paper: "Reciprocal Rank Fusion outperforms Condorcet and individual Rank Learning Methods"
    """
    
    def __init__(self, index_data: dict):
        """
        Initialize fusion ranker with index data
        """
        self.index = index_data['index']
        self.doc_lengths = index_data['doc_lengths']
        self.doc_count = index_data['doc_count']
        
        # Import rankers
        from app.services.ranker import SimpleRanker, TFIDFRanker, BM25Ranker
        
        self.simple_ranker = SimpleRanker(index_data)
        self.tfidf_ranker = TFIDFRanker(index_data)
        self.bm25_ranker = BM25Ranker(index_data)
        
        self.k = 60  # RRF constant (standard value)
    
    def rank(self, query_terms: List[str]) -> List[Tuple[str, float]]:
        """
        Reciprocal Rank Fusion
        
        Algorithm:
        1. Get rankings from each algorithm separately
        2. Convert scores to rank positions (1st, 2nd, 3rd...)
        3. Combine using RRF formula: Score = Σ(1/(k + rank))
        4. Return sorted results
        
        Args:
            query_terms: Preprocessed query terms
        
        Returns:
            List of (doc_id, fused_score) tuples sorted by score
        """
        # Get rankings from each algorithm
        simple_results = self.simple_ranker.rank(query_terms)
        tfidf_results = self.tfidf_ranker.rank(query_terms)
        bm25_results = self.bm25_ranker.rank(query_terms)
        
        # Convert to rank dictionaries {doc_id: rank_position}
        simple_ranks = self._extract_ranks(simple_results)
        tfidf_ranks = self._extract_ranks(tfidf_results)
        bm25_ranks = self._extract_ranks(bm25_results)
        
        # Get all unique documents
        all_docs = set(simple_ranks.keys()) | set(tfidf_ranks.keys()) | set(bm25_ranks.keys())
        
        # Calculate RRF score for each document
        fused_scores = {}
        for doc_id in all_docs:
            score = 0.0
            
            # Add RRF score from each algorithm
            if doc_id in simple_ranks:
                score += 1.0 / (self.k + simple_ranks[doc_id])
            
            if doc_id in tfidf_ranks:
                score += 1.0 / (self.k + tfidf_ranks[doc_id])
            
            if doc_id in bm25_ranks:
                score += 1.0 / (self.k + bm25_ranks[doc_id])
            
            fused_scores[doc_id] = score
        
        # Sort by fused score (descending)
        ranked_results = sorted(
            fused_scores.items(),
            key=lambda x: x[1],
            reverse=True
        )
        
        return ranked_results
    
    def _extract_ranks(self, results: List[Tuple[str, float]]) -> Dict[str, int]:
        """
        Convert ranking results to rank positions
        
        Args:
            results: List of (doc_id, score) from ranker
        
        Returns:
            Dictionary {doc_id: rank_position} (1-indexed)
        """
        return {doc_id: i + 1 for i, (doc_id, _) in enumerate(results)}
    
    def get_algorithm_info(self) -> Dict:
        """Get information about the fusion algorithm"""
        return {
            'name': 'Rank Fusion (RRF)',
            'description': 'Reciprocal Rank Fusion combines Simple, TF-IDF, and BM25 rankings',
            'components': ['Simple', 'TF-IDF', 'BM25'],
            'k_parameter': self.k,
            'formula': '1/(k + rank)',
            'citation': 'Cormack et al., 2009'
        }


# For simple algorithm compatibility
class SimpleRanker:
    """Simple term frequency ranker"""
    
    def __init__(self, index_data: dict):
        self.index = index_data['index']
        self.doc_lengths = index_data['doc_lengths']
    
    def rank(self, query_terms: List[str]) -> List[Tuple[str, float]]:
        """Simple term frequency ranking"""
        from collections import defaultdict
        
        doc_scores = defaultdict(float)
        
        for term in query_terms:
            if term in self.index:
                for doc_id, term_freq in self.index[term]:
                    doc_scores[doc_id] += term_freq
        
        return sorted(doc_scores.items(), key=lambda x: x[1], reverse=True)
