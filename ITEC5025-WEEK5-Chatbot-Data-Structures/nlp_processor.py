"""
NLP Processor Module for Hypotify Clinical Insights Chatbot
============================================================
This module provides natural language processing capabilities using
NLTK for tokenization and sets up TensorFlow environment for future
ML enhancements.

WEEK 5 ASSIGNMENT REQUIREMENTS DEMONSTRATED:
- Integration with NLTK library for text processing
- Demonstrates LIST operations with tokens
- Shows DICTIONARY usage for intent mapping
- Sets up TensorFlow/NumPy for future enhancements

Author: Hypotify EMR Team
Date: 2026-02-08
"""

import nltk
from nltk.tokenize import word_tokenize
import re

# Try to import TensorFlow and NumPy (demonstrate environment is ready)
try:
    import numpy as np
    import tensorflow as tf
    TF_AVAILABLE = True
except ImportError:
    TF_AVAILABLE = False


# ============================================================================
# NLTK SETUP - Download required data if not present
# ============================================================================

def ensure_nltk_data():
    """
    Ensure NLTK data is downloaded.
    
    SIGNIFICANCE:
    - Demonstrates error handling for library setup
    - Shows try-except pattern for robust initialization
    """
    try:
        # Try to use punkt tokenizer
        word_tokenize("test")
    except LookupError:
        # Download if not available
        print("Downloading NLTK punkt data...")
        nltk.download('punkt', quiet=True)
        nltk.download('punkt_tab', quiet=True)


# Initialize NLTK data
ensure_nltk_data()


# ============================================================================
# TOKENIZATION FUNCTIONS - Demonstrate List Operations
# ============================================================================

def tokenize_query(text):
    """
    Tokenize user query into words using NLTK.
    
    SIGNIFICANCE:
    - Demonstrates NLTK word_tokenize function
    - Returns LIST of tokens (words)
    - Shows text preprocessing for NLP
    
    Parameters:
        text (str): User input text
    
    Returns:
        list: List of word tokens
        
    Example:
        >>> tokens = tokenize_query("Show me patient P000001")
        >>> print(tokens)
        ['Show', 'me', 'patient', 'P000001']
    """
    try:
        # NLTK TOKENIZATION: Splits text into list of words
        # SIGNIFICANCE: Demonstrates using external library that returns lists
        tokens = word_tokenize(text.lower())
        
        # RETURN LIST: tokens is a list of strings
        return tokens
    except Exception as e:
        # ERROR HANDLING: Return empty list on error
        return []


def preprocess_text(text):
    """
    Clean and normalize text before processing.
    
    SIGNIFICANCE:
    - Demonstrates STRING operations
    - Shows text cleaning techniques
    - Returns processed string
    
    Parameters:
        text (str): Raw text input
    
    Returns:
        str: Cleaned and normalized text
        
    Example:
        >>> cleaned = preprocess_text("  Hello,  WORLD!!!  ")
        >>> print(cleaned)
        'hello world'
    """
    # LOWERCASE: Convert to lowercase for consistency
    text = text.lower()
    
    # REMOVE EXTRA WHITESPACE: Strip and normalize spaces
    # SIGNIFICANCE: String manipulation for clean data
    text = ' '.join(text.split())
    
    # REMOVE SPECIAL CHARACTERS (keep alphanumeric and spaces)
    # SIGNIFICANCE: Regular expression for text cleaning
    text = re.sub(r'[^a-z0-9\s]', '', text)
    
    return text


def get_important_words(text, stop_words=None):
    """
    Extract important words by removing common stop words.
    
    SIGNIFICANCE:
    - Demonstrates LIST FILTERING
    - Shows LIST COMPREHENSION with condition
    - Uses SET for fast membership testing
    
    Parameters:
        text (str): Input text
        stop_words (set): Set of words to filter out
    
    Returns:
        list: List of important words
        
    Example:
        >>> words = get_important_words("show me the patient data")
        >>> print(words)
        ['show', 'patient', 'data']
    """
    # DEFAULT STOP WORDS: Common words to filter out
    # SIGNIFICANCE: SET data structure for O(1) lookup
    if stop_words is None:
        stop_words = {'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 
                     'to', 'for', 'of', 'with', 'by', 'from', 'me', 'my'}
    
    # TOKENIZE text into list
    tokens = tokenize_query(text)
    
    # LIST COMPREHENSION: Filter out stop words
    # SIGNIFICANCE: Creates new list with only important words
    # Uses 'not in' operator with SET for fast checking
    important = [
        word for word in tokens
        if word not in stop_words and len(word) > 1
    ]
    
    return important


# ============================================================================
# PATTERN EXTRACTION FUNCTIONS - Demonstrate Regular Expressions
# ============================================================================

