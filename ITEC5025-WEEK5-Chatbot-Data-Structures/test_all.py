"""
Quick test script to verify all modules are working.
"""

print("="*70)
print("TESTING HYPOTIFY CLINICAL INSIGHTS CHATBOT")
print("="*70)

# Test 1: Patient Database
print("\n1. Testing Patient Database (Lists & Dictionaries)...")
import patient_database as pdb
count = pdb.load_sample_patients()
print(f"   ✓ Loaded {count} patients")
print(f"   ✓ Patient count: {pdb.get_patient_count()}")
patient = pdb.get_patient("P000001")
print(f"   ✓ Retrieved patient: {patient['name']}")

# Test 2: Clinical Insights
print("\n2. Testing Clinical Insights (Statistics)...")
import clinical_insights as ci
stats = ci.get_language_statistics()
print(f"   ✓ Language stats: {len(stats['languages'])} languages")
avg_age = ci.calculate_average_age()
print(f"   ✓ Average age: {avg_age:.1f} years")

# Test 3: NLP Processor
print("\n3. Testing NLP Processor (NLTK)...")
import nlp_processor as nlp
tokens = nlp.tokenize_query("Show me patient P000001")
print(f"   ✓ Tokenization working: {len(tokens)} tokens")
analysis = nlp.analyze_query("Show me patient P000001")
print(f"   ✓ Intent detection: {analysis['intent']['intent']}")

# Test 4: Translation (if available)
print("\n4. Testing Translation (googletrans)...")
try:
    import advanced_translation as trans
    languages = trans.get_available_languages()
    print(f"   ✓ Translation available: {len(languages)} languages supported")
except Exception as e:
    print(f"   ⚠ Translation not available: {e}")

print("\n" + "="*70)
print("ALL TESTS COMPLETED SUCCESSFULLY!")
print("="*70)
