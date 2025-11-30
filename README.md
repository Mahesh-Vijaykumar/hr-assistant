# HR Assistant Agent 👩‍💼

A Retrieval-Augmented Generation (RAG) based HR Assistant that helps employees get instant answers to HR-related questions using your organization's policy documents. Built with Streamlit, LangChain, and ChromaDB.

## 📋 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Technology Stack](#technology-stack)
- [Project Structure](#project-structure)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Configuration](#configuration)
- [Running the Application](#running-the-application)
- [Usage](#usage)
- [Troubleshooting](#troubleshooting)
- [Contributing](#contributing)
- [License](#license)

## 🎯 Overview

The HR Assistant Agent is an intelligent chatbot that leverages RAG (Retrieval-Augmented Generation) technology to answer employee questions about HR policies, leave policies, benefits, working hours, and more. The system:

1. **Loads** HR policy documents from markdown/PDF files
2. **Processes** and chunks them into manageable pieces
3. **Creates embeddings** using local HuggingFace models (no API calls needed)
4. **Stores** them in a ChromaDB vector database
5. **Retrieves** relevant context when questions are asked
6. **Generates** accurate answers using OpenAI's GPT models
7. **Logs** interactions to Firebase for analytics

## ✨ Features

- 🤖 **AI-Powered Q&A**: Get instant, accurate answers to HR questions
- 📄 **Multiple Document Support**: Supports PDF and Markdown files
- 🔍 **Semantic Search**: Uses embeddings for intelligent document retrieval
- 💾 **Local Embeddings**: Uses HuggingFace models locally (no API costs for embeddings)
- 🔄 **Persistent Storage**: ChromaDB stores vector embeddings locally
- 📊 **Interaction Logging**: All queries are logged to Firebase for analytics
- 🎨 **User-Friendly UI**: Clean Streamlit interface
- ⚡ **Fast Retrieval**: Optimized vector search with configurable result count

## 🛠 Technology Stack

- **Frontend**: Streamlit
- **LLM Framework**: LangChain
- **Vector Database**: ChromaDB
- **Embeddings**: HuggingFace Sentence Transformers (local)
- **LLM**: OpenAI GPT-3.5-turbo (for answer generation)
- **Document Processing**: PyMuPDF, pdfplumber
- **Logging**: Firebase Admin SDK

## 📁 Project Structure

```
hr-assistant-agent/
├── app.py                      # Main Streamlit application
├── embeddings.py               # Script to create vector embeddings
├── firebase_config.py          # Firebase configuration and logging
├── requirements.txt            # Python dependencies
├── .gitignore                  # Git ignore file
├── README.md                   # This file
│
├── policies/                   # HR policy documents
│   ├── leave_policy.md
│   ├── working_hours.md
│   └── benefits.md
│
├── utils/                      # Utility modules
│   ├── doc_loader.py          # Document loading and processing
│   └── vector_store.py        # Vector database operations
│
└── .chromadb/                  # ChromaDB database (created after running embeddings.py)
```

## 📦 Prerequisites

Before you begin, ensure you have the following installed:

- **Python 3.8+** (Python 3.12 recommended)
- **pip** (Python package installer)
- **Git** (for cloning the repository)
- **OpenAI API Key** (for LLM inference)
- **Firebase Project** (optional, for logging interactions)

## 🚀 Installation

### Step 1: Clone the Repository

```bash
git clone https://github.com/Mahesh-Vijaykumar/hr-assistant.git
cd hr-assistant-agent
```

### Step 2: Create a Virtual Environment

It's recommended to use a virtual environment to isolate project dependencies:

```bash
# Create virtual environment
python3 -m venv venu

# Activate virtual environment
# On Linux/Mac:
source venu/bin/activate

# On Windows:
venu\Scripts\activate
```

### Step 3: Install Dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

This will install all required packages:
- `streamlit` - Web application framework
- `langchain` - LLM application framework
- `langchain-openai` - OpenAI integration
- `langchain-community` - Community integrations
- `chromadb` - Vector database
- `openai` - OpenAI API client
- `firebase-admin` - Firebase Admin SDK
- `pymupdf` - PDF processing
- `pdfplumber` - PDF text extraction
- `sentence-transformers` - Local embeddings

### Step 4: Set Up Environment Variables

Set your OpenAI API key as an environment variable:

```bash
# Linux/Mac
export OPENAI_API_KEY='your-openai-api-key-here'

# Windows (PowerShell)
$env:OPENAI_API_KEY='your-openai-api-key-here'

# Windows (Command Prompt)
set OPENAI_API_KEY=your-openai-api-key-here
```

**To make it persistent** (optional), add it to your shell profile:

```bash
# Linux/Mac - Add to ~/.bashrc or ~/.zshrc
echo 'export OPENAI_API_KEY="your-openai-api-key-here"' >> ~/.bashrc
source ~/.bashrc
```

## ⚙️ Configuration

### 1. Firebase Configuration (Optional)

If you want to log interactions to Firebase:

1. Go to [Firebase Console](https://console.firebase.google.com/)
2. Create a new project or use an existing one
3. Enable Firestore Database
4. Generate a service account key:
   - Project Settings → Service Accounts → Generate New Private Key
   - Download the JSON file
5. Place the JSON file in the project root directory
6. Update `firebase_config.py` with the path to your JSON file:

```python
cred = credentials.Certificate("path-to-your-firebase-key.json")
```

### 2. Add HR Policy Documents

Place your HR policy documents in the `policies/` directory:

- Supported formats: `.md`, `.txt`, `.pdf`
- Each file should contain relevant HR policy information
- Example files:
  - `leave_policy.md` - Leave policies, vacation days, sick leave
  - `working_hours.md` - Working hours, flex time, remote work
  - `benefits.md` - Employee benefits, insurance, perks

### 3. Adjust Retrieval Parameters (Optional)

In `app.py`, you can modify:
- `search_kwargs={"k": 3}` - Number of document chunks to retrieve (default: 3)
- `temperature=0` - LLM temperature for more deterministic responses
- `model="gpt-3.5-turbo"` - Change to "gpt-4" for better quality (higher cost)

## 🏃 Running the Application

### Step 1: Create Vector Embeddings

Before running the app, you need to process your policy documents and create embeddings:

```bash
# Make sure your virtual environment is activated
source venu/bin/activate  # Linux/Mac
# or
venu\Scripts\activate     # Windows

# Run the embeddings script
python3 embeddings.py
```

This will:
- Load all documents from the `policies/` directory
- Split them into text chunks (500 characters with 50 character overlap)
- Generate embeddings using HuggingFace's `all-MiniLM-L6-v2` model
- Store everything in `.chromadb/` directory

**Expected output:**
```
Loading policies...
Found 3 files in policies folder
  Loading Markdown/Text: leave_policy.md
  Loading Markdown/Text: working_hours.md
  Loading Markdown/Text: benefits.md
Loaded 3 documents
Total text chunks created: 24
✓ Vector store created and persisted to disk.
```

### Step 2: Launch the Streamlit App

```bash
streamlit run app.py
```

The app will open in your default web browser at `http://localhost:8501`

**Note:** If you need to stop the server, press `Ctrl+C` in the terminal.

## 💡 Usage

### Using the Web Interface

1. **Open the Application**: The app opens automatically in your browser
2. **Ask Questions**: Type your HR-related question in the input field
   - Example: "How many vacation days do I get?"
   - Example: "What are the working hours?"
   - Example: "Tell me about health insurance benefits"
3. **View Answers**: The AI will retrieve relevant information from your policy documents and generate an answer
4. **Ask Follow-ups**: Continue asking questions to explore different topics

### Example Questions

- "What is the leave policy?"
- "How do I apply for vacation time?"
- "What are the company's working hours?"
- "What benefits are available to employees?"
- "Can I work remotely?"
- "What is the sick leave policy?"

### Understanding the Output

- The system retrieves the **most relevant chunks** from your policy documents
- It uses these chunks as **context** to generate accurate answers
- Answers are generated using GPT-3.5-turbo, ensuring natural language responses
- All interactions are logged to Firebase (if configured)

## 🔧 Troubleshooting

### Issue: "OPENAI_API_KEY environment variable is not set"

**Solution:**
```bash
export OPENAI_API_KEY='your-api-key-here'
# Or add it to your shell profile as shown in the installation section
```

### Issue: "ModuleNotFoundError: No module named 'langchain'"

**Solution:**
- Make sure your virtual environment is activated
- Reinstall dependencies: `pip install -r requirements.txt`

### Issue: "Rate limit error (429)" from OpenAI

**Solutions:**
1. Check your OpenAI account billing and quota
2. Add payment method if needed
3. Wait a few minutes before retrying
4. Consider upgrading your OpenAI plan

**Note:** The embeddings use local models, so they don't count against your OpenAI quota. Only answer generation uses the API.

### Issue: "Vector store not found" or "No policy documents found"

**Solution:**
1. Make sure you've run `python3 embeddings.py` first
2. Verify documents exist in the `policies/` directory
3. Check that documents are in supported formats (`.md`, `.txt`, `.pdf`)

### Issue: Firebase connection errors

**Solution:**
1. Check that your Firebase JSON key file path is correct in `firebase_config.py`
2. Verify the JSON file has proper permissions
3. Ensure Firestore is enabled in your Firebase project
4. If not using Firebase, the app will still work (just won't log interactions)

### Issue: Slow embedding generation on first run

**Solution:**
- The HuggingFace model is downloaded on first use (~80MB)
- Subsequent runs will be faster as the model is cached
- Consider using GPU if available (change `device: 'cpu'` to `device: 'cuda'` in `utils/vector_store.py`)

## 🎨 Customization

### Change Embedding Model

Edit `utils/vector_store.py`:

```python
return HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-mpnet-base-v2",  # Larger, more accurate
    # or
    model_name="sentence-transformers/all-MiniLM-L6-v2",   # Smaller, faster
)
```

### Adjust Chunk Size

Edit `embeddings.py`:

```python
splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,      # Increase for longer contexts
    chunk_overlap=50     # Increase for better continuity
)
```

### Change LLM Model

Edit `app.py`:

```python
llm = ChatOpenAI(
    temperature=0,
    model="gpt-4"  # More accurate but more expensive
)
```

## 📝 Adding New Documents

1. Add your document to the `policies/` directory
2. Re-run `python3 embeddings.py` to update the vector store
3. The new documents will be automatically included in searches

## 🔒 Security Notes

- **Never commit** your OpenAI API key or Firebase credentials to version control
- Use environment variables for sensitive information
- The `.gitignore` file excludes sensitive files
- Keep your Firebase service account key secure

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is open source and available under the MIT License.

## 👤 Author

**Mahesh Vijaykumar**

- GitHub: [@Mahesh-Vijaykumar](https://github.com/Mahesh-Vijaykumar)
- Repository: [hr-assistant](https://github.com/Mahesh-Vijaykumar/hr-assistant)

## 🙏 Acknowledgments

- Built with [Streamlit](https://streamlit.io/)
- Powered by [LangChain](https://www.langchain.com/)
- Uses [HuggingFace](https://huggingface.co/) for embeddings
- Vector storage by [ChromaDB](https://www.trychroma.com/)

---

**Need Help?** Open an issue on GitHub or check the troubleshooting section above.
