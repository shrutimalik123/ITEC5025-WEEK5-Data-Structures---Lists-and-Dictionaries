"""
Clinical Insights Module for Hypotify Clinical Insights Chatbot
================================================================
This module provides analytics and insights from patient data using
advanced data structure operations.

WEEK 5 ASSIGNMENT REQUIREMENTS DEMONSTRATED:
1. ✅ Complex LIST ITERATION with filtering and aggregation
2. ✅ DICTIONARY operations for counting and statistics
3. ✅ Nested data structures (lists within dictionaries)
4. ✅ Mathematical operations on collected data
5. ✅ Real-world clinical analytics use cases

Author: Hypotify EMR Team
Date: 2026-02-08
"""

from datetime import datetime, timedelta
import patient_database as pdb


# ============================================================================
# PATIENT FILTERING FUNCTIONS - Demonstrate List Comprehension
# ============================================================================

def get_patients_by_language(language):
    """
    Get all patients who speak a specific language.
    
    SIGNIFICANCE:
    - Demonstrates LIST COMPREHENSION for filtering
    - Shows DICTIONARY ACCESS within iteration
    - Returns filtered LIST of patient dictionaries
    
    This is a wrapper around patient_database.search_patients_by_language()
    but demonstrates the concept clearly.
    
    Parameters:
        language (str): Language to filter by
    
    Returns:
        list: Patient dictionaries matching the language
        
    Example:
        >>> spanish_patients = get_patients_by_language("Spanish")
        >>> print(f"Found {len(spanish_patients)} patients")
    """
    # GET ALL PATIENTS: Returns a list
    all_patients = pdb.get_all_patients()
    
    # LIST COMPREHENSION: Filter list based on condition
    # SIGNIFICANCE: Concise way to create new list from existing list
    # Breakdown:
    #   - for patient in all_patients: iterate through each dict in list
    #   - if patient["language"].lower() == language.lower(): filter condition
    #   - patient: include this dict if condition is True
    
    matching_patients = [
        patient for patient in all_patients
        if patient["language"].lower() == language.lower()
    ]
    
    return matching_patients


def get_patients_by_gender(gender):
    """
    Get all patients of a specific gender.
    
    SIGNIFICANCE:
    - Another example of LIST FILTERING
    - Demonstrates reusable pattern for different criteria
    
    Parameters:
        gender (str): Gender to filter by (Male, Female, Other)
    
    Returns:
        list: Patient dictionaries matching the gender
    """
    all_patients = pdb.get_all_patients()
    
    # LIST COMPREHENSION with different filter criterion
    return [
        patient for patient in all_patients
        if patient["gender"].lower() == gender.lower()
    ]


def get_patients_by_race(race):
    """
    Get all patients of a specific race/ethnicity.
    
    SIGNIFICANCE:
    - Demonstrates LIST FILTERING by another attribute
    - Shows flexibility of list comprehension pattern
    
    Parameters:
        race (str): Race/ethnicity to filter by
    
    Returns:
        list: Patient dictionaries matching the race
    """
    all_patients = pdb.get_all_patients()
    
    return [
        patient for patient in all_patients
        if patient["race"].lower() == race.lower()
    ]


# ============================================================================
# STATISTICAL ANALYSIS FUNCTIONS - Demonstrate Counting and Aggregation
# ============================================================================

