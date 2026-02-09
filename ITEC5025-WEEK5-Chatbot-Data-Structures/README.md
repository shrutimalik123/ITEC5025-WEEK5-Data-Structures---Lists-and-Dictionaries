# Hypotify Clinical Insights Chatbot - Week 5 Assignment

**Student:** Shruti Malik | **Course:** ITEC5025 | **Date:** February 8, 2026

## 🌟 Project Highlights

- ✅ **Comprehensive Data Structures**: Demonstrates lists, dictionaries, iteration, and CRUD operations
- 🏥 **Real-World Healthcare Application**: Manages patient database with clinical insights
- 🌐 **Multi-Language Support**: Google Translate integration (100+ languages)
- 🧠 **AI-Powered**: NLTK for natural language processing, TensorFlow-ready environment
- 📚 **Extensively Documented**: Every function includes SIGNIFICANCE explanations
- 🧪 **Fully Tested**: All modules include comprehensive test suites

## 📋 Assignment Overview

This project demonstrates proficiency in **Data Structures (Lists and Dictionaries)** for ITEC5025 Week 5. The chatbot manages a clinical patient database using advanced data structures and provides insights through statistical analysis.

## ✅ Week 5 Requirements Demonstrated

### 1. **Lists** ✓
- `PATIENTS` list stores all patient records
- List iteration with `for` loops
- List operations: `append()`, `remove()`, `len()`, list comprehension
- Nested lists (admissions within patients)

### 2. **Dictionaries** ✓
- `PATIENT_INDEX` dictionary for O(1) patient lookup
- Each patient is a dictionary with key-value pairs
- Dictionary operations: `get()`, `items()`, `keys()`, `values()`
- Nested dictionaries for structured data

### 3. **Common Operations** ✓
- **Add**: `PATIENTS.append()`, `PATIENT_INDEX[id] = patient`
- **Update**: `patient["field"] = new_value`
- **Delete**: `PATIENTS.remove()`, `del PATIENT_INDEX[id]`
- **Search**: List comprehension with filtering
- **Count**: `len(PATIENTS)`, aggregation with dictionaries

### 4. **Iteration** ✓
- `for patient in PATIENTS:` - iterate through list
- `for key, value in dict.items():` - iterate through dictionary
- List comprehension for filtering and transformation
- Nested iteration for complex operations

### 5. **Well-Organized Code** ✓
- Modular design with separate files for each feature
- Comprehensive comments explaining significance of each operation
- Clear function documentation with examples
- Error handling throughout

## 🏗️ Project Structure

```
ITEC5025-WEEK5-Chatbot-Data-Structures/
├── main.py                      # Main chatbot application
├── patient_database.py          # Patient data structures (Lists & Dicts)
├── clinical_insights.py         # Analytics and statistics
├── advanced_translation.py      # Google Translate integration
├── nlp_processor.py            # NLTK and TensorFlow integration
├── medical_terms.py            # Medical terminology (from Week 4)
├── translation_module.py       # Basic translation (from Week 4)
├── utils.py                    # Utility functions (from Week 4)
└── README.md                   # This file
```

## 🚀 Quick Start

```bash
# 1. Navigate to project directory
cd ITEC5025-WEEK5-Chatbot-Data-Structures

# 2. Install dependencies (one-time setup)
pip install googletrans==4.0.0-rc1 numpy tensorflow nltk

# 3. Run the chatbot
python main.py

# 4. Try these commands:
#    - patients list
#    - insights language
#    - translate "Hello" to spanish
#    - help
```

## 🔧 Detailed Setup Instructions

### 1. Install Required Libraries

```bash
# Translation library
pip install googletrans==4.0.0-rc1

# NLP and ML libraries
pip install numpy
pip install tensorflow
pip install nltk
```

### 2. Download NLTK Data

```python
python
>>> import nltk
>>> nltk.download('punkt')
>>> nltk.download('punkt_tab')
>>> exit()
```

