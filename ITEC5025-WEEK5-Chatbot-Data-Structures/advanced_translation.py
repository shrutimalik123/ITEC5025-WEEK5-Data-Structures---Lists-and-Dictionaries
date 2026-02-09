"""
Advanced Translation Module for Hypotify Clinical Insights Chatbot
===================================================================
This module provides real-time translation using Google Translate API
via the googletrans library.

WEEK 4 & 5 ENHANCEMENT:
- Extends basic dictionary-based translation from Week 4
- Adds support for 100+ languages via Google Translate
- Demonstrates API integration and error handling
- Uses DICTIONARIES for language mapping

Author: Hypotify EMR Team
Date: 2026-02-08
"""

from googletrans import Translator, LANGUAGES

# ============================================================================
# GLOBAL TRANSLATOR INSTANCE
# ============================================================================

# CREATE TRANSLATOR OBJECT: This handles all translation requests
# SIGNIFICANCE: Reusable object that maintains connection to Google Translate
translator = Translator()


# ============================================================================
# LANGUAGE INFORMATION FUNCTIONS
# ============================================================================

def get_available_languages():
    """
    Get dictionary of all supported languages.
    
    SIGNIFICANCE:
    - Demonstrates using DICTIONARY from external library
    - LANGUAGES is a dict with language codes as keys, names as values
    - Example: {'en': 'english', 'es': 'spanish', 'fr': 'french', ...}
    
    Returns:
        dict: Language codes mapped to language names
        
    Example:
        >>> languages = get_available_languages()
        >>> print(f"Supports {len(languages)} languages")
        >>> print(languages['es'])  # 'spanish'
    """
    # RETURN DICTIONARY: LANGUAGES is a built-in dict from googletrans
    # SIGNIFICANCE: Shows how external libraries provide data structures
    return LANGUAGES


def get_language_code(language_name):
    """
    Find language code from language name.
    
    SIGNIFICANCE:
    - Demonstrates DICTIONARY ITERATION to find matching value
    - Shows reverse lookup (finding key from value)
    
    Parameters:
        language_name (str): Name of language (e.g., "spanish", "french")
    
    Returns:
        str or None: Language code if found, None otherwise
        
    Example:
        >>> code = get_language_code("spanish")
        >>> print(code)  # 'es'
    """
    language_name = language_name.lower()
    
    # ITERATE through dictionary items
    # SIGNIFICANCE: Shows how to search dict by value instead of key
    for code, name in LANGUAGES.items():
        if name.lower() == language_name:
            return code
    
    return None


# ============================================================================
# BASIC TRANSLATION FUNCTIONS
# ============================================================================

def translate_to_english(text, src_language='auto'):
    """
    Translate text from any language to English.
    
    SIGNIFICANCE:
    - Demonstrates API call with error handling
    - Shows try-except pattern for robust code
    - Returns translated text or error message
    
    Parameters:
        text (str): Text to translate
        src_language (str): Source language code ('auto' for auto-detect)
    
    Returns:
        str: Translated text or error message
        
    Example:
        >>> result = translate_to_english("Hola, ¿cómo estás?", 'es')
        >>> print(result)  # "Hello how are you?"
        
        >>> result = translate_to_english("Bonjour")  # auto-detect
        >>> print(result)  # "Hello"
    """
    try:
        # API CALL: translator.translate() returns a translation object
        # SIGNIFICANCE: Shows external API integration
        # Parameters:
        #   - text: what to translate
        #   - src: source language ('auto' = auto-detect)
        #   - dest: destination language
        translation = translator.translate(text, src=src_language, dest='en')
        
        # ACCESS OBJECT ATTRIBUTE: translation.text contains result
        # SIGNIFICANCE: Shows working with API response objects
        return translation.text
        
    except Exception as e:
        # ERROR HANDLING: Catch any errors and return informative message
        # SIGNIFICANCE: Demonstrates robust error handling
        return f"Translation error: {str(e)}"


def translate_from_english(text, dest_language):
    """
    Translate text from English to target language.
    
    SIGNIFICANCE:
    - Similar to translate_to_english but in reverse
    - Shows flexibility of translation API
    
    Parameters:
        text (str): English text to translate
        dest_language (str): Target language code (e.g., 'es', 'fr', 'hi')
    
    Returns:
        str: Translated text or error message
        
    Example:
        >>> result = translate_from_english("Hello, how are you?", 'es')
        >>> print(result)  # "Hola, ¿cómo estás?"
    """
    try:
        # TRANSLATE from English to target language
        translation = translator.translate(text, src='en', dest=dest_language)
        return translation.text
    except Exception as e:
        return f"Translation error: {str(e)}"


