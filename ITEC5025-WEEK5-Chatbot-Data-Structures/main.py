"""
Hypotify Clinical Insights Chatbot - Main Application
=====================================================
Week 5 Assignment: Data Structures (Lists and Dictionaries)

This chatbot demonstrates:
1. ✅ LISTS for storing patient collections
2. ✅ DICTIONARIES for structured patient data
3. ✅ ITERATION through data structures
4. ✅ CRUD operations (Create, Read, Update, Delete)
5. ✅ Advanced features: Translation (googletrans), NLP (NLTK), ML-ready (TensorFlow)

Author: Hypotify EMR Team
Date: 2026-02-08
"""

# Import all modules
import patient_database as pdb
import clinical_insights as insights
import advanced_translation as translator
import nlp_processor as nlp
from utils import print_colored, clear_screen
import medical_terms

# ============================================================================
# GLOBAL STATE - Demonstrates Module-Level Variables
# ============================================================================

# BOOLEAN FLAG: Tracks if chatbot is running
# SIGNIFICANCE: Shows boolean data type for control flow
chatbot_running = False


# ============================================================================
# INITIALIZATION FUNCTION
# ============================================================================

def initialize_chatbot():
    """
    Initialize the chatbot and load patient data.
    
    SIGNIFICANCE:
    - Demonstrates function that sets up data structures
    - Calls patient_database.load_sample_patients() which populates LISTS and DICTS
    - Shows initialization pattern
    
    Returns:
        bool: True if successful, False otherwise
    """
    try:
        # LOAD PATIENT DATA: Populates global PATIENTS list and PATIENT_INDEX dict
        # SIGNIFICANCE: Shows how data structures are initialized
        patient_count = pdb.load_sample_patients()
        
        print_colored(f"✓ Loaded {patient_count} patients into database", "green")
        print_colored("✓ Patient database ready (Lists and Dictionaries initialized)", "green")
        
        return True
    except Exception as e:
        print_colored(f"✗ Error initializing chatbot: {e}", "red")
        return False


# ============================================================================
# PATIENT COMMAND HANDLERS - Demonstrate CRUD Operations
# ============================================================================

def process_patient_command(arguments):
    """
    Handle patient-related commands.
    
    SIGNIFICANCE:
    - Demonstrates COMMAND ROUTING using conditionals
    - Shows different operations on LISTS and DICTIONARIES
    - Implements CRUD operations
    
    Parameters:
        arguments (str): Command arguments
    
    Returns:
        str: Response message
    """
    args = arguments.strip().split()
    
    if not args:
        return "Usage: patient <id> | patients list | patients language <lang> | patients add | patients update <id> | patients delete <id> | patients count"
    
    # COMMAND: View single patient
    # SIGNIFICANCE: Demonstrates DICTIONARY LOOKUP
    if len(args) == 1 and args[0].startswith('P'):
        patient_id = args[0].upper()
        patient = pdb.get_patient(patient_id)
        
        if patient:
            # FORMAT PATIENT DATA: String formatting with dictionary values
            # SIGNIFICANCE: Shows how to access and display dict data
            response = f"\n✓ Patient {patient_id}\n"
            response += f"   Name: {patient['name']}\n"
            response += f"   Gender: {patient['gender']}\n"
            response += f"   DOB: {patient['dob']}\n"
            response += f"   Race: {patient['race']}\n"
            response += f"   Language: {patient['language']}\n"
            response += f"   Marital Status: {patient.get('marital_status', 'Unknown')}\n"
            response += f"   Poverty %: {patient.get('poverty_percentage', 0):.2f}%"
            return response
        else:
            return f"✗ Patient {patient_id} not found"
    
    # COMMAND: List all patients
    # SIGNIFICANCE: Demonstrates LIST ITERATION
    elif args[0] == 'list':
        all_patients = pdb.get_all_patients()
        
        if not all_patients:
            return "No patients in database"
        
        # BUILD RESPONSE using LIST ITERATION
        # SIGNIFICANCE: Shows for loop over list
        response = f"\n✓ All Patients ({len(all_patients)} total):\n"
        for i, patient in enumerate(all_patients, 1):
            response += f"   {i}. {patient['patient_id']}: {patient['name']} ({patient['language']})\n"
        
        return response
    
    # COMMAND: Filter by language
    # SIGNIFICANCE: Demonstrates LIST FILTERING
    elif args[0] == 'language' and len(args) > 1:
        language = ' '.join(args[1:])
        matching_patients = insights.get_patients_by_language(language)
        
        if not matching_patients:
            return f"No patients found who speak {language}"
        
        # DISPLAY FILTERED RESULTS
        response = f"\n✓ Found {len(matching_patients)} patients who speak {language}:\n"
        for i, patient in enumerate(matching_patients, 1):
            response += f"   {i}. {patient['patient_id']}: {patient['name']} (DOB: {patient['dob']})\n"
        
        return response
    
    # COMMAND: Count patients
    # SIGNIFICANCE: Demonstrates len() on LIST
    elif args[0] == 'count':
        count = pdb.get_patient_count()
        return f"✓ Total patients in database: {count}"
    
    # COMMAND: Add patient
    # SIGNIFICANCE: Demonstrates LIST APPEND and DICT ASSIGNMENT
    elif args[0] == 'add':
        return handle_add_patient()
    
    # COMMAND: Update patient
    # SIGNIFICANCE: Demonstrates DICTIONARY UPDATE
    elif args[0] == 'update' and len(args) > 1:
        patient_id = args[1].upper()
        return handle_update_patient(patient_id)
    
    # COMMAND: Delete patient
    # SIGNIFICANCE: Demonstrates LIST REMOVE and DICT DELETE
    elif args[0] == 'delete' and len(args) > 1:
        patient_id = args[1].upper()
        success, message = pdb.delete_patient(patient_id)
        return f"{'✓' if success else '✗'} {message}"
    
    else:
        return "Invalid patient command. Type 'help' for available commands."