### 3. Run the Chatbot

```bash
python main.py
```

## 🎯 Key Features

### Data Structure Demonstrations
| Feature | Data Structure | Operations Shown |
|---------|---------------|------------------|
| Patient Storage | **List** (`PATIENTS`) | append, remove, iteration, len |
| Fast Patient Lookup | **Dictionary** (`PATIENT_INDEX`) | O(1) access, get, items |
| Patient Records | **Dictionary** (each patient) | key-value pairs, nested dicts |
| Language Filtering | **List Comprehension** | filtering, transformation |
| Statistics | **Dictionary Counting** | aggregation, percentages |
| Admissions History | **Nested Lists** | lists within dictionaries |

### Clinical Capabilities
- 👥 **Patient Management**: Add, view, update, delete patient records
- 📊 **Statistical Analysis**: Language, age, gender, race, poverty distributions
- 🔍 **Advanced Search**: Filter patients by language, age range, demographics
- 📈 **Data Insights**: Calculate averages, distributions, and trends
- 🌐 **Translation**: Translate patient data and medical terms to 100+ languages
- 🧠 **Natural Language**: Understand queries like "show me patient P000001"

## 📊 Data Structures Explained

### Lists in This Project

```python
# PATIENTS list - stores all patient dictionaries
PATIENTS = [
    {"patient_id": "P000001", "name": "Patient One", ...},
    {"patient_id": "P000002", "name": "Patient Two", ...},
    ...
]

# Why lists?
# - Ordered collection of patients
# - Easy iteration: for patient in PATIENTS
# - Support for append, remove, indexing
# - Can contain any data type (we use dicts)
```

### Dictionaries in This Project

```python
# Each patient is a dictionary
patient = {
    "patient_id": "P000001",
    "name": "Patient One",
    "gender": "Female",
    "dob": "1933-05-28",
    "language": "English",
    "admissions": []  # Nested list
}

# PATIENT_INDEX dictionary for fast lookup
PATIENT_INDEX = {
    "P000001": {...},  # O(1) access time!
    "P000002": {...}
}

# Why dictionaries?
# - Key-value pairs for structured data
# - Fast lookup by patient_id
# - Easy to access fields: patient["name"]
# - Can be nested for complex data
```

## 💻 Available Commands

### Patient Database Commands (Lists & Dictionaries)
- `patient <id>` - View patient details (dict lookup)
- `patients list` - List all patients (list iteration)
- `patients language <lang>` - Filter by language (list filtering)
- `patients add` - Add new patient (list append + dict assignment)
- `patients update <id>` - Update patient (dict update)
- `patients delete <id>` - Delete patient (list remove + dict delete)
- `patients count` - Count total patients (len function)

### Clinical Insights Commands (Statistics)
- `insights language` - Language distribution (dict counting)
- `insights age` - Age statistics (arithmetic on list data)
- `insights gender` - Gender distribution
- `insights race` - Race/ethnicity distribution
- `insights poverty` - Poverty analysis

### Translation Commands (Google Translate API)
- `translate "text" to <language>` - Translate any text
- `translate detect "text"` - Auto-detect language
- `translate patient <id> to <language>` - Translate patient record

### System Commands
- `help` - Show all commands
- `clear` - Clear screen
- `exit` / `quit` - Exit chatbot

## 🎯 Example Usage

```
🤖 You: patients count
✓ Total patients in database: 5

🤖 You: patients language Spanish
✓ Found 1 patients who speak Spanish:
   1. P000003: Patient Three (DOB: 1998-10-12)

🤖 You: insights language
ℹ Language Distribution (5 total patients):
   English: 3 patients (60.0%)
   Spanish: 1 patients (20.0%)
   Mandarin: 1 patients (20.0%)

🤖 You: translate "Hello, how are you?" to spanish
✓ Translation:
   Original: "Hello, how are you?"
   Translated (es): "Hola, ¿cómo estás?"

🤖 You: patient P000001
✓ Patient P000001
   Name: Patient One
   Gender: Female
   DOB: 1933-05-28
   Language: English
```