def get_language_statistics():
    """
    Calculate comprehensive language distribution statistics.
    
    SIGNIFICANCE:
    - Demonstrates DICTIONARY for counting and aggregation
    - Shows ITERATION through lists
    - Calculates percentages using arithmetic operations
    - Returns structured data as DICTIONARY
    
    Returns:
        dict: Statistics with structure:
              {
                  'total_patients': int,
                  'languages': {
                      'English': {'count': int, 'percentage': float},
                      'Spanish': {'count': int, 'percentage': float},
                      ...
                  }
              }
              
    Example:
        >>> stats = get_language_statistics()
        >>> for lang, data in stats['languages'].items():
        ...     print(f"{lang}: {data['count']} ({data['percentage']:.1f}%)")
    """
    # GET TOTAL COUNT: Use len() on list
    total_patients = pdb.get_patient_count()
    
    if total_patients == 0:
        return {'total_patients': 0, 'languages': {}}
    
    # GET LANGUAGE DISTRIBUTION: Returns dictionary of counts
    # SIGNIFICANCE: Reusing existing function that demonstrates dict counting
    language_counts = pdb.get_language_distribution()
    
    # CREATE NESTED DICTIONARY: Dictionary containing dictionaries
    # SIGNIFICANCE: Shows complex data structure for organized information
    language_stats = {}
    
    # ITERATE through dictionary items
    # SIGNIFICANCE: Demonstrates .items() method for dict iteration
    for language, count in language_counts.items():
        # CALCULATE PERCENTAGE: Arithmetic operation on collected data
        # SIGNIFICANCE: Shows practical use of aggregated data
        percentage = (count / total_patients) * 100
        
        # CREATE NESTED DICT: Each language has its own dict of stats
        language_stats[language] = {
            'count': count,
            'percentage': percentage
        }
    
    # RETURN STRUCTURED DATA: Dictionary with nested dictionaries
    return {
        'total_patients': total_patients,
        'languages': language_stats
    }


def get_gender_statistics():
    """
    Calculate gender distribution statistics.
    
    SIGNIFICANCE:
    - Similar to language stats but for different attribute
    - Demonstrates reusable pattern for statistical analysis
    - Uses DICTIONARY for counting
    
    Returns:
        dict: Gender distribution statistics
    """
    all_patients = pdb.get_all_patients()
    total_patients = len(all_patients)
    
    if total_patients == 0:
        return {'total_patients': 0, 'genders': {}}
    
    # CREATE COUNTING DICTIONARY
    # SIGNIFICANCE: Empty dict that will be populated through iteration
    gender_counts = {}
    
    # ITERATE and COUNT
    # SIGNIFICANCE: Manual counting demonstrates dict update operations
    for patient in all_patients:
        gender = patient["gender"]
        
        # DICTIONARY UPDATE: Increment or initialize
        if gender in gender_counts:
            gender_counts[gender] += 1
        else:
            gender_counts[gender] = 1
    
    # BUILD STATISTICS DICTIONARY
    gender_stats = {}
    for gender, count in gender_counts.items():
        percentage = (count / total_patients) * 100
        gender_stats[gender] = {
            'count': count,
            'percentage': percentage
        }
    
    return {
        'total_patients': total_patients,
        'genders': gender_stats
    }


def get_race_statistics():
    """
    Calculate race/ethnicity distribution statistics.
    
    SIGNIFICANCE:
    - Another example of the counting pattern
    - Shows how same technique applies to different data
    
    Returns:
        dict: Race distribution statistics
    """
    all_patients = pdb.get_all_patients()
    total_patients = len(all_patients)
    
    if total_patients == 0:
        return {'total_patients': 0, 'races': {}}
    
    # COUNTING DICTIONARY pattern
    race_counts = {}
    
    for patient in all_patients:
        race = patient["race"]
        race_counts[race] = race_counts.get(race, 0) + 1
        # NOTE: Using .get() with default value - more concise than if/else
    
    # BUILD STATISTICS
    race_stats = {}
    for race, count in race_counts.items():
        percentage = (count / total_patients) * 100
        race_stats[race] = {
            'count': count,
            'percentage': percentage
        }
    
    return {
        'total_patients': total_patients,
        'races': race_stats
    }


# ============================================================================
# AGE CALCULATION FUNCTIONS - Demonstrate Date Operations
# ============================================================================

def calculate_age(dob_string):
    """
    Calculate age from date of birth string.
    
    SIGNIFICANCE:
    - Demonstrates string parsing and date calculations
    - Helper function for age-related analytics
    
    Parameters:
        dob_string (str): Date of birth in format "YYYY-MM-DD"
    
    Returns:
        int: Age in years
    """
    try:
        # PARSE DATE STRING: Convert string to datetime object
        dob = datetime.strptime(dob_string, "%Y-%m-%d")
        today = datetime.now()
        
        # CALCULATE AGE: Date arithmetic
        age = today.year - dob.year
        
        # ADJUST for birthday not yet occurred this year
        if today.month < dob.month or (today.month == dob.month and today.day < dob.day):
            age -= 1
        
        return age
    except:
        return 0


