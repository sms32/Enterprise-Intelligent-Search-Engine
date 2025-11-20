from pydantic import BaseModel, Field
from typing import Optional, List, Literal
from datetime import datetime

class Document(BaseModel):
    """Document model"""
    id: str
    title: str
    content: str
    file_type: str  # txt, pdf, docx
    created_at: datetime = Field(default_factory=datetime.now)
    metadata: Optional[dict] = None

class SearchFilters(BaseModel):
    """Search filter options"""
    departments: Optional[List[str]] = None
    document_types: Optional[List[str]] = None
    authors: Optional[List[str]] = None
    date_from: Optional[str] = None  # ISO format: YYYY-MM-DD
    date_to: Optional[str] = None

class SearchRequest(BaseModel):
    """Search query model"""
    query: str
    limit: int = 20
    algorithm: Literal['simple', 'tfidf', 'bm25', 'fusion'] = 'fusion'  # Updated: fusion is default!
    filters: Optional[SearchFilters] = None

    
class SearchResult(BaseModel):
    """Single search result"""
    doc_id: str
    title: str
    snippet: str
    score: float
    metadata: Optional[dict] = None
    
class SearchResponse(BaseModel):
    """Search response"""
    results: List[SearchResult]
    total: int
    query: str
    algorithm: str
    search_time_ms: float
    filters_applied: Optional[SearchFilters] = None  # NEW: Show applied filters