def handle_add_patient():
    """
    Interactive patient addition.
    
    SIGNIFICANCE:
    - Demonstrates DICTIONARY CREATION from user input
    - Shows LIST APPEND operation
    - Implements CREATE operation of CRUD
    
    Returns:
        str: Success or error message
    """
    print_colored("\n--- Add New Patient ---", "cyan")
    
    # COLLECT USER INPUT: Build dictionary from inputs
    # SIGNIFICANCE: Shows how to construct a dictionary incrementally
    patient_data = {}
    
    try:
        patient_data['name'] = input("Patient name: ").strip()
        patient_data['gender'] = input("Gender (Male/Female/Other): ").strip()
        patient_data['dob'] = input("Date of birth (YYYY-MM-DD): ").strip()
        patient_data['race'] = input("Race/Ethnicity: ").strip()
        patient_data['language'] = input("Language: ").strip()
        patient_data['marital_status'] = input("Marital status (optional): ").strip() or "Unknown"
        
        poverty_input = input("Poverty percentage (optional): ").strip()
        patient_data['poverty_percentage'] = float(poverty_input) if poverty_input else 0.0
        
        # ADD TO DATABASE: Calls function that appends to list and updates dict
        # SIGNIFICANCE: Demonstrates CRUD CREATE operation
        success, patient_id, message = pdb.add_patient(patient_data)
        
        return f"{'✓' if success else '✗'} {message}"
        
    except Exception as e:
        return f"✗ Error adding patient: {e}"


def handle_update_patient(patient_id):
    """
    Interactive patient update.
    
    SIGNIFICANCE:
    - Demonstrates DICTIONARY UPDATE operation
    - Shows how to modify existing dict values
    - Implements UPDATE operation of CRUD
    
    Parameters:
        patient_id (str): ID of patient to update
    
    Returns:
        str: Success or error message
    """
    # CHECK if patient exists
    patient = pdb.get_patient(patient_id)
    if not patient:
        return f"✗ Patient {patient_id} not found"
    
    print_colored(f"\n--- Update Patient {patient_id} ---", "cyan")
    print_colored("Leave blank to keep current value", "yellow")
    
    # BUILD UPDATES DICTIONARY
    # SIGNIFICANCE: Shows conditional dictionary building
    updates = {}
    
    new_language = input(f"Language (current: {patient['language']}): ").strip()
    if new_language:
        updates['language'] = new_language
    
    new_marital = input(f"Marital status (current: {patient.get('marital_status', 'Unknown')}): ").strip()
    if new_marital:
        updates['marital_status'] = new_marital
    
    if not updates:
        return "No updates provided"
    
    # APPLY UPDATES: Modifies dictionary values
    # SIGNIFICANCE: Demonstrates CRUD UPDATE operation
    success, message = pdb.update_patient(patient_id, updates)
    return f"{'✓' if success else '✗'} {message}"