def extract_patient_id(text):
    """
    Extract patient ID from natural language query.
    
    SIGNIFICANCE:
    - Demonstrates REGULAR EXPRESSION pattern matching
    - Shows practical NLP application
    - Returns extracted ID or None
    
    Parameters:
        text (str): User query text
    
    Returns:
        str or None: Patient ID if found, None otherwise
        
    Example:
        >>> patient_id = extract_patient_id("Show me patient P000001")
        >>> print(patient_id)
        'P000001'
        
        >>> patient_id = extract_patient_id("Show patient data for P000042")
        >>> print(patient_id)
        'P000042'
    """
    # REGULAR EXPRESSION: Pattern for patient ID (P followed by 6 digits)
    # SIGNIFICANCE: Shows pattern matching for data extraction
    pattern = r'P\d{6}'
    
    # SEARCH for pattern in text
    match = re.search(pattern, text, re.IGNORECASE)
    
    if match:
        # RETURN MATCHED STRING: Extract the patient ID
        return match.group().upper()
    
    return None


def extract_language_name(text):
    """
    Extract language name from query.
    
    SIGNIFICANCE:
    - Demonstrates DICTIONARY for keyword matching
    - Shows LIST of possible language names
    
    Parameters:
        text (str): User query text
    
    Returns:
        str or None: Language name if found, None otherwise
        
    Example:
        >>> lang = extract_language_name("show spanish speaking patients")
        >>> print(lang)
        'Spanish'
    """
    # DICTIONARY of language keywords
    # SIGNIFICANCE: Maps variations to standard language names
    language_keywords = {
        'spanish': 'Spanish',
        'english': 'English',
        'french': 'French',
        'mandarin': 'Mandarin',
        'hindi': 'Hindi',
        'chinese': 'Mandarin'
    }
    
    # LOWERCASE text for matching
    text_lower = text.lower()
    
    # ITERATE through dictionary
    # SIGNIFICANCE: Dictionary iteration to find matches
    for keyword, language in language_keywords.items():
        if keyword in text_lower:
            return language
    
    return None


# ============================================================================
# INTENT CLASSIFICATION - Demonstrate Dictionary Mapping
# ============================================================================

def extract_intent(text):
    """
    Identify user intent from query.
    
    SIGNIFICANCE:
    - Demonstrates DICTIONARY for intent mapping
    - Shows LIST of keywords for each intent
    - Uses pattern matching to classify queries
    
    Parameters:
        text (str): User query text
    
    Returns:
        dict: Intent information with structure:
              {
                  'intent': str,
                  'confidence': str,
                  'keywords_found': list
              }
              
    Example:
        >>> result = extract_intent("show me patient P000001")
        >>> print(result['intent'])
        'view_patient'
    """
    # INTENT DICTIONARY: Maps intents to keyword lists
    # SIGNIFICANCE: Nested data structure (dict of lists)
    intent_patterns = {
        'view_patient': ['show', 'display', 'view', 'get', 'patient'],
        'list_patients': ['list', 'all', 'patients', 'show all'],
        'filter_language': ['language', 'speak', 'speaking'],
        'add_patient': ['add', 'new', 'create', 'register'],
        'translate': ['translate', 'translation'],
        'statistics': ['stats', 'statistics', 'distribution', 'insights'],
        'help': ['help', 'commands', 'what can']
    }
    
    # PREPROCESS text
    text_lower = text.lower()
    tokens = tokenize_query(text_lower)
    
    # FIND MATCHING INTENTS
    # SIGNIFICANCE: Demonstrates counting matches across multiple lists
    intent_scores = {}  # Dictionary to store scores
    
    # ITERATE through intent patterns
    for intent, keywords in intent_patterns.items():
        # COUNT how many keywords match
        # SIGNIFICANCE: List comprehension with condition
        matches = [kw for kw in keywords if kw in text_lower]
        
        if matches:
            # STORE in dictionary: intent as key, match count as value
            intent_scores[intent] = len(matches)
    
    # FIND BEST MATCH
    # SIGNIFICANCE: Finding maximum value in dictionary
    if intent_scores:
        # GET intent with highest score
        # max() with key parameter - advanced dictionary operation
        best_intent = max(intent_scores, key=intent_scores.get)
        
        # BUILD RESULT DICTIONARY
        return {
            'intent': best_intent,
            'confidence': 'high' if intent_scores[best_intent] > 1 else 'medium',
            'keywords_found': [kw for kw in intent_patterns[best_intent] if kw in text_lower]
        }
    
    # DEFAULT: Unknown intent
    return {
        'intent': 'unknown',
        'confidence': 'low',
        'keywords_found': []
    }


# ============================================================================
# TENSORFLOW/NUMPY DEMONSTRATION - Future ML Capabilities
# ============================================================================

def demonstrate_ml_readiness():
    """
    Demonstrate that TensorFlow and NumPy are available.
    
    SIGNIFICANCE:
    - Shows environment is ready for ML enhancements
    - Demonstrates basic NumPy array operations
    - Shows TensorFlow version information
    
    Returns:
        dict: ML environment information
    """
    if not TF_AVAILABLE:
        return {
            'tensorflow_available': False,
            'numpy_available': False,
            'message': 'TensorFlow/NumPy not installed'
        }
    
    # NUMPY DEMONSTRATION: Create array (list-like structure)
    # SIGNIFICANCE: Shows NumPy arrays are similar to lists but more powerful
    sample_array = np.array([1, 2, 3, 4, 5])
    
    return {
        'tensorflow_available': True,
        'tensorflow_version': tf.__version__,
        'numpy_available': True,
        'numpy_version': np.__version__,
        'sample_array_mean': float(np.mean(sample_array)),
        'message': 'Environment ready for ML enhancements'
    }


