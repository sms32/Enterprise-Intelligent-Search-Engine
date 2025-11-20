"""
Search API endpoints
"""

from typing import List, Optional  # ← MAKE SURE THIS IS HERE!
from fastapi import APIRouter, HTTPException, Query as FastAPIQuery
from app.models.document import SearchRequest, SearchResponse, SearchResult
from app.services.indexer import InvertedIndex
import time

router = APIRouter()

# Global index instance
search_index: InvertedIndex = None

def set_index(index: InvertedIndex):
    """Set the global search index"""
    global search_index
    search_index = index

@router.post("/search", response_model=SearchResponse)
async def search(request: SearchRequest):
    """
    Search endpoint with algorithm selection and filters
    """
    if search_index is None:
        raise HTTPException(status_code=500, detail="Search index not initialized")
    
    # Measure search time
    start_time = time.time()
    
    # Perform search with specified algorithm and filters
    results = search_index.search(
        request.query, 
        algorithm=request.algorithm,
        filters=request.filters
    )
    
    # Limit results
    results = results[:request.limit]
    
    # Build response
    search_results = []
    for doc_id, score in results:
        doc = search_index.get_document(doc_id)
        if doc:
            snippet = search_index.get_snippet(doc_id, request.query)
            
            search_results.append(SearchResult(
                doc_id=doc_id,
                title=doc.title,
                snippet=snippet,
                score=round(score, 4),
                metadata=doc.metadata
            ))
    
    search_time_ms = (time.time() - start_time) * 1000
    
    return SearchResponse(
        results=search_results,
        total=len(results),
        query=request.query,
        algorithm=request.algorithm,
        search_time_ms=round(search_time_ms, 2),
        filters_applied=request.filters
    )

@router.get("/stats")
async def get_stats():
    """Get index statistics"""
    if search_index is None:
        raise HTTPException(status_code=500, detail="Search index not initialized")
    
    return search_index.get_stats()

@router.get("/filters")
async def get_filter_options():
    """
    Get available filter options
    """
    if search_index is None:
        raise HTTPException(status_code=500, detail="Search index not initialized")
    
    return search_index.get_filter_options()

@router.get("/document/{doc_id}")
async def get_document(doc_id: str, highlight: Optional[str] = None):  # ← Now Optional works!
    """
    Get a specific document with optional query highlighting
    
    Args:
        doc_id: Document ID
        highlight: Optional query to highlight in content
    """
    if search_index is None:
        raise HTTPException(status_code=500, detail="Search index not initialized")
    
    doc = search_index.get_document(doc_id)
    
    if not doc:
        raise HTTPException(status_code=404, detail="Document not found")
    
    response = {
        "doc_id": doc.id,
        "title": doc.title,
        "content": doc.content,
        "file_type": doc.file_type,
        "metadata": doc.metadata
    }
    
    # If highlight query provided, add highlighted snippet
    if highlight:
        response["content"] = search_index.snippet_generator.generate_snippet(
            doc.content, 
            highlight, 
            max_length=999999  # Get entire document
        )
    
    return response