def calculate_average_age():
    """
    Calculate the average age of all patients.
    
    SIGNIFICANCE:
    - Demonstrates LIST ITERATION with calculations
    - Shows ACCUMULATION pattern (sum and count)
    - Uses arithmetic operations on collected data
    
    Returns:
        float: Average age in years, or 0 if no patients
        
    Example:
        >>> avg_age = calculate_average_age()
        >>> print(f"Average patient age: {avg_age:.1f} years")
    """
    all_patients = pdb.get_all_patients()
    
    if len(all_patients) == 0:
        return 0.0
    
    # ACCUMULATOR PATTERN: Sum ages while iterating
    # SIGNIFICANCE: Common pattern for calculating totals
    total_age = 0
    
    # ITERATE through list and accumulate
    for patient in all_patients:
        age = calculate_age(patient["dob"])
        total_age += age  # Accumulate sum
    
    # CALCULATE AVERAGE: Division operation
    # SIGNIFICANCE: Shows practical use of accumulated data
    average_age = total_age / len(all_patients)
    
    return average_age


def get_age_distribution():
    """
    Group patients into age ranges.
    
    SIGNIFICANCE:
    - Demonstrates DICTIONARY for grouping/categorization
    - Shows CONDITIONAL LOGIC within iteration
    - Creates age range categories
    
    Returns:
        dict: Age ranges as keys, patient counts as values
              Example: {'0-18': 5, '19-35': 12, '36-50': 8, ...}
    """
    all_patients = pdb.get_all_patients()
    
    # DEFINE AGE RANGES: List of tuples
    # SIGNIFICANCE: Shows how to structure category definitions
    age_ranges = [
        ('0-18', 0, 18),
        ('19-35', 19, 35),
        ('36-50', 36, 50),
        ('51-65', 51, 65),
        ('66-80', 66, 80),
        ('81+', 81, 200)
    ]
    
    # INITIALIZE COUNTING DICTIONARY
    # SIGNIFICANCE: Pre-populate dict with all categories set to 0
    distribution = {label: 0 for label, _, _ in age_ranges}
    # NOTE: Dictionary comprehension - creates dict from list
    
    # ITERATE and CATEGORIZE
    for patient in all_patients:
        age = calculate_age(patient["dob"])
        
        # FIND APPROPRIATE RANGE: Nested iteration
        # SIGNIFICANCE: Shows how to categorize data into ranges
        for label, min_age, max_age in age_ranges:
            if min_age <= age <= max_age:
                distribution[label] += 1
                break  # Found the range, no need to check others
    
    return distribution


# ============================================================================
# POVERTY ANALYSIS FUNCTIONS - Demonstrate Numeric Operations
# ============================================================================

def calculate_average_poverty_percentage():
    """
    Calculate average poverty percentage across all patients.
    
    SIGNIFICANCE:
    - Demonstrates ACCUMULATION of numeric values
    - Shows LIST ITERATION with arithmetic operations
    
    Returns:
        float: Average poverty percentage
    """
    all_patients = pdb.get_all_patients()
    
    if len(all_patients) == 0:
        return 0.0
    
    # ACCUMULATE POVERTY PERCENTAGES
    total_poverty = 0.0
    
    for patient in all_patients:
        # DICTIONARY ACCESS: Get numeric value
        total_poverty += patient.get("poverty_percentage", 0.0)
    
    # CALCULATE AVERAGE
    return total_poverty / len(all_patients)


def get_high_poverty_patients(threshold=15.0):
    """
    Find patients with poverty percentage above threshold.
    
    SIGNIFICANCE:
    - Demonstrates LIST FILTERING with numeric comparison
    - Shows practical use case for identifying at-risk patients
    
    Parameters:
        threshold (float): Poverty percentage threshold (default 15%)
    
    Returns:
        list: Patient dictionaries with poverty above threshold
    """
    all_patients = pdb.get_all_patients()
    
    # LIST COMPREHENSION with numeric comparison
    # SIGNIFICANCE: Filter based on numeric criteria
    high_poverty = [
        patient for patient in all_patients
        if patient.get("poverty_percentage", 0.0) > threshold
    ]
    
    return high_poverty


