import fitz  # PyMuPDF
import os

def extract_text_from_pdf(file_path):
    """Extract text from PDF files"""
    try:
        doc = fitz.open(file_path)
        text = ""
        for page in doc:
            text += page.get_text()
        return text
    except Exception as e:
        print(f"⚠ Error reading PDF {file_path}: {e}")
        return ""

def extract_text_from_markdown(file_path):
    """Extract text from markdown files"""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            return f.read()
    except Exception as e:
        print(f"⚠ Error reading markdown {file_path}: {e}")
        return ""

def load_policies(policy_dir="policies"):
    """Load all policy documents from the policies folder"""
    texts = []
    
    # Check if policies folder exists
    if not os.path.exists(policy_dir):
        print(f"⚠ Policies folder '{policy_dir}' not found. Creating it...")
        os.makedirs(policy_dir)
        return texts
    
    # Get list of files
    files = os.listdir(policy_dir)
    
    if not files:
        print(f"⚠ No files found in '{policy_dir}' folder")
        return texts
    
    print(f"Found {len(files)} files in policies folder")
    
    for filename in files:
        filepath = os.path.join(policy_dir, filename)
        
        if os.path.isfile(filepath):
            if filename.endswith(".pdf"):
                print(f"  Loading PDF: {filename}")
                text = extract_text_from_pdf(filepath)
                if text:
                    texts.append(text)
            elif filename.endswith(".md") or filename.endswith(".txt"):
                print(f"  Loading Markdown/Text: {filename}")
                text = extract_text_from_markdown(filepath)
                if text:
                    texts.append(text)
            else:
                print(f"  Skipping unsupported file: {filename}")
    
    return texts