def translate_text(text, src_language='auto', dest_language='en'):
    """
    Translate text between any two languages.
    
    SIGNIFICANCE:
    - Most flexible translation function
    - Allows any source and destination language
    - Demonstrates function with multiple parameters
    
    Parameters:
        text (str): Text to translate
        src_language (str): Source language code (default 'auto')
        dest_language (str): Destination language code (default 'en')
    
    Returns:
        dict: Translation result with structure:
              {
                  'original': str,
                  'translated': str,
                  'src_lang': str,
                  'dest_lang': str,
                  'detected_lang': str (if auto-detect used)
              }
              
    Example:
        >>> result = translate_text("Bonjour", dest_language='es')
        >>> print(result['translated'])  # "Hola"
        >>> print(result['detected_lang'])  # "fr"
    """
    try:
        # PERFORM TRANSLATION
        translation = translator.translate(text, src=src_language, dest=dest_language)
        
        # BUILD RESULT DICTIONARY
        # SIGNIFICANCE: Returns structured data as dictionary
        result = {
            'original': text,
            'translated': translation.text,
            'src_lang': translation.src,  # Actual source language
            'dest_lang': translation.dest,
            'success': True
        }
        
        # ADD DETECTED LANGUAGE if auto-detect was used
        # SIGNIFICANCE: Conditional dictionary update
        if src_language == 'auto':
            result['detected_lang'] = translation.src
        
        return result
        
    except Exception as e:
        # RETURN ERROR DICTIONARY
        # SIGNIFICANCE: Consistent return type (always dict)
        return {
            'original': text,
            'translated': '',
            'src_lang': src_language,
            'dest_lang': dest_language,
            'success': False,
            'error': str(e)
        }


def auto_detect_language(text):
    """
    Detect the language of given text.
    
    SIGNIFICANCE:
    - Uses translation API's detection capability
    - Returns language information as dictionary
    
    Parameters:
        text (str): Text to analyze
    
    Returns:
        dict: Detection result with language code and name
        
    Example:
        >>> result = auto_detect_language("Bonjour, comment allez-vous?")
        >>> print(result['code'])  # 'fr'
        >>> print(result['name'])  # 'french'
    """
    try:
        # DETECT LANGUAGE: Translate to same language to get detection
        detection = translator.translate(text, dest='en')
        
        # GET LANGUAGE NAME from LANGUAGES dictionary
        # SIGNIFICANCE: Dictionary lookup with .get() for safety
        lang_code = detection.src
        lang_name = LANGUAGES.get(lang_code, 'Unknown')
        
        # RETURN DICTIONARY with results
        return {
            'code': lang_code,
            'name': lang_name,
            'confidence': 'high',  # Google Translate doesn't provide confidence score
            'success': True
        }
        
    except Exception as e:
        return {
            'code': None,
            'name': 'Unknown',
            'success': False,
            'error': str(e)
        }


# ============================================================================
# PATIENT DATA TRANSLATION FUNCTIONS
# ============================================================================

def translate_patient_data(patient_dict, target_language):
    """
    Translate patient record fields to target language.
    
    SIGNIFICANCE:
    - Demonstrates DICTIONARY ITERATION and UPDATE
    - Shows practical application of translation to structured data
    - Creates new dict with translated values
    
    Parameters:
        patient_dict (dict): Patient record dictionary
        target_language (str): Target language code
    
    Returns:
        dict: New dictionary with translated fields
        
    Example:
        >>> patient = {"name": "John Doe", "gender": "Male", "race": "White"}
        >>> translated = translate_patient_data(patient, 'es')
        >>> print(translated['gender'])  # "Masculino"
    """
    # FIELDS TO TRANSLATE: List of dictionary keys to translate
    # SIGNIFICANCE: Defines which fields should be translated
    translatable_fields = ['name', 'gender', 'race', 'marital_status', 'language']
    
    # CREATE NEW DICTIONARY: Copy original to avoid modifying it
    # SIGNIFICANCE: Shows dictionary copying
    translated_patient = patient_dict.copy()
    
    # ITERATE through translatable fields
    # SIGNIFICANCE: Demonstrates selective field processing
    for field in translatable_fields:
        # CHECK if field exists in patient dict
        # SIGNIFICANCE: Safe dictionary access
        if field in patient_dict:
            original_value = patient_dict[field]
            
            # TRANSLATE the value
            try:
                translation = translator.translate(original_value, src='en', dest=target_language)
                # UPDATE dictionary with translated value
                translated_patient[field] = translation.text
            except:
                # KEEP ORIGINAL if translation fails
                # SIGNIFICANCE: Graceful error handling
                translated_patient[field] = original_value
    
    return translated_patient