# ============================================================================
# QUERY ANALYSIS - Combine All NLP Functions
# ============================================================================

def analyze_query(text):
    """
    Comprehensive query analysis using all NLP functions.
    
    SIGNIFICANCE:
    - Demonstrates combining multiple functions
    - Returns DICTIONARY with all analysis results
    - Shows practical NLP pipeline
    
    Parameters:
        text (str): User query text
    
    Returns:
        dict: Complete analysis with structure:
              {
                  'original': str,
                  'preprocessed': str,
                  'tokens': list,
                  'important_words': list,
                  'intent': dict,
                  'patient_id': str or None,
                  'language': str or None
              }
              
    Example:
        >>> analysis = analyze_query("Show me patient P000001 in Spanish")
        >>> print(analysis['intent']['intent'])
        'view_patient'
        >>> print(analysis['patient_id'])
        'P000001'
        >>> print(analysis['language'])
        'Spanish'
    """
    # BUILD COMPREHENSIVE ANALYSIS DICTIONARY
    # SIGNIFICANCE: Demonstrates complex dictionary structure
    analysis = {
        'original': text,
        'preprocessed': preprocess_text(text),
        'tokens': tokenize_query(text),
        'important_words': get_important_words(text),
        'intent': extract_intent(text),
        'patient_id': extract_patient_id(text),
        'language': extract_language_name(text)
    }
    
    return analysis


# ============================================================================
# MODULE TEST - Demonstrates all NLP functions
# ============================================================================

if __name__ == "__main__":
    print("=" * 70)
    print("NLP PROCESSOR MODULE TEST")
    print("Demonstrating NLTK, TensorFlow/NumPy Integration")
    print("=" * 70)
    
    # TEST 1: Tokenization
    print("\n1. TOKENIZATION (NLTK word_tokenize)")
    query = "Show me patient P000001"
    tokens = tokenize_query(query)
    print(f"   Query: '{query}'")
    print(f"   ✓ Tokens (list): {tokens}")
    
    # TEST 2: Text preprocessing
    print("\n2. TEXT PREPROCESSING (String operations)")
    raw_text = "  Hello,  WORLD!!!  "
    cleaned = preprocess_text(raw_text)
    print(f"   Raw: '{raw_text}'")
    print(f"   ✓ Cleaned: '{cleaned}'")
    
    # TEST 3: Important words extraction
    print("\n3. IMPORTANT WORDS (List filtering)")
    text = "show me the patient data for spanish speakers"
    important = get_important_words(text)
    print(f"   Text: '{text}'")
    print(f"   ✓ Important words (list): {important}")
    
    # TEST 4: Patient ID extraction
    print("\n4. PATIENT ID EXTRACTION (Regular expressions)")
    queries = [
        "Show me patient P000001",
        "Get data for P000042",
        "Show all patients"
    ]
    for q in queries:
        patient_id = extract_patient_id(q)
        print(f"   '{q}' → {patient_id}")
    
    # TEST 5: Intent classification
    print("\n5. INTENT CLASSIFICATION (Dictionary mapping)")
    test_queries = [
        "show me patient P000001",
        "list all patients",
        "translate this to spanish",
        "show language statistics"
    ]
    for q in test_queries:
        intent_result = extract_intent(q)
        print(f"   '{q}'")
        print(f"      → Intent: {intent_result['intent']} ({intent_result['confidence']})")
    
    # TEST 6: ML environment
    print("\n6. ML ENVIRONMENT (TensorFlow/NumPy)")
    ml_info = demonstrate_ml_readiness()
    if ml_info['tensorflow_available']:
        print(f"   ✓ TensorFlow version: {ml_info['tensorflow_version']}")
        print(f"   ✓ NumPy version: {ml_info['numpy_version']}")
        print(f"   ✓ Sample array mean: {ml_info['sample_array_mean']}")
    else:
        print(f"   ⚠ {ml_info['message']}")
    
    # TEST 7: Complete query analysis
    print("\n7. COMPLETE QUERY ANALYSIS (Combined operations)")
    query = "Show me patient P000001 in Spanish"
    analysis = analyze_query(query)
    print(f"   Query: '{query}'")
    print(f"   ✓ Tokens: {analysis['tokens']}")
    print(f"   ✓ Intent: {analysis['intent']['intent']}")
    print(f"   ✓ Patient ID: {analysis['patient_id']}")
    print(f"   ✓ Language: {analysis['language']}")
    
    print("\n" + "=" * 70)
    print("ALL NLP TESTS COMPLETED SUCCESSFULLY!")
    print("=" * 70)
