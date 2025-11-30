import firebase_admin
from firebase_admin import credentials, firestore

cred = credentials.Certificate("hr-assistant-agent-5036f-firebase-adminsdk-fbsvc-5afbb64fca.json")
firebase_admin.initialize_app(cred)
db = firestore.client()

def log_interaction(user_query, bot_response):
    doc_ref = db.collection('hr_assistant_logs').document()
    doc_ref.set({
        'query': user_query,
        'response': bot_response,
        'timestamp': firestore.SERVER_TIMESTAMP
    })
