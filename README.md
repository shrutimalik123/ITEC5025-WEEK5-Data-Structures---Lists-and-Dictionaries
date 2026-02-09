# ITEC5025 Week 5: Data Structures - Lists and Dictionaries

**Student:** Shruti Malik  
**Course:** ITEC5025 - Information Technology Fundamentals  
**Assignment:** Week 5 - Data Structures (Lists and Dictionaries)  
**Date:** February 8, 2026

## 📚 Repository Overview

This repository contains the Week 5 assignment for ITEC5025, demonstrating mastery of **Lists and Dictionaries** in Python through a comprehensive clinical insights chatbot application.

## 🌟 Project: Hypotify Clinical Insights Chatbot

A fully-functional healthcare chatbot that manages patient data using advanced data structures, providing clinical insights and multi-language support.

### Key Highlights
- ✅ **Comprehensive Data Structures**: Lists, dictionaries, iteration, CRUD operations
- 🏥 **Real-World Application**: Clinical patient database management
- 🌐 **100+ Languages**: Google Translate API integration
- 🧠 **AI-Powered**: NLTK natural language processing, TensorFlow-ready
- 📚 **Extensively Documented**: Every function includes SIGNIFICANCE explanations
- 🧪 **Fully Tested**: Comprehensive test suites for all modules

## 📁 Repository Structure

```
ITEC5025-WEEK5-Data-Structures---Lists-and-Dictionaries/
├── ITEC5025-WEEK3-Designing-a-Chatbot-s-Decision-Making-Logic/  # Week 3 work
├── ITEC5025-WEEK4-Functions-and-Modularization/                 # Week 4 work
├── ITEC5025-WEEK5-Chatbot-Data-Structures/                      # Week 5 work ⭐
│   ├── main.py                      # Main chatbot application
│   ├── patient_database.py          # Lists & Dictionaries core
│   ├── clinical_insights.py         # Statistical analysis
│   ├── advanced_translation.py      # Google Translate integration
│   ├── nlp_processor.py            # NLTK & TensorFlow
│   ├── medical_terms.py            # Medical terminology
│   ├── utils.py                    # Utility functions
│   ├── test_all.py                 # Comprehensive tests
│   └── README.md                   # Detailed documentation
├── ITEC5025-WEEK5-Shruti-Malik-Chatbot.zip  # Submission package
└── README.md                                # This file
```

## 🚀 Quick Start

```bash
# Navigate to Week 5 project
cd ITEC5025-WEEK5-Chatbot-Data-Structures

# Install dependencies
pip install googletrans==4.0.0-rc1 numpy tensorflow nltk

# Run the chatbot
python main.py
```

## ✅ Week 5 Requirements Met

### Data Structures Demonstrated

| Requirement | Implementation | File |
|------------|----------------|------|
| **Lists** | `PATIENTS` list for patient storage | `patient_database.py` |
| **Dictionaries** | `PATIENT_INDEX` for O(1) lookup | `patient_database.py` |
| **Iteration** | for loops, list comprehension | All modules |
| **CRUD Operations** | Add, Read, Update, Delete | `patient_database.py` |
| **Well-Documented** | SIGNIFICANCE sections in every function | All modules |

### Code Statistics
- **Total Lines**: ~2,000+ lines of Python code
- **Modules**: 10 Python files
- **Functions**: 50+ documented functions
- **Data Structures**: Lists, Dictionaries, Sets, Tuples
- **External Libraries**: googletrans, NLTK, TensorFlow, NumPy

## 💻 Features

### Patient Database Management (Lists & Dictionaries)
- View patient details by ID (dictionary lookup)
- List all patients (list iteration)
- Filter patients by language (list filtering)
- Add new patients (list append + dict assignment)
- Update patient information (dictionary update)
- Delete patients (list remove + dict delete)
- Count patients (len function)

### Clinical Insights (Statistics & Aggregation)
- Language distribution analysis
- Age statistics and distribution
- Gender and race demographics
- Poverty analysis

### Advanced Features
- **Translation**: Google Translate API (100+ languages)
- **NLP**: NLTK tokenization and intent classification
- **ML-Ready**: TensorFlow and NumPy environment configured

## 🎯 Example Usage

```python
🤖 You: patients count
✓ Total patients in database: 5

🤖 You: patients language Spanish
✓ Found 1 patients who speak Spanish

🤖 You: insights language
ℹ Language Distribution (5 total patients):
   English: 3 patients (60.0%)
   Spanish: 1 patients (20.0%)
   Mandarin: 1 patients (20.0%)

🤖 You: translate "Hello, how are you?" to spanish
✓ Translation: "Hola, ¿cómo estás?"
```

## 📚 Documentation

Each module includes:
- **Comprehensive docstrings** explaining functionality
- **SIGNIFICANCE sections** explaining why each operation matters for the assignment
- **Code examples** demonstrating usage
- **Inline comments** explaining complex operations
- **Test sections** for verification

## 🧪 Testing

All modules tested and verified:
- ✓ Patient database CRUD operations
- ✓ List iteration and filtering
- ✓ Dictionary lookups and updates
- ✓ Statistical calculations
- ✓ Google Translate API integration
- ✓ NLTK tokenization
- ✓ TensorFlow/NumPy environment

```bash
# Run comprehensive tests
cd ITEC5025-WEEK5-Chatbot-Data-Structures
python test_all.py
```

## 📦 Submission

**Submission File**: `ITEC5025-WEEK5-Shruti-Malik-Chatbot.zip`

Contains:
- All source code files
- Comprehensive README
- Test scripts
- Documentation

## 🎓 Learning Outcomes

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
   - Comprehensive documentation
   - Code reusability

## 🔗 Related Assignments

- **Week 3**: [Designing a Chatbot's Decision-Making Logic](./ITEC5025-WEEK3-Designing-a-Chatbot-s-Decision-Making-Logic/)
- **Week 4**: [Functions and Modularization](./ITEC5025-WEEK4-Functions-and-Modularization/)
- **Week 5**: [Data Structures - Lists and Dictionaries](./ITEC5025-WEEK5-Chatbot-Data-Structures/) ⭐ (Current)

## 👨‍💻 Author

**Shruti Malik**  
ITEC5025 - Information Technology Fundamentals  


## 📝 License

This project is created for educational purposes as part of ITEC5025 coursework.

---

**Note**: For detailed documentation, setup instructions, and code examples, see the [Week 5 Project README](./ITEC5025-WEEK5-Chatbot-Data-Structures/README.md).