# ============================================================================
# INSIGHTS COMMAND HANDLERS - Demonstrate Statistics and Aggregation
# ============================================================================

def process_insights_command(arguments):
    """
    Handle clinical insights commands.
    
    SIGNIFICANCE:
    - Demonstrates DICTIONARY operations for statistics
    - Shows LIST ITERATION for calculations
    - Displays aggregated data
    
    Parameters:
        arguments (str): Command arguments
    
    Returns:
        str: Insights report
    """
    args = arguments.strip().split()
    
    if not args:
        return "Usage: insights language | insights age | insights gender | insights race | insights poverty"
    
    # COMMAND: Language distribution
    # SIGNIFICANCE: Demonstrates DICTIONARY for counting and percentages
    if args[0] == 'language':
        stats = insights.get_language_statistics()
        
        response = f"\nℹ Language Distribution ({stats['total_patients']} total patients):\n"
        
        # ITERATE through dictionary items
        # SIGNIFICANCE: Shows dict.items() iteration
        for language, data in stats['languages'].items():
            response += f"   {language}: {data['count']} patients ({data['percentage']:.1f}%)\n"
        
        return response
    
    # COMMAND: Age statistics
    # SIGNIFICANCE: Demonstrates arithmetic operations on list data
    elif args[0] == 'age':
        avg_age = insights.calculate_average_age()
        age_dist = insights.get_age_distribution()
        
        response = f"\nℹ Age Statistics:\n"
        response += f"   Average age: {avg_age:.1f} years\n\n"
        response += "   Age Distribution:\n"
        
        # DISPLAY DICTIONARY data
        for age_range, count in age_dist.items():
            response += f"      {age_range}: {count} patients\n"
        
        return response
    
    # COMMAND: Gender distribution
    elif args[0] == 'gender':
        stats = insights.get_gender_statistics()
        
        response = f"\nℹ Gender Distribution:\n"
        for gender, data in stats['genders'].items():
            response += f"   {gender}: {data['count']} patients ({data['percentage']:.1f}%)\n"
        
        return response
    
    # COMMAND: Race distribution
    elif args[0] == 'race':
        stats = insights.get_race_statistics()
        
        response = f"\nℹ Race/Ethnicity Distribution:\n"
        for race, data in stats['races'].items():
            response += f"   {race}: {data['count']} patients ({data['percentage']:.1f}%)\n"
        
        return response
    
    # COMMAND: Poverty analysis
    elif args[0] == 'poverty':
        avg_poverty = insights.calculate_average_poverty_percentage()
        high_poverty = insights.get_high_poverty_patients(15.0)
        
        response = f"\nℹ Poverty Analysis:\n"
        response += f"   Average poverty percentage: {avg_poverty:.2f}%\n"
        response += f"   Patients above 15% poverty threshold: {len(high_poverty)}\n"
        
        return response
    
    else:
        return "Invalid insights command. Options: language, age, gender, race, poverty"


# ============================================================================
# TRANSLATION COMMAND HANDLERS - Demonstrate API Integration
# ============================================================================

