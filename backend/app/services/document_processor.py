import os
import re
from typing import Optional, Dict
from datetime import datetime
from app.models.document import Document

class DocumentProcessor:
    """Handles document extraction and processing with metadata"""
    
    def __init__(self):
        self.supported_types = ['txt']  # Start with TXT only
    
    def process_file(self, file_path: str, title: Optional[str] = None) -> Document:
        """
        Process a file and return a Document object with extracted metadata
        """
        # Get file extension
        file_extension = os.path.splitext(file_path)[1].lower().replace('.', '')
        
        if file_extension not in self.supported_types:
            raise ValueError(f"Unsupported file type: {file_extension}")
        
        # Extract text based on file type
        if file_extension == 'txt':
            content = self._read_txt(file_path)
        else:
            raise ValueError(f"No handler for file type: {file_extension}")
        
        # Generate document ID from filename
        doc_id = os.path.splitext(os.path.basename(file_path))[0]
        
        # Use filename as title if not provided
        if not title:
            title = os.path.splitext(os.path.basename(file_path))[0]
        
        # Extract enhanced metadata
        metadata = self._extract_metadata(file_path, content, doc_id)
        
        return Document(
            id=doc_id,
            title=title,
            content=content,
            file_type=file_extension,
            metadata=metadata
        )
    
    def _read_txt(self, file_path: str) -> str:
        """Read text file with encoding handling"""
        encodings = ['utf-8', 'latin-1', 'cp1252']
        
        for encoding in encodings:
            try:
                with open(file_path, 'r', encoding=encoding) as f:
                    return f.read()
            except UnicodeDecodeError:
                continue
        
        raise ValueError(f"Could not read file with any encoding: {file_path}")
    
    def _extract_metadata(self, file_path: str, content: str, doc_id: str) -> Dict:
        """
        Extract comprehensive metadata from file and content
        """
        file_stats = os.stat(file_path)
        
        # Basic file metadata
        metadata = {
            "file_path": file_path,
            "file_size": file_stats.st_size,
            "created_at": datetime.fromtimestamp(file_stats.st_ctime).isoformat()
        }
        
        # Extract department from filename or content
        metadata["department"] = self._extract_department(doc_id, content)
        
        # Extract document type from filename or content
        metadata["document_type"] = self._extract_document_type(doc_id, content)
        
        # Extract author from content
        metadata["author"] = self._extract_author(content)
        
        # Extract date from content
        metadata["document_date"] = self._extract_document_date(content)
        
        return metadata
    
    def _extract_department(self, doc_id: str, content: str) -> str:
        """
        Extract department from document ID or content
        """
        doc_id_lower = doc_id.lower()
        content_lower = content.lower()
        
        # Department mapping
        departments = {
            'finance': ['finance', 'financial', 'budget'],
            'marketing': ['marketing', 'campaign'],
            'engineering': ['engineering', 'technical', 'api', 'system'],
            'hr': ['hr', 'human resources', 'policy', 'employee'],
            'legal': ['legal', 'contract', 'agreement'],
            'operations': ['operations', 'procedure', 'process']
        }
        
        # Check filename first
        for dept, keywords in departments.items():
            if any(keyword in doc_id_lower for keyword in keywords):
                return dept.capitalize()
        
        # Check content (first 500 chars)
        content_sample = content_lower[:500]
        for dept, keywords in departments.items():
            # Check if department is explicitly mentioned
            if f"{dept} department" in content_sample:
                return dept.capitalize()
            
            # Count keyword occurrences
            score = sum(1 for keyword in keywords if keyword in content_sample)
            if score >= 2:  # At least 2 keywords found
                return dept.capitalize()
        
        return "General"
    
    def _extract_document_type(self, doc_id: str, content: str) -> str:
        """
        Extract document type from filename or content
        """
        doc_id_lower = doc_id.lower()
        content_lower = content[:200].lower()  # First 200 chars
        
        # Type detection patterns
        type_patterns = {
            'Report': ['report', 'quarterly', 'q1', 'q2', 'q3', 'q4'],
            'Campaign': ['campaign'],
            'Specification': ['specification', 'technical spec', 'api', 'system'],
            'Policy': ['policy', 'guidelines'],
            'Contract': ['contract', 'agreement', 'service agreement'],
            'Memo': ['memo', 'memorandum'],
            'Procedure': ['procedure', 'sop', 'standard operating']
        }
        
        # Check filename
        for doc_type, patterns in type_patterns.items():
            if any(pattern in doc_id_lower for pattern in patterns):
                return doc_type
        
        # Check content
        for doc_type, patterns in type_patterns.items():
            if any(pattern in content_lower for pattern in patterns):
                return doc_type
        
        return "Document"
    
    def _extract_author(self, content: str) -> Optional[str]:
   
    # Common author patterns
      patterns = [
        r'Author:\s*([A-Z][a-z]+(?:\s+[A-Z][a-z]+)+?)(?:\s*\(|\s*Date|\s*\n)',  # "Author: John Smith" (stops at Date/newline/parenthesis)
        r'By:\s*([A-Z][a-z]+(?:\s+[A-Z][a-z]+)+?)(?:\s*\(|\s*Date|\s*\n)',
        r'Written by:\s*([A-Z][a-z]+(?:\s+[A-Z][a-z]+)+?)(?:\s*\(|\s*Date|\s*\n)',
    ]
    
      for pattern in patterns:
        match = re.search(pattern, content[:1000])
        if match:
            author = match.group(1).strip()
            return author
    
      return None

    def _extract_document_date(self, content: str) -> Optional[str]:
        """
        Extract document date from content
        """
        # Date patterns
        patterns = [
            r'Date:\s*([A-Z][a-z]+\s+\d{1,2},\s+\d{4})',  # "Date: October 15, 2024"
            r'Effective Date:\s*([A-Z][a-z]+\s+\d{1,2},\s+\d{4})',
            r'([A-Z][a-z]+\s+\d{1,2},\s+\d{4})',  # Any date-like pattern
        ]
        
        for pattern in patterns:
            match = re.search(pattern, content[:1000])
            if match:
                date_str = match.group(1).strip()
                try:
                    # Try to parse the date
                    parsed_date = datetime.strptime(date_str, '%B %d, %Y')
                    return parsed_date.strftime('%Y-%m-%d')
                except ValueError:
                    continue
        
        return None


# Test function
if __name__ == "__main__":
    processor = DocumentProcessor()
    
    # Test with a sample file
    test_file = "data/documents/doc1_budget_report.txt"
    
    if os.path.exists(test_file):
        doc = processor.process_file(test_file)
        print(f"Document ID: {doc.id}")
        print(f"Title: {doc.title}")
        print(f"Department: {doc.metadata.get('department')}")
        print(f"Type: {doc.metadata.get('document_type')}")
        print(f"Author: {doc.metadata.get('author')}")
        print(f"Date: {doc.metadata.get('document_date')}")
        print(f"Content preview: {doc.content[:100]}...")