# ============================================================================
# SUMMARY REPORT FUNCTION - Combines Multiple Insights
# ============================================================================

def generate_patient_summary_report():
    """
    Generate a comprehensive summary report of all patients.
    
    SIGNIFICANCE:
    - Demonstrates combining multiple data structure operations
    - Shows how to build complex reports from simple functions
    - Returns DICTIONARY with nested structure
    
    Returns:
        dict: Comprehensive report with all statistics
    """
    # CALL MULTIPLE FUNCTIONS: Each returns different insights
    # SIGNIFICANCE: Shows modular approach to building complex reports
    
    report = {
        'total_patients': pdb.get_patient_count(),
        'language_stats': get_language_statistics(),
        'gender_stats': get_gender_statistics(),
        'race_stats': get_race_statistics(),
        'average_age': calculate_average_age(),
        'age_distribution': get_age_distribution(),
        'average_poverty': calculate_average_poverty_percentage(),
        'high_poverty_count': len(get_high_poverty_patients())
    }
    
    return report


# ============================================================================
# MODULE TEST - Demonstrates all analytics functions
# ============================================================================

if __name__ == "__main__":
    print("=" * 70)
    print("CLINICAL INSIGHTS MODULE TEST")
    print("Demonstrating Advanced List and Dictionary Operations")
    print("=" * 70)
    
    # Initialize patient database
    print("\nInitializing patient database...")
    pdb.load_sample_patients()
    print(f"✓ Loaded {pdb.get_patient_count()} patients")
    
    # TEST 1: Language filtering
    print("\n1. LANGUAGE FILTERING (List comprehension)")
    spanish_patients = get_patients_by_language("Spanish")
    print(f"   ✓ Spanish-speaking patients: {len(spanish_patients)}")
    for patient in spanish_patients:
        print(f"      - {patient['patient_id']}: {patient['name']}")
    
    # TEST 2: Language statistics
    print("\n2. LANGUAGE STATISTICS (Dictionary aggregation)")
    lang_stats = get_language_statistics()
    print(f"   Total patients: {lang_stats['total_patients']}")
    for language, stats in lang_stats['languages'].items():
        print(f"   {language}: {stats['count']} patients ({stats['percentage']:.1f}%)")
    
    # TEST 3: Gender statistics
    print("\n3. GENDER STATISTICS (Dictionary counting)")
    gender_stats = get_gender_statistics()
    for gender, stats in gender_stats['genders'].items():
        print(f"   {gender}: {stats['count']} patients ({stats['percentage']:.1f}%)")
    
    # TEST 4: Age calculations
    print("\n4. AGE CALCULATIONS (Arithmetic operations)")
    avg_age = calculate_average_age()
    print(f"   ✓ Average patient age: {avg_age:.1f} years")
    
    # TEST 5: Age distribution
    print("\n5. AGE DISTRIBUTION (Categorization)")
    age_dist = get_age_distribution()
    for age_range, count in age_dist.items():
        print(f"   {age_range}: {count} patients")
    
    # TEST 6: Poverty analysis
    print("\n6. POVERTY ANALYSIS (Numeric filtering)")
    avg_poverty = calculate_average_poverty_percentage()
    print(f"   ✓ Average poverty percentage: {avg_poverty:.2f}%")
    high_poverty = get_high_poverty_patients(15.0)
    print(f"   ✓ Patients above 15% poverty: {len(high_poverty)}")
    
    # TEST 7: Comprehensive report
    print("\n7. COMPREHENSIVE REPORT (Combined operations)")
    report = generate_patient_summary_report()
    print(f"   ✓ Generated report with {len(report)} categories")
    print(f"   ✓ Total patients: {report['total_patients']}")
    print(f"   ✓ Average age: {report['average_age']:.1f} years")
    
    print("\n" + "=" * 70)
    print("ALL CLINICAL INSIGHTS TESTS COMPLETED SUCCESSFULLY!")
    print("=" * 70)