def process_translate_command(arguments):
    """
    Handle translation commands using googletrans.
    
    SIGNIFICANCE:
    - Demonstrates external API integration
    - Shows DICTIONARY for translation results
    - Implements error handling
    
    Parameters:
        arguments (str): Translation command and text
    
    Returns:
        str: Translation result
    """
    if not arguments:
        return "Usage: translate \"<text>\" to <language> | translate detect \"<text>\" | translate patient <id> to <language>"
    
    # COMMAND: Detect language
    if arguments.startswith('detect'):
        # EXTRACT TEXT: String manipulation
        text_match = arguments[7:].strip().strip('"')
        
        if not text_match:
            return "Please provide text to detect"
        
        # CALL DETECTION FUNCTION: Returns dictionary
        result = translator.auto_detect_language(text_match)
        
        if result['success']:
            return f"ℹ Detected Language: {result['name']} ({result['code']})"
        else:
            return f"✗ Detection failed: {result.get('error', 'Unknown error')}"
    
    # COMMAND: Translate patient record
    elif 'patient' in arguments.lower():
        parts = arguments.split()
        if len(parts) < 4:
            return "Usage: translate patient <id> to <language>"
        
        patient_id = parts[1].upper()
        target_lang = parts[3]
        
        patient = pdb.get_patient(patient_id)
        if not patient:
            return f"✗ Patient {patient_id} not found"
        
        # TRANSLATE PATIENT DATA: Dictionary transformation
        translated = translator.translate_patient_data(patient, target_lang)
        
        response = f"\n✓ Patient {patient_id} (Translated to {target_lang}):\n"
        response += f"   Name: {translated['name']}\n"
        response += f"   Gender: {translated['gender']}\n"
        response += f"   Race: {translated['race']}\n"
        response += f"   Language: {translated['language']}\n"
        
        return response
    
    # COMMAND: Translate text
    elif ' to ' in arguments:
        # PARSE COMMAND: String splitting
        parts = arguments.split(' to ')
        if len(parts) != 2:
            return "Invalid format. Use: translate \"text\" to language"
        
        text = parts[0].strip().strip('"')
        target_lang = parts[1].strip()
        
        # GET LANGUAGE CODE: Dictionary lookup
        lang_code = translator.get_language_code(target_lang)
        if not lang_code:
            lang_code = target_lang  # Assume it's already a code
        
        # PERFORM TRANSLATION: API call returning dictionary
        result = translator.translate_text(text, dest_language=lang_code)
        
        if result['success']:
            response = f"\n✓ Translation:\n"
            response += f"   Original: \"{result['original']}\"\n"
            response += f"   Translated ({result['dest_lang']}): \"{result['translated']}\"\n"
            if 'detected_lang' in result:
                response += f"   Detected source: {result['detected_lang']}\n"
            return response
        else:
            return f"✗ Translation failed: {result.get('error', 'Unknown error')}"
    
    else:
        return "Invalid translate command. Type 'help' for usage."


# ============================================================================
# HELP COMMAND - Display Available Commands
# ============================================================================

def show_help():
    """
    Display all available commands.
    
    SIGNIFICANCE:
    - Shows comprehensive command list
    - Demonstrates multi-line string formatting
    
    Returns:
        str: Help text
    """
    help_text = """
╔══════════════════════════════════════════════════════════════════╗
║          HYPOTIFY CLINICAL INSIGHTS CHATBOT - COMMANDS           ║
╚══════════════════════════════════════════════════════════════════╝

📊 PATIENT DATABASE COMMANDS (Lists & Dictionaries):
   patient <id>                  - View patient details
   patients list                 - List all patients (iteration demo)
   patients language <lang>      - Filter by language (list filtering)
   patients add                  - Add new patient (list append)
   patients update <id>          - Update patient (dict update)
   patients delete <id>          - Delete patient (list/dict remove)
   patients count                - Count total patients

📈 CLINICAL INSIGHTS COMMANDS (Statistics & Aggregation):
   insights language             - Language distribution stats
   insights age                  - Age statistics and distribution
   insights gender               - Gender distribution
   insights race                 - Race/ethnicity distribution
   insights poverty              - Poverty analysis

🌐 TRANSLATION COMMANDS (Google Translate API):
   translate "text" to <lang>    - Translate text to target language
   translate detect "text"       - Auto-detect language
   translate patient <id> to <lang> - Translate patient record

💬 MEDICAL TERMS (Week 4 Feature):
   medical <term> in <language>  - Translate medical term

🔧 SYSTEM COMMANDS:
   help                          - Show this help message
   clear                         - Clear screen
   exit / quit                   - Exit chatbot

💡 Examples:
   patient P000001
   patients language Spanish
   insights age
   translate "Hello" to spanish
   translate patient P000001 to french
"""
    return help_text


