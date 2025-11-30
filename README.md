# HR Assistant Agent

## Setup Instructions

1. Fill `policies` directory with your HR PDFs/markdown docs.
2. Update `firebase_config.py` with your Firebase Admin SDK path.
3. Install requirements:
   pip install -r requirements.txt
4. Run `python embeddings.py` to build the vector DB.
5. Launch Streamlit app:
   streamlit run app.py
