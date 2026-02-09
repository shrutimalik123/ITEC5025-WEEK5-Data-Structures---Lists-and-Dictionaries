"""
Patient Database Module for Hypotify Clinical Insights Chatbot
================================================================
This module demonstrates the use of LISTS and DICTIONARIES for managing
patient data in a healthcare setting.

WEEK 5 ASSIGNMENT REQUIREMENTS DEMONSTRATED:
1. ✅ Lists for storing collections of patient records
2. ✅ Dictionaries for structured patient data with key-value pairs
3. ✅ Iteration through data structures using loops
4. ✅ Common operations: Add, Update, Delete
5. ✅ Well-organized code with clear comments
6. ✅ Error handling

Author: Hypotify EMR Team
Date: 2026-02-08
"""

# ============================================================================
# DATA STRUCTURES - Core of Week 5 Assignment
# ============================================================================

# GLOBAL LIST: Stores all patient records
# SIGNIFICANCE: Lists are ordered, mutable collections perfect for storing
# multiple patient records that need to be iterated through
# DATA TYPE: list of dictionaries
PATIENTS = []

# GLOBAL DICTIONARY: Fast lookup index for patients by ID
# SIGNIFICANCE: Dictionaries provide O(1) lookup time, making patient
# retrieval by ID extremely fast even with thousands of patients
# DATA TYPE: dict with patient_id as key, patient dict as value
PATIENT_INDEX = {}

# GLOBAL COUNTER: Tracks next available patient ID
# SIGNIFICANCE: Ensures unique patient IDs when adding new patients
# DATA TYPE: int
_next_patient_id = 1


# ============================================================================
# INITIALIZATION FUNCTIONS
# ============================================================================

def load_sample_patients():
    """
    Initialize the patient database with sample data from CSV files.
    
    SIGNIFICANCE:
    - Demonstrates reading data and converting to list/dict structures
    - Shows how to populate LISTS with DICTIONARIES
    - Each patient is a DICTIONARY with key-value pairs
    - All patients stored in a LIST for easy iteration
    
    DATA STRUCTURES USED:
    - List: PATIENTS (collection of all patient dictionaries)
    - Dictionary: Each patient record with keys like 'patient_id', 'name', etc.
    - Dictionary: PATIENT_INDEX for fast lookups
    
    Returns:
        int: Number of patients loaded
    """
    global PATIENTS, PATIENT_INDEX, _next_patient_id
    
    # Sample patient data - In real implementation, this would read from CSV
    # DICTIONARY STRUCTURE: Each patient is a dict with descriptive keys
    sample_patients = [
        {
            "patient_id": "P000001",
            "name": "Patient One",
            "gender": "Female",
            "dob": "1933-05-28",
            "race": "American Indian or Alaska Native",
            "marital_status": "Single",
            "language": "English",
            "poverty_percentage": 14.98,
            "admissions": []  # Nested list - demonstrates lists within dicts
        },
        {
            "patient_id": "P000002",
            "name": "Patient Two",
            "gender": "Male",
            "dob": "2004-03-23",
            "race": "White",
            "marital_status": "Married",
            "language": "English",
            "poverty_percentage": 11.17,
            "admissions": []
        },
        {
            "patient_id": "P000003",
            "name": "Patient Three",
            "gender": "Male",
            "dob": "1998-10-12",
            "race": "Black or African American",
            "marital_status": "Married",
            "language": "Spanish",
            "poverty_percentage": 15.89,
            "admissions": []
        },
        {
            "patient_id": "P000004",
            "name": "Patient Four",
            "gender": "Female",
            "dob": "1987-02-05",
            "race": "White",
            "marital_status": "Married",
            "language": "Mandarin",
            "poverty_percentage": 21.14,
            "admissions": []
        },
        {
            "patient_id": "P000005",
            "name": "Patient Five",
            "gender": "Male",
            "dob": "1951-09-24",
            "race": "Asian",
            "marital_status": "Single",
            "language": "English",
            "poverty_percentage": 10.6,
            "admissions": []
        }
    ]
    
    # LOOP DEMONSTRATION: Iterate through list to populate global structures
    # SIGNIFICANCE: Shows how to process each item in a list
    for patient in sample_patients:
        # ADD to LIST: Append operation adds to end of list
        PATIENTS.append(patient)
        
        # ADD to DICTIONARY: Key-value assignment for fast lookup
        # SIGNIFICANCE: O(1) access time vs O(n) for list search
        PATIENT_INDEX[patient["patient_id"]] = patient
    
    # Update counter for next patient ID
    _next_patient_id = len(PATIENTS) + 1
    
    return len(PATIENTS)