# ============================================================================
# MAIN CHATBOT LOOP - Command Processing
# ============================================================================

def run_chatbot():
    """
    Main chatbot loop - processes user commands.
    
    SIGNIFICANCE:
    - Demonstrates WHILE LOOP for continuous operation
    - Shows COMMAND ROUTING with if/elif/else
    - Implements main program control flow
    - Uses NLP for enhanced command understanding
    """
    global chatbot_running
    
    # DISPLAY WELCOME MESSAGE
    clear_screen()
    print_colored("╔══════════════════════════════════════════════════════════════════╗", "cyan")
    print_colored("║     HYPOTIFY CLINICAL INSIGHTS CHATBOT - WEEK 5 ASSIGNMENT       ║", "cyan")
    print_colored("║          Data Structures: Lists and Dictionaries                 ║", "cyan")
    print_colored("╚══════════════════════════════════════════════════════════════════╝", "cyan")
    print()
    
    # INITIALIZE: Load patient data into lists and dictionaries
    if not initialize_chatbot():
        print_colored("Failed to initialize chatbot. Exiting.", "red")
        return
    
    print()
    print_colored("Type 'help' for available commands", "yellow")
    print()
    
    # SET RUNNING FLAG: Boolean variable
    chatbot_running = True
    
    # MAIN LOOP: While loop for continuous operation
    # SIGNIFICANCE: Demonstrates loop control with boolean flag
    while chatbot_running:
        try:
            # GET USER INPUT
            user_input = input("\n🤖 You: ").strip()
            
            if not user_input:
                continue
            
            # PARSE COMMAND: Split into command and arguments
            # SIGNIFICANCE: String manipulation
            parts = user_input.split(maxsplit=1)
            command = parts[0].lower()
            arguments = parts[1] if len(parts) > 1 else ""
            
            # COMMAND ROUTING: if/elif/else chain
            # SIGNIFICANCE: Demonstrates conditional logic
            
            if command in ['exit', 'quit']:
                chatbot_running = False
                print_colored("\n👋 Goodbye! Thank you for using Hypotify Clinical Insights Chatbot.", "cyan")
                break
            
            elif command == 'help':
                print(show_help())
            
            elif command == 'clear':
                clear_screen()
            
            elif command == 'patient' or (command == 'patients' and arguments):
                response = process_patient_command(arguments if command == 'patients' else user_input[8:])
                print_colored(response, "green")
            
            elif command == 'insights':
                response = process_insights_command(arguments)
                print_colored(response, "blue")
            
            elif command == 'translate':
                response = process_translate_command(arguments)
                print_colored(response, "magenta")
            
            elif command == 'medical':
                # Use Week 4 medical terms module
                response = medical_terms.get_medical_translation(arguments, "spanish")
                print_colored(f"Medical term translation: {response}", "cyan")
            
            else:
                # TRY NLP PROCESSING: Use NLTK to understand command
                analysis = nlp.analyze_query(user_input)
                intent = analysis['intent']['intent']
                
                if intent == 'view_patient' and analysis['patient_id']:
                    response = process_patient_command(analysis['patient_id'])
                    print_colored(response, "green")
                elif intent == 'list_patients':
                    response = process_patient_command('list')
                    print_colored(response, "green")
                else:
                    print_colored(f"❓ Unknown command: '{command}'. Type 'help' for available commands.", "yellow")
        
        except KeyboardInterrupt:
            print()
            chatbot_running = False
            print_colored("\n👋 Chatbot interrupted. Goodbye!", "cyan")
        except Exception as e:
            print_colored(f"\n✗ Error: {e}", "red")
            print_colored("Type 'help' for available commands", "yellow")


# ============================================================================
# PROGRAM ENTRY POINT
# ============================================================================

if __name__ == "__main__":
    """
    Main entry point for the chatbot application.
    
    SIGNIFICANCE:
    - Standard Python pattern for executable scripts
    - Ensures code only runs when script is executed directly
    """
    run_chatbot()
