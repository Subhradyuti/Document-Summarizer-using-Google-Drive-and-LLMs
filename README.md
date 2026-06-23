# 📄 Document Summarizer using Google Drive and LLMs

An AI-powered web application that integrates with **Google Drive** to automatically fetch documents (PDF, DOCX, TXT), extract text, and generate **bullet-point summaries** using **Large Language Models (LLMs)** - powered by Groq's Llama 3.3 70B.

Built to demonstrate seamless Google Drive API integration, OAuth2 authentication, and fast LLM-powered document processing.

---

## 👨‍💻 Author

**Subhradyuti**

- GitHub: [@Subhradyuti](https://github.com/Subhradyuti)
- Project Repository: [Document-Summarizer-using-Google-Drive-and-LLMs](https://github.com/Subhradyuti/Document-Summarizer-using-Google-Drive-and-LLMs)

---

## 🚀 Features

✅ **Google OAuth2 Authentication** - Secure login with Google account  
✅ **Native Drive Folder Selection** - Browse and select folders using Google Picker API  
✅ **Automatic File Discovery** - System fetches PDF/DOCX/TXT files from selected folder  
✅ **AI-Powered Bullet Point Summaries** - Generate 5-10 key points using LLMs (Groq Llama 3.3 70B)  
✅ **Modern Web Interface** - Responsive UI with real-time processing updates  
✅ **Clickable Google Drive Links** - Direct links to original files  
✅ **CSV Export** - Download all summaries as a structured CSV report  
✅ **No Manual Uploads** - Works directly with existing Google Drive folders  
✅ **Ultra-Fast Processing** - 750+ tokens/second with Groq's LPU  

---

## 🎯 Application Flow

### **High-Level User Journey**

```
┌─────────────────────────────────────────────────────────────────────┐
│                         USER JOURNEY                                │
└─────────────────────────────────────────────────────────────────────┘

Step 1: Login                Step 2: Select Folder         Step 3: View Results
┌──────────┐                 ┌──────────┐                  ┌──────────┐
│  Click   │                 │  Browse  │                  │  Read    │
│  "Sign   │  ──────────>    │  Google  │  ──────────>     │ Bullet   │
│  in with │                 │  Drive   │                  │ Point    │
│  Google" │                 │ Folders  │                  │Summaries │
└──────────┘                 └──────────┘                  └──────────┘
     │                            │                              │
     │                            │                              │
     ▼                            ▼                              ▼
  Grant                       Select                        Download
Permissions                   Folder                          CSV
```

### **Detailed Flow Diagram**

```
┌──────────────────────────────────────────────────────────────────────────┐
│                        COMPLETE WORKFLOW                                 │
└──────────────────────────────────────────────────────────────────────────┘

    👤 User Opens Browser
         │
         ▼
    ┌─────────────────────┐
    │  http://localhost   │
    │       :8000         │
    └─────────┬───────────┘
              │
              ▼
    ┌──────────────────────────────────────┐
    │   🎨 Landing Page Loads              │
    │   • Three-step interface             │
    │   • Modern dark theme                │
    │   • "Sign in with Google" button     │
    └──────────────┬───────────────────────┘
                   │
                   │ User clicks "Sign in"
                   ▼
    ┌──────────────────────────────────────┐
    │   🔐 Google OAuth Popup              │
    │   • Select Google account            │
    │   • Review permissions               │
    │   • Grant Drive access               │
    └──────────────┬───────────────────────┘
                   │
                   │ Authentication successful
                   ▼
    ┌──────────────────────────────────────┐
    │   ✅ Login Successful                │
    │   • "Logged in" message displayed    │
    │   • Folder picker button enabled     │
    └──────────────┬───────────────────────┘
                   │
                   │ User clicks "Choose Folder"
                   ▼
    ┌──────────────────────────────────────┐
    │   📁 Google Drive Picker Opens       │
    │   • Native Google Drive UI           │
    │   • Browse user's folders            │
    │   • Select target folder             │
    └──────────────┬───────────────────────┘
                   │
                   │ Folder selected
                   ▼
    ┌──────────────────────────────────────┐
    │   ⚙️ Backend Processing (Automatic)  │
    │   1. Fetch files (PDF/DOCX/TXT)      │
    │   2. Download each file              │
    │   3. Extract text content            │
    │   4. Send to Groq LLM                │
    │   5. Generate bullet points (5-10)   │
    │   6. Create CSV report               │
    └──────────────┬───────────────────────┘
                   │
                   │ Processing complete
                   ▼
    ┌──────────────────────────────────────┐
    │   📊 Results Displayed               │
    │   ┌────────────────────────────────┐ │
    │   │ 📄 File1.pdf  🔗 Open File    │ │
    │   │ • Key point 1                  │ │
    │   │ • Key point 2                  │ │
    │   │ • Key point 3                  │ │
    │   │ ...                            │ │
    │   │                                │ │
    │   │ 📄 File2.docx  🔗 Open File   │ │
    │   │ • Key point 1                  │ │
    │   │ • Key point 2                  │ │
    │   │ ...                            │ │
    │   └────────────────────────────────┘ │
    │   [Download CSV Report] button       │
    └──────────────┬───────────────────────┘
                   │
                   │ User clicks "Download CSV"
                   ▼
    ┌──────────────────────────────────────┐
    │   💾 CSV File Downloaded             │
    │   • document_summaries.csv           │
    │   • Contains: filename, link, summary│
    └──────────────────────────────────────┘
```

---

## 🖼️ Visual User Interface Flow

### **Step 1: Landing Page**

```
╔═══════════════════════════════════════════════════════════════╗
║    📄 Document Summarizer using Google Drive and LLMs        ║
║      Login • Select Folder • AI Summarization • Download      ║
╠═══════════════════════════════════════════════════════════════╣
║                                                               ║
║  ┌─────────────────────────────────────────────────────┐     ║
║  │ 1️⃣  Login with Google                              │     ║
║  │                                                      │     ║
║  │  [🔵 Sign in with Google]                           │     ║
║  │                                                      │     ║
║  └─────────────────────────────────────────────────────┘     ║
║                                                               ║
║  ┌─────────────────────────────────────────────────────┐     ║
║  │ 2️⃣  Select Google Drive Folder         (disabled)  │     ║
║  │                                                      │     ║
║  │  [📁 Choose Folder from Google Drive]               │     ║
║  │                                                      │     ║
║  └─────────────────────────────────────────────────────┘     ║
║                                                               ║
║  ┌─────────────────────────────────────────────────────┐     ║
║  │ 3️⃣  AI Generated Summaries                          │     ║
║  │                                                      │     ║
║  │  Login and select a folder to begin...              │     ║
║  │                                                      │     ║
║  └─────────────────────────────────────────────────────┘     ║
║                                                               ║
╚═══════════════════════════════════════════════════════════════╝
```

### **Step 2: After Login - Folder Selection**

```
╔═══════════════════════════════════════════════════════════════╗
║    📄 Document Summarizer using Google Drive and LLMs        ║
╠═══════════════════════════════════════════════════════════════╣
║                                                               ║
║  ┌─────────────────────────────────────────────────────┐     ║
║  │ 1️⃣  Login with Google                              │     ║
║  │                                                      │     ║
║  │  ✅ Logged in successfully                          │     ║
║  │                                                      │     ║
║  └─────────────────────────────────────────────────────┘     ║
║                                                               ║
║  ┌─────────────────────────────────────────────────────┐     ║
║  │ 2️⃣  Select Google Drive Folder         (ENABLED)   │     ║
║  │                                                      │     ║
║  │  [📁 Choose Folder from Google Drive] ◄── Click     │     ║
║  │                                                      │     ║
║  └─────────────────────────────────────────────────────┘     ║
║                                                               ║
║  ┌─────────────────────────────────────────────────────┐     ║
║  │ 3️⃣  AI Generated Summaries                          │     ║
║  │                                                      │     ║
║  │  Select a Google Drive folder to begin...           │     ║
║  │                                                      │     ║
║  └─────────────────────────────────────────────────────┘     ║
║                                                               ║
╚═══════════════════════════════════════════════════════════════╝
```

### **Step 3: Google Drive Picker (Popup)**

```
╔═══════════════════════════════════════════════════════════════╗
║  Select a folder from Google Drive                            ║
╠═══════════════════════════════════════════════════════════════╣
║                                                               ║
║  My Drive                                              🔍     ║
║  ├── 📁 Documents                                             ║
║  ├── 📁 Projects                                              ║
║  ├── 📁 Research Papers          ◄── User selects this       ║
║  ├── 📁 Work Files                                            ║
║  └── 📁 Personal                                              ║
║                                                               ║
║  Selected: Research Papers                                    ║
║                                                               ║
║                          [Cancel]  [Select] ◄── Click         ║
║                                                               ║
╚═══════════════════════════════════════════════════════════════╝
```

### **Step 4: Processing Documents**

```
╔═══════════════════════════════════════════════════════════════╗
║    📄 Document Summarizer using Google Drive and LLMs        ║
╠═══════════════════════════════════════════════════════════════╣
║                                                               ║
║  ┌─────────────────────────────────────────────────────┐     ║
║  │ 2️⃣  Select Google Drive Folder                     │     ║
║  │                                                      │     ║
║  │  Selected: Research Papers                          │     ║
║  │  ⚙️ Processing documents...                         │     ║
║  │                                                      │     ║
║  └─────────────────────────────────────────────────────┘     ║
║                                                               ║
║  ┌─────────────────────────────────────────────────────┐     ║
║  │ 3️⃣  AI Generated Summaries                          │     ║
║  │                                                      │     ║
║  │  🔄 Processing documents from folder...             │     ║
║  │                                                      │     ║
║  └─────────────────────────────────────────────────────┘     ║
║                                                               ║
╚═══════════════════════════════════════════════════════════════╝
```

### **Step 5: Results with Summaries**

```
╔═══════════════════════════════════════════════════════════════╗
║    📄 Document Summarizer using Google Drive and LLMs        ║
╠═══════════════════════════════════════════════════════════════╣
║                                                               ║
║  ┌─────────────────────────────────────────────────────┐     ║
║  │ 3️⃣  AI Generated Summaries     [⬇ Download CSV]   │     ║
║  │                                                      │     ║
║  │  1  📄 AI_Research_Paper.pdf  🔗 Open File          │     ║
║  │     • The paper introduces a novel framework for    │     ║
║  │       agentic AI systems with dual paradigms        │     ║
║  │     • Analysis of 90 studies reveals strategic      │     ║
║  │       choices between symbolic and neural systems   │     ║
║  │     • Symbolic systems dominate safety-critical     │     ║
║  │       domains requiring deterministic behavior      │     ║
║  │     • Neural systems excel in adaptive, data-rich   │     ║
║  │       environments with flexible decision-making    │     ║
║  │     • The framework provides clear analytical       │     ║
║  │       structure for classification and comparison   │     ║
║  │                                                      │     ║
║  │  2  📄 Leave_Policy.pdf  🔗 Open File               │     ║
║  │     • Company leave policy effective Jan 1, 2024    │     ║
║  │     • Outlines casual, sick, earned, maternity      │     ║
║  │       leave entitlements for all employees          │     ║
║  │     • Prescribed approval workflow and balance      │     ║
║  │       management procedures must be followed        │     ║
║  │     • Some leaves are encashable, others must be    │     ║
║  │       used within specified time periods            │     ║
║  │     • Regular compliance audits with 30-day notice  │     ║
║  │       for amendments to policy terms                │     ║
║  │                                                      │     ║
║  │  ✓ Processed 2 documents                            │     ║
║  └─────────────────────────────────────────────────────┘     ║
║                                                               ║
╚═══════════════════════════════════════════════════════════════╝
```

---

## 🔄 Behind-the-Scenes: Technical Flow

### **What Happens When User Selects a Folder**

```
┌────────────────────────────────────────────────────────────────┐
│                    TECHNICAL PROCESSING                        │
└────────────────────────────────────────────────────────────────┘

Browser                 FastAPI Backend           External APIs
   │                          │                          │
   │  POST /api/select-folder │                          │
   │  {folderId: "xyz123"}   │                          │
   ├─────────────────────────>│                          │
   │                          │                          │
   │                          │  List files in folder    │
   │                          ├─────────────────────────>│
   │                          │  Google Drive API        │
   │                          │<─────────────────────────┤
   │                          │  [file1, file2, file3]   │
   │                          │                          │
   │                          │  For each file:          │
   │                          │                          │
   │                          │  1. Download file        │
   │                          ├─────────────────────────>│
   │                          │<─────────────────────────┤
   │                          │  Binary content          │
   │                          │                          │
   │                          │  2. Extract text         │
   │                          │  (PyMuPDF/python-docx)   │
   │                          │  ✓ Text extracted        │
   │                          │                          │
   │                          │  3. Generate summary     │
   │                          ├─────────────────────────>│
   │                          │  Groq API (Llama 3.3)    │
   │                          │<─────────────────────────┤
   │                          │  Bullet points (5-10)    │
   │                          │                          │
   │                          │  4. Build Google Drive   │
   │                          │     link for file        │
   │                          │  ✓ Link created          │
   │                          │                          │
   │                          │  5. Generate CSV         │
   │                          │  (Pandas DataFrame)      │
   │                          │  ✓ CSV saved             │
   │                          │                          │
   │  JSON Response           │                          │
   │  {success: true,         │                          │
   │   summaries: [...]}      │                          │
   │<─────────────────────────┤                          │
   │                          │                          │
   │  Display in UI           │                          │
   │  ✓ Results shown         │                          │
   │                          │                          │
```

---

## 📊 Data Flow Visualization

### **From Document to Summary**

```
┌─────────────────────────────────────────────────────────────────┐
│                      DATA TRANSFORMATION                        │
└─────────────────────────────────────────────────────────────────┘

   📄 PDF/DOCX/TXT File
         │
         ▼
   ┌──────────────┐
   │ File Download│  ← Google Drive API
   └──────┬───────┘
          │
          ▼
   ┌──────────────────────────────┐
   │ Text Extraction              │
   │ • PDF → PyMuPDF (fitz)       │
   │ • DOCX → python-docx         │
   │ • TXT → UTF-8 decode         │
   └──────┬───────────────────────┘
          │
          ▼
   Raw Text (up to 12,000 chars)
   ┌────────────────────────────────────┐
   │ "The field of artificial           │
   │  intelligence is undergoing a      │
   │  paradigm shift towards agentic    │
   │  AI, which involves the            │
   │  development of autonomous         │
   │  systems..."                       │
   └──────┬─────────────────────────────┘
          │
          ▼
   ┌──────────────────────────────────┐
   │ Groq LLM Processing              │
   │ Model: Llama 3.3 70B             │
   │ Function: generate_summary       │
   │ Format: JSON with bullet points  │
   └──────┬───────────────────────────┘
          │
          ▼
   Structured Summary
   ┌────────────────────────────────────┐
   │ summary_points: [                  │
   │   "The paper introduces...",       │
   │   "Analysis of 90 studies...",     │
   │   "Symbolic systems dominate...",  │
   │   "Neural systems excel...",       │
   │   "The framework provides..."      │
   │ ]                                  │
   └──────┬─────────────────────────────┘
          │
          ▼
   ┌──────────────────────────────────┐
   │ Format as Bullet Points          │
   │ • Point 1                        │
   │ • Point 2                        │
   │ • Point 3                        │
   │ • Point 4                        │
   │ • Point 5                        │
   └──────┬─────────────────────────────┘
          │
          ▼
   ┌──────────────────────────────────┐
   │ Add Google Drive Link            │
   │ https://drive.google.com/        │
   │ file/d/{file_id}/view            │
   └──────┬─────────────────────────────┘
          │
          ▼
   ┌──────────────────────────────────┐
   │ Final Output                     │
   │ {                                │
   │   file_name: "document.pdf",     │
   │   file_link: "https://...",      │
   │   summary: "• Point 1\n• ...",   │
   │   status: "success"              │
   │ }                                │
   └──────────────────────────────────┘
          │
          ├──────┬──────────────┐
          │      │              │
          ▼      ▼              ▼
      Web UI   CSV File    Database
                                (future)
```

---

## 🧠 Tech Stack

| Layer               | Technology                     |
|---------------------|--------------------------------|
| **Backend**         | FastAPI (Python)               |
| **Authentication**  | Google OAuth2                  |
| **Cloud Storage**   | Google Drive API v3            |
| **Folder Selection**| Google Picker API              |
| **LLM Model**       | Groq API (Llama 3.3 70B)      |
| **PDF Parsing**     | PyMuPDF (fitz)                 |
| **DOCX Parsing**    | python-docx                    |
| **Frontend**        | HTML, Tailwind CSS, JavaScript |
| **CSV Export**      | Pandas                         |

---

## 📂 Project Structure

```
document-summarizer-gdrive-ai/
│
├── app/
│   ├── main.py                  # FastAPI routes & API endpoints
│   ├── config.py                # Configuration & environment variables
│   ├── services/
│   │   ├── drive_service.py     # Google Drive integration
│   │   ├── parser_service.py    # PDF/DOCX/TXT text extraction
│   │   ├── summary_service.py   # Groq LLM summarization
│   │   └── report_service.py    # CSV generation
│   ├── templates/
│   │   ├── base.html            # Base HTML template
│   │   └── index.html           # Main UI with Google Picker
│   └── credentials/
│       ├── credentials.json     # OAuth2 client secret (Git ignored)
│       └── token.json           # OAuth2 access token (Git ignored)
│
├── output/
│   └── summaries.csv            # Generated CSV report
│
├── .env                         # Environment variables (Git ignored)
├── .gitignore
├── requirements.txt             # Python dependencies
├── README.md                    # This file
├── SETUP_GUIDE.md               # Detailed setup instructions
├── GROQ_SETUP.md                # Groq API setup guide
└── APPLICATION_FLOW_DIAGRAM.md  # System architecture diagram
```

---

## 🛠️ Complete Setup Guide for Developers

Follow these steps to clone and set up the project from GitHub:

### **Step 1: Clone the Repository**

```bash
git clone https://github.com/Subhradyuti/Document-Summarizer-using-Google-Drive-and-LLMs.git
cd Document-Summarizer-using-Google-Drive-and-LLMs
```

---

### **Step 2: Create Virtual Environment**

**For Windows (CMD):**
```cmd
python -m venv venv
venv\Scripts\activate
```

**For Windows (PowerShell):**
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

**For Linux/Mac:**
```bash
python3 -m venv venv
source venv/bin/activate
```

---

### **Step 3: Install Dependencies**

```bash
pip install -r requirements.txt
```

**This will install:**
- `fastapi` - Web framework
- `uvicorn` - ASGI server
- `groq` - Groq LLM client
- `google-api-python-client` - Google Drive API
- `google-auth-oauthlib` - OAuth2 authentication
- `PyMuPDF` - PDF parsing
- `python-docx` - DOCX parsing
- `pandas` - CSV generation
- `python-dotenv` - Environment variables

---

### **Step 4: Set Up Google Cloud Project**

#### **4.1 Create Google Cloud Project**

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Click **"Select a project"** → **"New Project"**
3. Enter project name: `Document Summarizer`
4. Click **"Create"**

#### **4.2 Enable Required APIs**

1. Go to **"APIs & Services"** → **"Library"**
2. Search and enable:
   - **Google Drive API**
   - **Google Picker API**

#### **4.3 Configure OAuth Consent Screen**

1. Go to **"APIs & Services"** → **"OAuth consent screen"**
2. Select **"External"** user type
3. Click **"Create"**
4. Fill in required fields:
   - **App name:** Document Summarizer
   - **User support email:** Your email
   - **Developer contact:** Your email
5. Click **"Save and Continue"**
6. **Scopes:** Click **"Add or Remove Scopes"**
   - Search and add: `https://www.googleapis.com/auth/drive.readonly`
   - Search and add: `https://www.googleapis.com/auth/drive.metadata.readonly`
7. Click **"Update"** → **"Save and Continue"**
8. **Test users:** Click **"Add Users"** and add your email
9. Click **"Save and Continue"** → **"Back to Dashboard"**

#### **4.4 Create OAuth2 Credentials (Web Application)**

1. Go to **"APIs & Services"** → **"Credentials"**
2. Click **"+ Create Credentials"** → **"OAuth client ID"**
3. Select **"Web application"**
4. Name: `Document Summarizer Web Client`
5. **Authorized JavaScript origins:**
   - Click **"+ Add URI"**
   - Enter: `http://localhost:8000`
6. **Authorized redirect URIs:**
   - Click **"+ Add URI"**
   - Enter: `http://localhost:8000`
7. Click **"Create"**
8. **Copy the Client ID** (looks like: `123456-abc.apps.googleusercontent.com`)

#### **4.5 Create API Key (for Picker)**

1. Still in **"Credentials"** page
2. Click **"+ Create Credentials"** → **"API key"**
3. **Copy the API Key**
4. (Optional) Click **"Restrict Key"** → Select APIs: Google Drive API, Google Picker API
5. Click **"Save"**

#### **4.6 Create Desktop OAuth Client (for Backend)**

1. Go to **"Credentials"** → **"+ Create Credentials"** → **"OAuth client ID"**
2. Select **"Desktop app"**
3. Name: `Document Summarizer Desktop`
4. Click **"Create"**
5. Click **"Download JSON"**
6. Save the file as `credentials.json`
7. Move it to: `app/credentials/credentials.json`

---

### **Step 5: Get Groq API Key (Free)**

#### **5.1 Create Groq Account**

1. Go to [Groq Console](https://console.groq.com/)
2. Click **"Sign Up"** (use Google/GitHub or email)
3. Verify your email if required

#### **5.2 Generate API Key**

1. Go to [API Keys Page](https://console.groq.com/keys)
2. Click **"Create API Key"**
3. Enter name: `Document Summarizer`
4. Click **"Submit"**
5. **Copy the API Key** (starts with `gsk_...`)

⚠️ **Important:** Save the key immediately - it won't be shown again!

---

### **Step 6: Configure Environment Variables**

1. Create a `.env` file in the project root:

```bash
# For Linux/Mac
touch .env

# For Windows
type nul > .env
```

2. Open `.env` and add your credentials:

```env
# Groq API Key (Free and Fast LLM API)
# Get your API key from: https://console.groq.com/keys
GROQ_API_KEY=gsk_your_actual_groq_api_key_here

# Google OAuth2 Configuration (for Drive Picker)
# Get these from Google Cloud Console > Credentials
GOOGLE_OAUTH_CLIENT_ID=123456-abc.apps.googleusercontent.com
GOOGLE_OAUTH_API_KEY=AIzaSy_your_actual_api_key_here
```

**Replace:**
- `gsk_your_actual_groq_api_key_here` with your Groq API key
- `123456-abc.apps.googleusercontent.com` with your OAuth Client ID (Web)
- `AIzaSy_your_actual_api_key_here` with your Google API Key

---

### **Step 7: Create Required Folders**

```bash
mkdir -p app/credentials output temp_uploads
```

Ensure you have:
- `app/credentials/credentials.json` (from Step 4.6)
- `output/` folder for CSV exports
- `temp_uploads/` folder (used internally)

---

### **Step 8: Run the Application**

Start the FastAPI server:

```bash
uvicorn app.main:app --reload
```

**Expected output:**
```
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
INFO:     Started reloader process
INFO:     Started server process
INFO:     Application startup complete.
```

---

### **Step 9: Access the Application**

1. Open your browser
2. Navigate to: **http://localhost:8000**
3. You should see the Document Summarizer interface

---

### **Step 10: Test the Application**

1. **Click "Sign in with Google"**
   - A popup will open
   - Select your Google account
   - Grant Drive permissions
   - Wait for "✓ Logged in successfully"

2. **Click "Choose Folder from Google Drive"**
   - Google Picker dialog opens
   - Browse your Drive folders
   - Select a folder containing PDF/DOCX/TXT files
   - Click "Select"

3. **Wait for Processing**
   - System automatically fetches and processes files
   - Generates bullet-point summaries (5-10 points per file)
   - Displays results with clickable Drive links

4. **Download CSV Report**
   - Click "Download CSV Report"
   - File saves as `document_summaries.csv`

---

## 📊 Example Output

### **Web UI Display:**

```
📄 Research_Paper.pdf  🔗 Open File
• The field of artificial intelligence is undergoing a paradigm shift towards agentic AI
• A novel dual-paradigm framework categorizes systems into Symbolic and Neural lineages
• The survey analyzes 90 studies providing comprehensive theoretical analysis
• Symbolic systems dominate safety-critical domains while neural systems prevail in adaptive environments
• The findings reveal strategic choices based on domain requirements and implementation contexts

📄 Company_Policy.pdf  🔗 Open File
• The company's leave policy effective January 1, 2024 outlines various leave entitlements
• Employees can access casual, sick, earned, and maternity leave among others
• Leave requests must follow prescribed approval workflows and balance management procedures
• Some leaves are encashable while others must be taken within specified periods
• The policy is subject to regular compliance audits with amendments communicated 30 days in advance
```

### **CSV Export:**

```csv
file_name,file_link,summary
"Research_Paper.pdf","https://drive.google.com/file/d/abc123/view","• Point 1
• Point 2
• Point 3..."
"Company_Policy.pdf","https://drive.google.com/file/d/xyz789/view","• Point 1
• Point 2
• Point 3..."
```

---

## 🔍 Troubleshooting

### **Problem: "OAuth2 popup blocked"**

**Solution:**
- Allow popups for `localhost:8000` in browser settings
- Try again

### **Problem: "Access blocked: Authorization Error"**

**Solution:**
- Verify OAuth Client ID in `.env` is correct (Web application type)
- Check `http://localhost:8000` is in authorized JavaScript origins
- Clear browser cache and retry

### **Problem: "Invalid Groq API key"**

**Solution:**
- Verify API key starts with `gsk_`
- Check for extra spaces in `.env` file
- Regenerate API key at https://console.groq.com/keys

### **Problem: "No files found in folder"**

**Solution:**
- Ensure folder contains PDF, DOCX, or TXT files
- Check if files are in subfolders (currently only top-level supported)
- Verify file permissions

### **Problem: "Rate limit exceeded"**

**Solution:**
- Wait 60 seconds and retry
- Groq free tier: 30 requests/minute
- The app has automatic retry logic

---

## 📚 Additional Documentation

- **[SETUP_GUIDE.md](SETUP_GUIDE.md)** - Detailed setup with screenshots
- **[GROQ_SETUP.md](GROQ_SETUP.md)** - Groq API configuration guide
- **[APPLICATION_FLOW_DIAGRAM.md](APPLICATION_FLOW_DIAGRAM.md)** - System architecture

---

## 🚀 Deployment

### **Environment Variables for Production**

```env
GROQ_API_KEY=your_production_key
GOOGLE_OAUTH_CLIENT_ID=your_production_client_id
GOOGLE_OAUTH_API_KEY=your_production_api_key
```

### **Update Google Cloud Console**

1. Add production domain to authorized JavaScript origins
2. Add production domain to authorized redirect URIs
3. Update OAuth consent screen

### **Docker Deployment**

```dockerfile
FROM python:3.10-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
EXPOSE 8000
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

**Build and run:**
```bash
docker build -t document-summarizer .
docker run -p 8000:8000 --env-file .env document-summarizer
```

---

## 🎯 Features in Detail

### **1. Google Drive Integration**
- OAuth2 authentication
- Folder picker UI
- Automatic file listing
- Direct file downloads

### **2. Document Processing**
- **PDF:** PyMuPDF extracts text layers
- **DOCX:** python-docx parses paragraphs
- **TXT:** UTF-8 text decoding
- **Google Docs:** Export to plain text

### **3. LLM Summarization (Groq)**
- **Model:** Llama 3.3 70B Versatile
- **Speed:** 750+ tokens/second
- **Format:** 5-10 bullet points
- **Function Calling:** Structured JSON output
- **Retry Logic:** Handles rate limits automatically

### **4. Export Options**
- **CSV:** file_name, file_link, summary
- **Clickable Links:** Direct to Google Drive
- **Structured Data:** Easy to import

---

## 🧪 Development

### **Run in development mode:**
```bash
uvicorn app.main:app --reload --log-level debug
```

### **Test individual components:**

**Test Groq API:**
```python
from groq import Groq
import os

client = Groq(api_key=os.getenv("GROQ_API_KEY"))
response = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[{"role": "user", "content": "Hello!"}]
)
print(response.choices[0].message.content)
```

**Test Google Drive API:**
```python
from app.services.drive_service import get_drive_service
service = get_drive_service()
results = service.files().list(pageSize=10).execute()
print(results.get('files', []))
```

---

## 📋 Requirements Checklist

| Requirement                          | Status |
|--------------------------------------|--------|
| Google Drive OAuth2 authentication   | ✅     |
| Folder selection via Picker API      | ✅     |
| Automatic file fetching (PDF/DOCX/TXT)| ✅    |
| LLM-powered summarization            | ✅     |
| Bullet-point format (5-10 points)    | ✅     |
| Clickable Google Drive links         | ✅     |
| Modern web interface                 | ✅     |
| CSV export with links                | ✅     |
| No manual file upload needed         | ✅     |
| Fast processing (Groq LPU)           | ✅     |

---

## 🤝 Contributing

Contributions, issues, and feature requests are welcome!

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

---

## 📄 License

This project is provided for educational and technical evaluation purposes.

---

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

---

## 🤝 Contributing

Contributions, issues, and feature requests are welcome!

Feel free to check the [issues page](https://github.com/Subhradyuti/Document-Summarizer-using-Google-Drive-and-LLMs/issues).

**How to contribute:**
1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## ⭐ Show Your Support

If this project helped you, please give it a ⭐ on [GitHub](https://github.com/Subhradyuti/Document-Summarizer-using-Google-Drive-and-LLMs)!

---

## 🙏 Acknowledgments

- [Google Drive API](https://developers.google.com/drive) for seamless cloud storage integration
- [Groq](https://groq.com) for ultra-fast LLM inference
- [Llama 3.3 70B](https://huggingface.co/meta-llama) by Meta for powerful language understanding
- [FastAPI](https://fastapi.tiangolo.com/) for the modern Python web framework
- [PyMuPDF](https://pymupdf.readthedocs.io/) and [python-docx](https://python-docx.readthedocs.io/) for document parsing

---

## 🔗 Useful Links

- [Google Drive API Documentation](https://developers.google.com/drive/api/guides/about-sdk)
- [Google Picker API Documentation](https://developers.google.com/drive/picker/guides/overview)
- [Groq API Documentation](https://console.groq.com/docs)
- [Llama 3 Model Card](https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct)
- [FastAPI Documentation](https://fastapi.tiangolo.com/)

---

---

**Built with ❤️ by [Subhradyuti](https://github.com/Subhradyuti) using Python, FastAPI, Google Drive API, and Groq LLMs**

---

## 📸 Screenshots

### Main Interface
*Coming Soon - Add screenshots after deployment*

### Google Drive Folder Picker
*Coming Soon - Add screenshots after deployment*

### AI-Generated Summaries
*Coming Soon - Add screenshots after deployment*

---

## 🔗 Repository

**GitHub:** [https://github.com/Subhradyuti/Document-Summarizer-using-Google-Drive-and-LLMs](https://github.com/Subhradyuti/Document-Summarizer-using-Google-Drive-and-LLMs)

---

*Last Updated: June 23, 2026*