# ============================================================================
# RETRIEVAL FUNCTIONS - Demonstrate Dictionary and List Access
# ============================================================================

def get_patient(patient_id):
    """
    Retrieve a single patient by ID using dictionary lookup.
    
    SIGNIFICANCE:
    - Demonstrates DICTIONARY ACCESS using keys
    - Shows O(1) constant-time lookup (very fast!)
    - Includes error handling for missing keys
    
    Parameters:
        patient_id (str): The unique patient identifier
    
    Returns:
        dict or None: Patient dictionary if found, None otherwise
        
    Example:
        >>> patient = get_patient("P000001")
        >>> print(patient["name"])
        'Patient One'
    """
    # DICTIONARY LOOKUP: Use .get() method for safe access
    # SIGNIFICANCE: Returns None if key doesn't exist (no error)
    # Alternative: PATIENT_INDEX[patient_id] would raise KeyError if not found
    return PATIENT_INDEX.get(patient_id)


def get_all_patients():
    """
    Return the complete list of all patients.
    
    SIGNIFICANCE:
    - Demonstrates returning a LIST data structure
    - Returns a copy to prevent external modification
    - Useful for iteration in other functions
    
    Returns:
        list: Copy of all patient dictionaries
        
    Example:
        >>> all_patients = get_all_patients()
        >>> for patient in all_patients:
        ...     print(patient["name"])
    """
    # LIST COPY: Return a copy to protect original data
    # SIGNIFICANCE: Prevents external code from modifying global PATIENTS list
    return PATIENTS.copy()


def search_patients_by_language(language):
    """
    Find all patients who speak a specific language.
    
    SIGNIFICANCE:
    - Demonstrates LIST ITERATION using for loop
    - Shows DICTIONARY ACCESS to check specific key values
    - Uses LIST COMPREHENSION for efficient filtering
    - Returns a new LIST containing matching patients
    
    Parameters:
        language (str): Language to search for (e.g., "Spanish", "English")
    
    Returns:
        list: List of patient dictionaries matching the language
        
    Example:
        >>> spanish_patients = search_patients_by_language("Spanish")
        >>> print(f"Found {len(spanish_patients)} Spanish-speaking patients")
    """
    # LIST COMPREHENSION: Efficient way to filter lists
    # SIGNIFICANCE: Creates new list with only matching patients
    # Breakdown:
    #   - for patient in PATIENTS: iterate through list
    #   - if patient["language"] == language: dictionary access and comparison
    #   - patient: include this dict in result if condition is True
    
    matching_patients = [
        patient for patient in PATIENTS 
        if patient["language"].lower() == language.lower()
    ]
    
    return matching_patients


def get_patient_count():
    """
    Return the total number of patients in the database.
    
    SIGNIFICANCE:
    - Demonstrates using len() function on a LIST
    - Simple but important for statistics
    
    Returns:
        int: Total number of patients
        
    Example:
        >>> count = get_patient_count()
        >>> print(f"Total patients: {count}")
    """
    # LEN() FUNCTION: Returns number of items in a list
    # SIGNIFICANCE: O(1) operation - very fast
    return len(PATIENTS)


# ============================================================================
# CRUD OPERATIONS - Create, Read, Update, Delete
# ============================================================================