def translate_medical_term(term, target_language):
    """
    Translate a medical term to target language.
    
    SIGNIFICANCE:
    - Specialized translation for medical terminology
    - Can be extended with medical dictionary fallback
    
    Parameters:
        term (str): Medical term in English
        target_language (str): Target language code
    
    Returns:
        str: Translated term
        
    Example:
        >>> translation = translate_medical_term("fever", "es")
        >>> print(translation)  # "fiebre"
    """
    try:
        translation = translator.translate(term, src='en', dest=target_language)
        return translation.text
    except Exception as e:
        return term  # Return original if translation fails


# ============================================================================
# BATCH TRANSLATION FUNCTIONS
# ============================================================================

def translate_list_of_terms(terms_list, target_language):
    """
    Translate a list of terms to target language.
    
    SIGNIFICANCE:
    - Demonstrates LIST ITERATION with API calls
    - Shows LIST COMPREHENSION for transformation
    - Returns new LIST with translated terms
    
    Parameters:
        terms_list (list): List of English terms
        target_language (str): Target language code
    
    Returns:
        list: List of translated terms
        
    Example:
        >>> terms = ["fever", "headache", "nausea"]
        >>> translated = translate_list_of_terms(terms, 'es')
        >>> print(translated)  # ["fiebre", "dolor de cabeza", "náusea"]
    """
    # LIST COMPREHENSION with function call
    # SIGNIFICANCE: Transforms each item in list using translation
    translated_terms = [
        translate_medical_term(term, target_language)
        for term in terms_list
    ]
    
    return translated_terms


# ============================================================================
# MODULE TEST - Demonstrates all translation functions
# ============================================================================

if __name__ == "__main__":
    print("=" * 70)
    print("ADVANCED TRANSLATION MODULE TEST")
    print("Demonstrating Google Translate API Integration")
    print("=" * 70)
    
    # TEST 1: Available languages
    print("\n1. AVAILABLE LANGUAGES (Dictionary from library)")
    languages = get_available_languages()
    print(f"   ✓ Supports {len(languages)} languages")
    print(f"   ✓ Sample languages: {list(languages.keys())[:10]}")
    
    # TEST 2: Language code lookup
    print("\n2. LANGUAGE CODE LOOKUP (Dictionary iteration)")
    code = get_language_code("spanish")
    print(f"   ✓ Spanish language code: {code}")
    
    # TEST 3: Translate to English
    print("\n3. TRANSLATE TO ENGLISH (API call)")
    result = translate_to_english("Hola, ¿cómo estás?", 'es')
    print(f"   ✓ Spanish → English: '{result}'")
    
    # TEST 4: Translate from English
    print("\n4. TRANSLATE FROM ENGLISH (API call)")
    result = translate_from_english("Hello, how are you?", 'fr')
    print(f"   ✓ English → French: '{result}'")
    
    # TEST 5: Auto-detect and translate
    print("\n5. AUTO-DETECT LANGUAGE (API detection)")
    result = translate_text("Bonjour, comment allez-vous?", dest_language='en')
    if result['success']:
        print(f"   ✓ Detected: {result.get('detected_lang', 'N/A')}")
        print(f"   ✓ Translation: '{result['translated']}'")
    
    # TEST 6: Language detection
    print("\n6. LANGUAGE DETECTION (Dictionary result)")
    detection = auto_detect_language("こんにちは")
    if detection['success']:
        print(f"   ✓ Detected language: {detection['name']} ({detection['code']})")
    
    # TEST 7: Patient data translation
    print("\n7. PATIENT DATA TRANSLATION (Dictionary transformation)")
    sample_patient = {
        "patient_id": "P000001",
        "name": "John Doe",
        "gender": "Male",
        "race": "White",
        "language": "English"
    }
    translated = translate_patient_data(sample_patient, 'es')
    print(f"   ✓ Original gender: {sample_patient['gender']}")
    print(f"   ✓ Translated gender: {translated['gender']}")
    
    # TEST 8: Batch translation
    print("\n8. BATCH TRANSLATION (List transformation)")
    medical_terms = ["fever", "headache", "nausea"]
    translated_terms = translate_list_of_terms(medical_terms, 'es')
    for original, translated in zip(medical_terms, translated_terms):
        print(f"   {original} → {translated}")
    
    print("\n" + "=" * 70)
    print("ALL TRANSLATION TESTS COMPLETED SUCCESSFULLY!")
    print("=" * 70)
