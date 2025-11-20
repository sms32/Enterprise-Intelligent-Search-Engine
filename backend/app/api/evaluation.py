"""
Evaluation API endpoints
"""

from fastapi import APIRouter, HTTPException
from typing import List, Optional
from pydantic import BaseModel

router = APIRouter()

# Global evaluator instance
evaluator = None

def set_evaluator(eval_instance):
    """Set the global evaluator instance"""
    global evaluator
    evaluator = eval_instance


class EvaluationResponse(BaseModel):
    """Evaluation results response"""
    algorithm: str
    num_queries: int
    mean_metrics: dict
    query_results: List[dict]


class ComparisonResponse(BaseModel):
    """Algorithm comparison response"""
    algorithms: List[str]
    results: dict
    winners: dict


@router.get("/evaluate/{algorithm}", response_model=EvaluationResponse)
async def evaluate_algorithm(algorithm: str):
    """
    Evaluate a specific ranking algorithm
    
    Args:
        algorithm: Ranking algorithm ('simple', 'tfidf', or 'bm25')
    
    Returns:
        Evaluation results with mean metrics and per-query results
    """
    if evaluator is None:
        raise HTTPException(status_code=500, detail="Evaluator not initialized")
    
    if algorithm not in ['simple', 'tfidf', 'bm25']:
        raise HTTPException(status_code=400, detail=f"Invalid algorithm: {algorithm}")
    
    try:
        results = evaluator.evaluate_all(algorithm)
        return results
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Evaluation failed: {str(e)}")


@router.get("/compare", response_model=ComparisonResponse)
async def compare_algorithms(algorithms: Optional[str] = None):
    """
    Compare multiple ranking algorithms
    
    Args:
        algorithms: Comma-separated list of algorithms (e.g., "tfidf,bm25")
                   Default: "tfidf,bm25"
    
    Returns:
        Comparison results with winner for each metric
    """
    if evaluator is None:
        raise HTTPException(status_code=500, detail="Evaluator not initialized")
    
    # Parse algorithms parameter
    if algorithms:
        algo_list = [a.strip() for a in algorithms.split(',')]
    else:
        algo_list = ['tfidf', 'bm25']
    
    # Validate algorithms
    valid_algos = ['simple', 'tfidf', 'bm25']
    for algo in algo_list:
        if algo not in valid_algos:
            raise HTTPException(status_code=400, detail=f"Invalid algorithm: {algo}")
    
    try:
        results = evaluator.compare_algorithms(algo_list)
        return results
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Comparison failed: {str(e)}")


@router.get("/test-queries")
async def get_test_queries():
    """
    Get all test queries with their relevant documents
    
    Returns:
        List of test queries
    """
    if evaluator is None:
        raise HTTPException(status_code=500, detail="Evaluator not initialized")
    
    return {
        'num_queries': len(evaluator.test_queries),
        'queries': evaluator.test_queries
    }
