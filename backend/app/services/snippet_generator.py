import re
from typing import List, Tuple
from app.services.tokenizer import Tokenizer

class SnippetGenerator:
    """
    Generate highlighted snippets from documents
    """
    
    def __init__(self):
        self.tokenizer = Tokenizer()
    
    def generate_snippet(
        self, 
        content: str, 
        query: str, 
        max_length: int = 200,
        context_words: int = 10
    ) -> str:
        """
        Generate a snippet with highlighted query terms
        
        Args:
            content: Full document content
            query: Search query
            max_length: Maximum snippet length
            context_words: Number of words to show around matches
        
        Returns:
            Snippet with <mark> tags around query terms
        """
        if not content or not query:
            return content[:max_length] + ("..." if len(content) > max_length else "")
        
        # Get query terms (preprocessed)
        query_terms = self.tokenizer.preprocess(query)
        
        if not query_terms:
            return content[:max_length] + ("..." if len(content) > max_length else "")
        
        # Find best sentence
        best_snippet = self._find_best_sentence(content, query_terms, max_length)
        
        # Highlight query terms
        highlighted_snippet = self._highlight_terms(best_snippet, query_terms)
        
        return highlighted_snippet
    
    def _find_best_sentence(
        self, 
        content: str, 
        query_terms: List[str], 
        max_length: int
    ) -> str:
        """
        Find the sentence or segment that contains the most query terms
        """
        # Split into sentences (simple version)
        sentences = self._split_sentences(content)
        
        if not sentences:
            return content[:max_length]
        
        # Score each sentence by number of query terms it contains
        best_sentence = ""
        best_score = 0
        
        for sentence in sentences:
            sentence_lower = sentence.lower()
            
            # Count how many query terms appear in this sentence
            score = sum(1 for term in query_terms if term in sentence_lower)
            
            if score > best_score:
                best_score = score
                best_sentence = sentence
        
        # If no sentence contains any terms, use first sentence
        if best_score == 0:
            best_sentence = sentences[0]
        
        # Trim to max length
        if len(best_sentence) > max_length:
            best_sentence = best_sentence[:max_length] + "..."
        
        return best_sentence
    
    def _split_sentences(self, content: str) -> List[str]:
        """
        Split content into sentences (simple version)
        """
        # Simple sentence splitting on periods, question marks, exclamation marks
        # followed by space and capital letter or end of string
        sentence_pattern = r'(?<=[.!?])\s+(?=[A-Z])|(?<=[.!?])$'
        sentences = re.split(sentence_pattern, content)
        
        # Filter empty sentences and strip whitespace
        sentences = [s.strip() for s in sentences if s.strip()]
        
        # If splitting failed, split by newlines
        if len(sentences) <= 1:
            sentences = [line.strip() for line in content.split('\n') if line.strip()]
        
        return sentences
    
    def _highlight_terms(self, text: str, query_terms: List[str]) -> str:
        """
        Highlight query terms in text using <mark> tags
        Handles case-insensitive matching
        
        Args:
            text: Text to highlight
            query_terms: List of terms to highlight (preprocessed/stemmed)
        
        Returns:
            Text with <mark>term</mark> around matches
        """
        if not query_terms:
            return text
        
        # We need to match the original words in text, not the stemmed versions
        # So we'll use a different approach: tokenize the original text and
        # check if each token's stemmed version matches any query term
        
        # Create a regex pattern that matches word boundaries
        # We'll look for words and check if their stemmed version matches
        
        highlighted_text = text
        
        # Get original tokens from the text (before stemming)
        original_tokens = self._get_original_tokens(text)
        
        # For each original token, check if its stemmed version matches query terms
        for original_token in original_tokens:
            # Stem this token
            stemmed = self.tokenizer.stem([original_token.lower()])[0]
            
            # If stemmed version matches any query term, highlight the original
            if stemmed in query_terms:
                # Use word boundaries to avoid partial matches
                pattern = re.compile(r'\b' + re.escape(original_token) + r'\b', re.IGNORECASE)
                highlighted_text = pattern.sub(f'<mark>\\g<0></mark>', highlighted_text)
        
        return highlighted_text
    
    def _get_original_tokens(self, text: str) -> List[str]:
        """
        Extract original word tokens from text (before preprocessing)
        """
        # Simple tokenization: extract words (alphanumeric sequences)
        tokens = re.findall(r'\b[a-zA-Z0-9]+\b', text)
        
        # Remove duplicates while preserving order
        seen = set()
        unique_tokens = []
        for token in tokens:
            if token.lower() not in seen:
                seen.add(token.lower())
                unique_tokens.append(token)
        
        return unique_tokens
    
    def generate_multiple_snippets(
        self, 
        content: str, 
        query: str, 
        num_snippets: int = 3,
        max_length: int = 150
    ) -> List[str]:
        """
        Generate multiple snippets from different parts of the document
        (Advanced feature for later)
        """
        # This is a placeholder for future enhancement
        # Would find multiple relevant sections and return multiple snippets
        pass


# Test function
if __name__ == "__main__":
    generator = SnippetGenerator()
    
    test_content = """
    Q4 2024 Budget Report - Finance Department
    
    Executive Summary:
    The fourth quarter financial performance exceeded expectations with revenue growth 
    of 15% compared to Q3. Total revenue reached $2.5M, driven primarily by strong 
    sales in the enterprise segment.
    
    Key Highlights:
    - Revenue: $2.5M (+15% QoQ)
    - Operating expenses: $1.8M
    - Net profit: $700K
    - Budget utilization: 92%
    
    The finance team recommends increasing Q1 2025 marketing budget by 10% to sustain 
    growth momentum.
    """
    
    test_queries = [
        "Q4 budget report",
        "revenue growth",
        "marketing budget",
        "financial performance"
    ]
    
    for query in test_queries:
        print(f"\nQuery: '{query}'")
        print("-" * 50)
        snippet = generator.generate_snippet(test_content, query, max_length=200)
        print(snippet)
        print()
