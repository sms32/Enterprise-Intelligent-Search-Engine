import json
import pickle
from collections import defaultdict
from typing import List, Dict, Set, Tuple, Optional
from datetime import datetime
from app.models.document import Document, SearchFilters
from app.services.tokenizer import Tokenizer
from app.services.snippet_generator import SnippetGenerator
from app.services.ranker import TFIDFRanker, BM25Ranker


class InvertedIndex:
    """
    Inverted index with TF-IDF, BM25 ranking, and filtering support
    """
    
    def __init__(self):
        self.index: Dict[str, List[Tuple[str, int]]] = defaultdict(list)
        self.documents: Dict[str, Document] = {}
        self.doc_lengths: Dict[str, int] = {}
        self.tokenizer = Tokenizer()
        self.snippet_generator = SnippetGenerator()
        
        # Ranking algorithms
        self.tfidf_ranker: TFIDFRanker = None
        self.bm25_ranker: BM25Ranker = None
        
    def add_document(self, document: Document):
        """Add a document to the index"""
        # Store document
        self.documents[document.id] = document
        
        # Tokenize and preprocess content
        tokens = self.tokenizer.preprocess(document.content)
        
        # Store document length
        self.doc_lengths[document.id] = len(tokens)
        
        # Build term frequency map for this document
        term_freq: Dict[str, int] = defaultdict(int)
        for token in tokens:
            term_freq[token] += 1
        
        # Add to inverted index
        for term, freq in term_freq.items():
            self.index[term].append((document.id, freq))
    
    def build_from_documents(self, documents: List[Document]):
        """Build index from a list of documents"""
        print(f"Building index from {len(documents)} documents...")
        
        for doc in documents:
            self.add_document(doc)
        
        # Initialize rankers after building index
        self._initialize_rankers()
        
        print(f"Index built with {len(self.index)} unique terms")
    
    def _initialize_rankers(self):
        """Initialize ranking algorithms"""
        index_data = {
            'index': dict(self.index),
            'doc_lengths': self.doc_lengths,
            'doc_count': len(self.documents),
            'avg_doc_length': sum(self.doc_lengths.values()) / len(self.doc_lengths) if self.doc_lengths else 0
        }
        
        self.tfidf_ranker = TFIDFRanker(index_data)
        self.bm25_ranker = BM25Ranker(index_data)
    
    def search(
        self, 
        query: str, 
        algorithm: str = 'tfidf',
        filters: Optional[SearchFilters] = None
    ) -> List[Tuple[str, float]]:
        """
        Search using specified ranking algorithm with optional filters
        
        Args:
            query: Search query string
            algorithm: Ranking algorithm ('simple', 'tfidf', or 'bm25')
            filters: Optional filters to apply
        
        Returns:
            List of (doc_id, score) tuples sorted by relevance
        """
        # Tokenize query
        query_terms = self.tokenizer.preprocess(query)
        
        if not query_terms:
            return []
        
        # Get initial results from ranking algorithm
        if algorithm == 'tfidf':
            if self.tfidf_ranker is None:
                self._initialize_rankers()
            results = self.tfidf_ranker.rank(query_terms)
        elif algorithm == 'bm25':
            if self.bm25_ranker is None:
                self._initialize_rankers()
            results = self.bm25_ranker.rank(query_terms)
        else:  # Simple algorithm
            results = self._simple_search(query_terms)
        
        # Apply filters if provided
        if filters:
            results = self._apply_filters(results, filters)
        
        return results
    
    def _simple_search(self, query_terms: List[str]) -> List[Tuple[str, float]]:
        """
        Simple search: sum of term frequencies (original implementation)
        """
        doc_scores: Dict[str, float] = defaultdict(float)
        
        for term in query_terms:
            if term in self.index:
                for doc_id, term_freq in self.index[term]:
                    doc_scores[doc_id] += term_freq
        
        return sorted(doc_scores.items(), key=lambda x: x[1], reverse=True)
    
    def _apply_filters(
        self, 
        results: List[Tuple[str, float]], 
        filters: SearchFilters
    ) -> List[Tuple[str, float]]:
        """
        Apply metadata filters to search results
        
        Args:
            results: List of (doc_id, score) tuples
            filters: Filter criteria
        
        Returns:
            Filtered list of (doc_id, score) tuples
        """
        filtered_results = []
        
        for doc_id, score in results:
            doc = self.get_document(doc_id)
            if not doc or not doc.metadata:
                continue
            
            # Apply department filter
            if filters.departments:
                doc_dept = doc.metadata.get('department', '').lower()
                if not any(dept.lower() == doc_dept for dept in filters.departments):
                    continue
            
            # Apply document type filter
            if filters.document_types:
                doc_type = doc.metadata.get('document_type', '').lower()
                if not any(dtype.lower() == doc_type for dtype in filters.document_types):
                    continue
            
            # Apply author filter
            if filters.authors:
                doc_author = doc.metadata.get('author', '')
                if not doc_author or not any(author.lower() in doc_author.lower() for author in filters.authors):
                    continue
            
            # Apply date range filter
            doc_date_str = doc.metadata.get('document_date')
            if doc_date_str:
                try:
                    doc_date = datetime.fromisoformat(doc_date_str).date()
                    
                    if filters.date_from:
                        date_from = datetime.fromisoformat(filters.date_from).date()
                        if doc_date < date_from:
                            continue
                    
                    if filters.date_to:
                        date_to = datetime.fromisoformat(filters.date_to).date()
                        if doc_date > date_to:
                            continue
                except (ValueError, TypeError):
                    pass
            
            # Document passed all filters
            filtered_results.append((doc_id, score))
        
        return filtered_results
    
    def get_document(self, doc_id: str) -> Document:
        """Retrieve document by ID"""
        return self.documents.get(doc_id)
    
    def get_snippet(self, doc_id: str, query: str, max_length: int = 200) -> str:
        """
        Generate a highlighted snippet from document
        
        Args:
            doc_id: Document ID
            query: Search query
            max_length: Maximum snippet length
        
        Returns:
            Snippet with highlighted query terms
        """
        doc = self.get_document(doc_id)
        if not doc:
            return ""
        
        # Use snippet generator to create highlighted snippet
        return self.snippet_generator.generate_snippet(
            doc.content, 
            query, 
            max_length=max_length
        )
    
    def get_filter_options(self) -> dict:
        """
        Get available filter options from all documents
        
        Returns:
            Dictionary with available departments, types, authors
        """
        departments = set()
        document_types = set()
        authors = set()
        dates = []
        
        for doc in self.documents.values():
            if doc.metadata:
                if dept := doc.metadata.get('department'):
                    departments.add(dept)
                
                if dtype := doc.metadata.get('document_type'):
                    document_types.add(dtype)
                
                if author := doc.metadata.get('author'):
                    authors.add(author)
                
                if date_str := doc.metadata.get('document_date'):
                    dates.append(date_str)
        
        return {
            'departments': sorted(list(departments)),
            'document_types': sorted(list(document_types)),
            'authors': sorted(list(authors)),
            'date_range': {
                'min': min(dates) if dates else None,
                'max': max(dates) if dates else None
            }
        }
    
    def save(self, index_path: str):
        """Save index to disk"""
        data = {
            'index': dict(self.index),
            'documents': {doc_id: doc.dict() for doc_id, doc in self.documents.items()},
            'doc_lengths': self.doc_lengths
        }
        
        with open(index_path, 'wb') as f:
            pickle.dump(data, f)
        
        print(f"Index saved to {index_path}")
    
    def load(self, index_path: str):
        """Load index from disk"""
        with open(index_path, 'rb') as f:
            data = pickle.load(f)
        
        self.index = defaultdict(list, data['index'])
        self.documents = {
            doc_id: Document(**doc_dict) 
            for doc_id, doc_dict in data['documents'].items()
        }
        self.doc_lengths = data['doc_lengths']
        
        # Initialize rankers after loading
        self._initialize_rankers()
        
        print(f"Index loaded from {index_path}")
        print(f"Loaded {len(self.documents)} documents, {len(self.index)} terms")
    
    def get_stats(self) -> dict:
        """Get index statistics"""
        return {
            "total_documents": len(self.documents),
            "total_terms": len(self.index),
            "avg_doc_length": sum(self.doc_lengths.values()) / len(self.doc_lengths) if self.doc_lengths else 0
        }
