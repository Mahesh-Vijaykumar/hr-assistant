from firebase_config import log_interaction

# Test logging
test_query = "How many leaves do I get?"
test_response = "You get 12 days of annual leave per year."

try:
    log_interaction(test_query, test_response)
    print("✓ Firebase connection successful!")
    print("✓ Log entry created in Firestore")
except Exception as e:
    print(f"✗ Error: {e}")
