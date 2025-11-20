import math
from typing import List, Dict, Tuple
from collections import defaultdict

class TFIDFRanker:
    """
    TF-IDF ranking implementation
    """
    
    def __init__(self, index_data: dict):
        """
        Initialize ranker with index data
        
        Args:
            index_data: Dictionary containing:
                - index: inverted index (term -> [(doc_id, tf)])
                - doc_lengths: document lengths
                - doc_count: total number of documents
        """
        self.index = index_data['index']
        self.doc_lengths = index_data['doc_lengths']
        self.doc_count = index_data['doc_count']
        
        # Pre-calculate IDF for all terms
        self.idf_cache: Dict[str, float] = {}
        self._calculate_idf()
    
    def _calculate_idf(self):
        """
        Pre-calculate IDF for all terms in index
        IDF(term) = log(N / df)
        where N = total documents, df = document frequency (docs containing term)
        """
        for term, postings in self.index.items():
            df = len(postings)  # Number of documents containing this term
            self.idf_cache[term] = math.log(self.doc_count / df)
    
    def calculate_tf(self, term_freq: int, doc_length: int) -> float:
        """
        Calculate normalized term frequency
        TF = (term_freq / doc_length)
        
        Args:
            term_freq: Raw count of term in document
            doc_length: Total terms in document
        
        Returns:
            Normalized TF score
        """
        if doc_length == 0:
            return 0.0
        return term_freq / doc_length
    
    def get_idf(self, term: str) -> float:
        """
        Get IDF score for a term
        
        Args:
            term: The term to get IDF for
        
        Returns:
            IDF score (0.0 if term not in index)
        """
        return self.idf_cache.get(term, 0.0)
    
    def rank(self, query_terms: List[str]) -> List[Tuple[str, float]]:
        """
        Rank documents using TF-IDF scoring
        
        Args:
            query_terms: List of preprocessed query terms
        
        Returns:
            List of (doc_id, score) tuples, sorted by score (descending)
        """
        # Accumulate scores for each document
        doc_scores: Dict[str, float] = defaultdict(float)
        
        for term in query_terms:
            if term not in self.index:
                continue
            
            # Get IDF for this term
            idf = self.get_idf(term)
            
            # Get all documents containing this term
            postings = self.index[term]
            
            for doc_id, term_freq in postings:
                # Calculate TF
                doc_length = self.doc_lengths.get(doc_id, 1)
                tf = self.calculate_tf(term_freq, doc_length)
                
                # Calculate TF-IDF score
                tfidf_score = tf * idf
                
                # Add to document's total score
                doc_scores[doc_id] += tfidf_score
        
        # Sort by score (descending)
        ranked_results = sorted(
            doc_scores.items(),
            key=lambda x: x[1],
            reverse=True
        )
        
        return ranked_results
    
    def get_term_stats(self, term: str) -> dict:
        """
        Get statistics for a specific term (useful for debugging)
        
        Args:
            term: The term to analyze
        
        Returns:
            Dictionary with term statistics
        """
        if term not in self.index:
            return {
                "term": term,
                "exists": False
            }
        
        postings = self.index[term]
        
        return {
            "term": term,
            "exists": True,
            "document_frequency": len(postings),
            "idf": self.get_idf(term),
            "appears_in": [doc_id for doc_id, _ in postings]
        }


class BM25Ranker:
    """
    BM25 ranking implementation (we'll implement this in Phase 3)
    """
    
    def __init__(self, index_data: dict, k1: float = 1.5, b: float = 0.75):
        """
        Initialize BM25 ranker
        
        Args:
            index_data: Dictionary containing index information
            k1: BM25 parameter controlling term frequency saturation (default: 1.5)
            b: BM25 parameter controlling document length normalization (default: 0.75)
        """
        self.index = index_data['index']
        self.doc_lengths = index_data['doc_lengths']
        self.doc_count = index_data['doc_count']
        self.avg_doc_length = index_data['avg_doc_length']
        
        # BM25 parameters
        self.k1 = k1
        self.b = b
        
        # Pre-calculate IDF
        self.idf_cache: Dict[str, float] = {}
        self._calculate_idf()
    
    def _calculate_idf(self):
        """
        Calculate IDF using BM25 formula
        IDF(term) = log((N - df + 0.5) / (df + 0.5) + 1)
        """
        for term, postings in self.index.items():
            df = len(postings)
            numerator = self.doc_count - df + 0.5
            denominator = df + 0.5
            self.idf_cache[term] = math.log(numerator / denominator + 1)
    
    def rank(self, query_terms: List[str]) -> List[Tuple[str, float]]:
        """
        Rank documents using BM25 scoring
        """
        doc_scores: Dict[str, float] = defaultdict(float)
        
        for term in query_terms:
            if term not in self.index:
                continue
            
            idf = self.idf_cache.get(term, 0.0)
            postings = self.index[term]
            
            for doc_id, term_freq in postings:
                doc_length = self.doc_lengths.get(doc_id, 1)
                
                # BM25 formula
                numerator = term_freq * (self.k1 + 1)
                denominator = term_freq + self.k1 * (
                    1 - self.b + self.b * (doc_length / self.avg_doc_length)
                )
                
                score = idf * (numerator / denominator)
                doc_scores[doc_id] += score
        
        return sorted(doc_scores.items(), key=lambda x: x[1], reverse=True)


# Test function
if __name__ == "__main__":
    # Sample test data
    test_index = {
        'index': {
            'budget': [('doc1', 3), ('doc2', 1)],
            'marketing': [('doc2', 5)],
            'report': [('doc1', 2), ('doc2', 1), ('doc3', 1)]
        },
        'doc_lengths': {'doc1': 100, 'doc2': 80, 'doc3': 120},
        'doc_count': 3,
        'avg_doc_length': 100
    }
    
    ranker = TFIDFRanker(test_index)
    
    # Test search
    results = ranker.rank(['budget', 'report'])
    print("TF-IDF Results:")
    for doc_id, score in results:
        print(f"  {doc_id}: {score:.4f}")
    
    # Test term stats
    print("\nTerm stats for 'marketing':")
    print(ranker.get_term_stats('marketing'))


# Add this to app/services/ranker.py

class SimpleRanker:
    """
    Simple term frequency ranking
    Used as one component of Rank Fusion
    """
    
    def __init__(self, index_data: dict):
        """Initialize with index data"""
        self.index = index_data['index']
        self.doc_lengths = index_data['doc_lengths']
    
    def rank(self, query_terms: list) -> list:
        """
        Rank documents by sum of term frequencies
        """
        from collections import defaultdict
        
        doc_scores = defaultdict(float)
        
        for term in query_terms:
            if term in self.index:
                for doc_id, term_freq in self.index[term]:
                    doc_scores[doc_id] += term_freq
        
        return sorted(doc_scores.items(), key=lambda x: x[1], reverse=True)