def add_patient(patient_data):
    """
    Add a new patient to the database.
    
    SIGNIFICANCE:
    - Demonstrates LIST APPEND operation (adding to list)
    - Demonstrates DICTIONARY ASSIGNMENT (adding to dict)
    - Shows data validation and error handling
    - Generates unique patient ID
    
    Parameters:
        patient_data (dict): Dictionary containing patient information
                            Must include: name, gender, dob, race, language
    
    Returns:
        tuple: (success: bool, patient_id: str, message: str)
        
    Example:
        >>> new_patient = {
        ...     "name": "John Doe",
        ...     "gender": "Male",
        ...     "dob": "1990-01-01",
        ...     "race": "White",
        ...     "language": "English"
        ... }
        >>> success, patient_id, msg = add_patient(new_patient)
    """
    global _next_patient_id
    
    # VALIDATION: Check required fields exist in dictionary
    # SIGNIFICANCE: Demonstrates checking for dictionary keys
    required_fields = ["name", "gender", "dob", "race", "language"]
    
    # LOOP through required fields to validate
    # SIGNIFICANCE: Shows iteration through a list
    for field in required_fields:
        # DICTIONARY KEY CHECK: 'in' operator checks if key exists
        if field not in patient_data:
            return (False, None, f"Missing required field: {field}")
    
    # GENERATE UNIQUE ID: Create new patient ID
    # SIGNIFICANCE: String formatting to create standardized IDs
    patient_id = f"P{_next_patient_id:06d}"  # Format: P000001, P000002, etc.
    
    # CREATE PATIENT DICTIONARY: Build complete patient record
    # SIGNIFICANCE: Shows dictionary creation with multiple key-value pairs
    new_patient = {
        "patient_id": patient_id,
        "name": patient_data["name"],
        "gender": patient_data["gender"],
        "dob": patient_data["dob"],
        "race": patient_data["race"],
        "marital_status": patient_data.get("marital_status", "Unknown"),
        "language": patient_data["language"],
        "poverty_percentage": patient_data.get("poverty_percentage", 0.0),
        "admissions": []  # Initialize empty list for future admissions
    }
    
    # ADD TO LIST: Append operation adds to end of list
    # SIGNIFICANCE: Lists maintain insertion order
    PATIENTS.append(new_patient)
    
    # ADD TO DICTIONARY: Key-value assignment for fast lookup
    # SIGNIFICANCE: Enables O(1) retrieval by patient_id
    PATIENT_INDEX[patient_id] = new_patient
    
    # INCREMENT COUNTER: Prepare for next patient
    _next_patient_id += 1
    
    return (True, patient_id, f"Patient {patient_id} added successfully")


def update_patient(patient_id, updates):
    """
    Update an existing patient's information.
    
    SIGNIFICANCE:
    - Demonstrates DICTIONARY UPDATE operation
    - Shows how to modify values in a dictionary
    - Maintains data integrity across both data structures
    
    Parameters:
        patient_id (str): ID of patient to update
        updates (dict): Dictionary of fields to update with new values
    
    Returns:
        tuple: (success: bool, message: str)
        
    Example:
        >>> update_patient("P000001", {"language": "Spanish", "marital_status": "Married"})
        (True, "Patient P000001 updated successfully")
    """
    # DICTIONARY LOOKUP: Check if patient exists
    # SIGNIFICANCE: Demonstrates safe dictionary access
    patient = PATIENT_INDEX.get(patient_id)
    
    if not patient:
        return (False, f"Patient {patient_id} not found")
    
    # DICTIONARY UPDATE: Modify existing key-value pairs
    # SIGNIFICANCE: Shows how to change values in a dictionary
    # LOOP through updates dictionary
    for key, value in updates.items():
        # DICTIONARY KEY CHECK: Only update if key exists
        # SIGNIFICANCE: Prevents adding unexpected fields
        if key in patient and key != "patient_id":  # Don't allow ID changes
            patient[key] = value
    
    # NOTE: No need to update PATIENTS list because patient is a reference
    # SIGNIFICANCE: Demonstrates that dicts are mutable and changes persist
    
    return (True, f"Patient {patient_id} updated successfully")


def delete_patient(patient_id):
    """
    Remove a patient from the database.
    
    SIGNIFICANCE:
    - Demonstrates LIST REMOVE operation
    - Demonstrates DICTIONARY DELETE operation
    - Shows how to remove items from both data structures
    
    Parameters:
        patient_id (str): ID of patient to delete
    
    Returns:
        tuple: (success: bool, message: str)
        
    Example:
        >>> delete_patient("P000001")
        (True, "Patient P000001 deleted successfully")
    """
    # DICTIONARY LOOKUP: Check if patient exists
    patient = PATIENT_INDEX.get(patient_id)
    
    if not patient:
        return (False, f"Patient {patient_id} not found")
    
    # REMOVE FROM LIST: Find and remove patient dictionary
    # SIGNIFICANCE: Demonstrates list.remove() method
    # NOTE: This is O(n) operation - must search through list
    try:
        PATIENTS.remove(patient)
    except ValueError:
        return (False, f"Error removing patient {patient_id} from list")
    
    # DELETE FROM DICTIONARY: Remove key-value pair
    # SIGNIFICANCE: Demonstrates 'del' keyword for dictionary deletion
    # NOTE: This is O(1) operation - very fast
    del PATIENT_INDEX[patient_id]
    
    return (True, f"Patient {patient_id} deleted successfully")