## 📚 Code Documentation

Every function in this project includes:
1. **Docstring** explaining what it does
2. **SIGNIFICANCE section** explaining why it matters for the assignment
3. **Data structure explanations** showing lists/dicts in action
4. **Examples** demonstrating usage
5. **Inline comments** explaining each operation

Example from `patient_database.py`:

```python
def get_all_patients():
    """
    Return the complete list of all patients.
    
    SIGNIFICANCE:
    - Demonstrates returning a LIST data structure
    - Returns a copy to prevent external modification
    - Useful for iteration in other functions
    
    Returns:
        list: Copy of all patient dictionaries
    """
    return PATIENTS.copy()
```

## 🧪 Testing

Each module includes a test section that runs when executed directly:

```bash
# Test individual modules
python patient_database.py    # Tests CRUD operations
python clinical_insights.py   # Tests statistics functions
python advanced_translation.py # Tests translation API
python nlp_processor.py       # Tests NLP functions

# Run all tests at once
python test_all.py            # Comprehensive test suite
```

### ✅ Test Results
All modules tested and verified:
- ✓ Patient database CRUD operations (add, update, delete)
- ✓ List iteration and filtering
- ✓ Dictionary lookups and updates
- ✓ Statistical calculations (language, age, gender distributions)
- ✓ Google Translate API integration
- ✓ NLTK tokenization and intent classification
- ✓ TensorFlow/NumPy environment ready

## 🌟 Advanced Features (Beyond Requirements)

### 1. Google Translate Integration
- Real-time translation to 100+ languages
- Auto-detect language capability
- Translate entire patient records

### 2. Natural Language Processing (NLTK)
- Tokenization of user queries
- Intent classification
- Pattern extraction (patient IDs, languages)

### 3. Machine Learning Ready (TensorFlow/NumPy)
- Environment configured for future ML enhancements
- NumPy arrays for numerical operations
- TensorFlow available for deep learning

## 📖 Learning Outcomes

This project demonstrates:

1. **List Operations**
   - Creating and populating lists
   - Iterating with for loops
   - Filtering with list comprehension
   - Adding/removing elements

2. **Dictionary Operations**
   - Creating structured data with dicts
   - Fast lookups with keys
   - Iterating through items
   - Nested dictionaries

3. **Real-World Application**
   - Healthcare data management
   - Statistical analysis
   - Multi-language support
   - User-friendly interface

4. **Software Engineering**
   - Modular design
   - Error handling
   - Documentation
   - Code reusability

## 👨‍💻 Author

**Shruti Malik**  
ITEC5025 - Information Technology Fundamentals  
Week 5 Assignment: Data Structures (Lists and Dictionaries)  
Date: February 8, 2026

### Project Statistics
- **Total Lines of Code**: ~2,000+ lines
- **Modules Created**: 10 Python files
- **Functions Implemented**: 50+ functions
- **Data Structures**: Lists, Dictionaries, Sets, Tuples
- **External Libraries**: googletrans, NLTK, TensorFlow, NumPy
- **Documentation**: 100% of functions documented with SIGNIFICANCE sections

## 📝 Assignment Checklist

- [x] Uses lists to store collections of data
- [x] Uses dictionaries for structured data
- [x] Demonstrates iteration through data structures
- [x] Implements common operations (add, update, delete)
- [x] Well-organized code with clear comments
- [x] Error handling implemented
- [x] Modular design with separate files
- [x] Comprehensive documentation
- [x] Working examples and tests
- [x] Beyond requirements: Translation, NLP, ML-ready

## 🚀 Future Enhancements

- Machine learning for patient risk prediction
- Advanced NLP for natural language queries
- Database integration (SQLite/PostgreSQL)
- Web interface with Flask/Django
- Real-time data visualization
- Integration with actual EMR systems
