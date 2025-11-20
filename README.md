# Enterprise Intelligent Search Engine

A modern, production-grade enterprise search engine leveraging state-of-the-art IR techniques—including TF-IDF, BM25, and Rank Fusion—implemented with Python (FastAPI) and a Next.js/TypeScript frontend. Supports intelligent ranking, rapid retrieval, dynamic filtering, and beautiful document viewing.

## FEATURES
- Fast full-text and metadata-aware search over enterprise documents
- Four ranking algorithms: Simple, TF-IDF, BM25, and (hybrid) Rank Fusion
- Tokenization, stemming, and inverted index for efficient retrieval
- Multi-facet filtering by department, document type, author, date range
- Query highlighting and snippet generation for precise document previews
- "View Full Document" modal with advanced formatting and download/copy support
- Comprehensive evaluation: precision@k, recall@k, MAP, MRR, and comparison dashboard
- Beautiful, responsive Next.js frontend with UX/UI best practices

```bash
## PROJECT STRUCTURE

enterprise-search/
├── backend/
│   ├── app/
│   │   ├── api/                   # FastAPI endpoints (search, evaluation)
│   │   ├── models/                # Data schemas and models
│   │   ├── services/              # Ranking, indexing, fusion, processing logic
│   ├── data/
│   │   ├── documents/             # Input documents (plain text)
│   │   ├── test_queries.json      # Query set for evaluation
│   │   └── indexes/               # Serialized indexes (Pickle)
│   ├── main.py                    # FastAPI Entry point
│   └── requirements.txt           # Python dependencies
├── frontend/
│   ├── app/                       # Next.js (App Router) pages/components
│   ├── lib/                       # API/integration TypeScript helpers
│   ├── public/                    # Static assets
│   ├── tailwind.config.js         # Tailwind styling config
│   ├── globals.css                # Custom CSS and Tailwind layers
│   └── package.json               # Frontend dependencies

```

## SETUP INSTRUCTIONS

 1. Clone the repository
```bash
git https://github.com/sms32/Enterprise-Intelligent-Search-Engine.git
cd Enterprise-Intelligent-Search-Engine
```
 2. (Optional) Create a virtual environment
```bash
python -m venv venv
source venv/bin/activate
# On Windows: venv\Scripts\activate
```
 3. Install dependencies
```bash
pip install -r requirements.txt
```
 4. Run the FastApi Server
```bash
python -m uvicorn app.main:app --reload
```
5. Frontend Setup
```bash
npm install
npm run dev
```
## NOTES
- Uses reciprocal rank fusion to combine multiple IR scoring models for robust default ranking
- Supports document upload and automated metadata extraction (department, type, author, date)
- All ranking and evaluation logic in pure Python (no Elastic/Solr dependencies)
- Responsive UI, optimized for desktop and tablets
- Evaluation dashboard with algorithm comparison and metrics

## LICENSE

This project is open-source and free to use for personal, academic, or non-commercial purposes.