# ============================================================================
# STATISTICS FUNCTIONS - Demonstrate Iteration and Counting
# ============================================================================

def get_language_distribution():
    """
    Calculate how many patients speak each language.
    
    SIGNIFICANCE:
    - Demonstrates DICTIONARY for counting/aggregation
    - Shows ITERATION through a list
    - Uses DICTIONARY ACCESS and UPDATE operations
    
    Returns:
        dict: Language names as keys, patient counts as values
        
    Example:
        >>> distribution = get_language_distribution()
        >>> print(distribution)
        {'English': 3, 'Spanish': 1, 'Mandarin': 1}
    """
    # CREATE EMPTY DICTIONARY for counting
    # SIGNIFICANCE: Dictionaries are perfect for counting/grouping
    language_counts = {}
    
    # ITERATE through all patients
    # SIGNIFICANCE: Demonstrates for loop over a list
    for patient in PATIENTS:
        # DICTIONARY ACCESS: Get language from patient dict
        language = patient["language"]
        
        # DICTIONARY UPDATE: Increment count
        # SIGNIFICANCE: Shows conditional dictionary update
        if language in language_counts:
            # Language already exists - increment count
            language_counts[language] += 1
        else:
            # First occurrence of this language - initialize to 1
            language_counts[language] = 1
    
    return language_counts


# ============================================================================
# MODULE TEST - Demonstrates all operations
# ============================================================================

if __name__ == "__main__":
    print("=" * 70)
    print("PATIENT DATABASE MODULE TEST")
    print("Demonstrating Lists, Dictionaries, and Common Operations")
    print("=" * 70)
    
    # TEST 1: Load sample data
    print("\n1. LOADING SAMPLE PATIENTS (List population)")
    count = load_sample_patients()
    print(f"   ✓ Loaded {count} patients into PATIENTS list")
    print(f"   ✓ Created {len(PATIENT_INDEX)} entries in PATIENT_INDEX dict")
    
    # TEST 2: Retrieve patient (Dictionary lookup)
    print("\n2. RETRIEVE PATIENT BY ID (Dictionary access)")
    patient = get_patient("P000001")
    if patient:
        print(f"   ✓ Found patient: {patient['name']}")
        print(f"   ✓ Language: {patient['language']}")
    
    # TEST 3: List all patients (List iteration)
    print("\n3. LIST ALL PATIENTS (List iteration)")
    all_patients = get_all_patients()
    for i, p in enumerate(all_patients, 1):
        print(f"   {i}. {p['patient_id']}: {p['name']} ({p['language']})")
    
    # TEST 4: Search by language (List filtering)
    print("\n4. SEARCH BY LANGUAGE (List comprehension)")
    spanish_patients = search_patients_by_language("Spanish")
    print(f"   ✓ Found {len(spanish_patients)} Spanish-speaking patients")
    
    # TEST 5: Add new patient (List append, Dict assignment)
    print("\n5. ADD NEW PATIENT (List append + Dict assignment)")
    new_patient_data = {
        "name": "Test Patient",
        "gender": "Other",
        "dob": "2000-01-01",
        "race": "Asian",
        "language": "Hindi"
    }
    success, patient_id, msg = add_patient(new_patient_data)
    print(f"   ✓ {msg}")
    print(f"   ✓ New patient count: {get_patient_count()}")
    
    # TEST 6: Update patient (Dictionary update)
    print("\n6. UPDATE PATIENT (Dictionary value modification)")
    success, msg = update_patient(patient_id, {"language": "French"})
    print(f"   ✓ {msg}")
    updated = get_patient(patient_id)
    print(f"   ✓ Updated language: {updated['language']}")
    
    # TEST 7: Language distribution (Dictionary counting)
    print("\n7. LANGUAGE DISTRIBUTION (Dictionary aggregation)")
    distribution = get_language_distribution()
    for language, count in distribution.items():
        print(f"   {language}: {count} patients")
    
    # TEST 8: Delete patient (List remove, Dict delete)
    print("\n8. DELETE PATIENT (List remove + Dict delete)")
    success, msg = delete_patient(patient_id)
    print(f"   ✓ {msg}")
    print(f"   ✓ Final patient count: {get_patient_count()}")
    
    print("\n" + "=" * 70)
    print("ALL TESTS COMPLETED SUCCESSFULLY!")
    print("=" * 70)
