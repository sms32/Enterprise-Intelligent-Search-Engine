import re
import nltk
from typing import List, Set
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer

# Download required NLTK data (run once)
try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords')

class Tokenizer:
    """Handles text tokenization and preprocessing"""
    
    def __init__(self):
        self.stopwords: Set[str] = set(stopwords.words('english'))
        self.stemmer = PorterStemmer()
    
    def tokenize(self, text: str) -> List[str]:
        """
        Basic tokenization:
        - Lowercase
        - Remove punctuation
        - Split into words
        """
        # Lowercase
        text = text.lower()
        
        # Remove punctuation but keep alphanumeric and spaces
        text = re.sub(r'[^a-z0-9\s]', ' ', text)
        
        # Split and filter empty strings
        tokens = [token for token in text.split() if token]
        
        return tokens
    
    def remove_stopwords(self, tokens: List[str]) -> List[str]:
        """Remove common stopwords"""
        return [token for token in tokens if token not in self.stopwords]
    
    def stem(self, tokens: List[str]) -> List[str]:
        """Apply Porter stemming"""
        return [self.stemmer.stem(token) for token in tokens]
    
    def preprocess(self, text: str, remove_stops: bool = True, 
                   apply_stemming: bool = True) -> List[str]:
        """
        Complete preprocessing pipeline:
        1. Tokenize
        2. Remove stopwords (optional)
        3. Stem (optional)
        """
        tokens = self.tokenize(text)
        
        if remove_stops:
            tokens = self.remove_stopwords(tokens)
        
        if apply_stemming:
            tokens = self.stem(tokens)
        
        return tokens

# Test function
if __name__ == "__main__":
    tokenizer = Tokenizer()
    
    test_text = "The company's Q4 financial report shows strong revenue growth!"
    print("Original:", test_text)
    print("Tokens:", tokenizer.tokenize(test_text))
    print("Preprocessed:", tokenizer.preprocess(test_text))
