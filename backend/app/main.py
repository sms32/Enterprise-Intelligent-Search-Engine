from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api import search, evaluation
from app.services.indexer import InvertedIndex
from app.services.document_processor import DocumentProcessor
from app.services.evaluator import Evaluator
import os

app = FastAPI(title="Enterprise Search Engine")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize search index and evaluator on startup
@app.on_event("startup")
async def startup_event():
    """Initialize search engine and evaluator"""
    print("Initializing search engine...")
    
    index = InvertedIndex()
    documents_dir = "data/documents"
    index_path = "data/indexes/main_index.pkl"
    
    # Check if index file exists
    if os.path.exists(index_path):
        print(f"Loading existing index from {index_path}")
        index.load(index_path)
    else:
        print(f"Building new index from {documents_dir}")
        
        # Create directories if they don't exist
        os.makedirs(documents_dir, exist_ok=True)
        os.makedirs("data/indexes", exist_ok=True)
        
        # Process all documents in the folder
        processor = DocumentProcessor()
        documents = []
        
        if os.path.exists(documents_dir):
            for filename in os.listdir(documents_dir):
                if filename.endswith('.txt'):
                    file_path = os.path.join(documents_dir, filename)
                    try:
                        doc = processor.process_file(file_path)
                        documents.append(doc)
                        print(f"Processed: {filename}")
                    except Exception as e:
                        print(f"Error processing {filename}: {e}")
        
        if documents:
            index.build_from_documents(documents)
            index.save(index_path)
        else:
            print("No documents found. Add .txt files to data/documents/")
    
    # Set the global index
    search.set_index(index)
    
    # Initialize evaluator
    test_queries_path = "data/test_queries.json"
    if os.path.exists(test_queries_path):
        print(f"Initializing evaluator with test queries from {test_queries_path}")
        eval_instance = Evaluator(index, test_queries_path)
        evaluation.set_evaluator(eval_instance)
        print(f"Evaluator ready with {len(eval_instance.test_queries)} test queries")
    else:
        print(f"Warning: Test queries file not found at {test_queries_path}")
        print("Evaluation endpoints will not be available")
    
    print("Search engine ready!")
    print(f"Stats: {index.get_stats()}")

# Include routers
app.include_router(search.router, prefix="/api", tags=["search"])
app.include_router(evaluation.router, prefix="/api/evaluation", tags=["evaluation"])

@app.get("/")
async def root():
    return {
        "message": "Enterprise Search Engine API",
        "docs": "/docs",
        "version": "1.0.0"
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
