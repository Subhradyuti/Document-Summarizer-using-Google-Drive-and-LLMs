from fastapi import FastAPI, Request, HTTPException
from fastapi.responses import HTMLResponse, FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from datetime import datetime
import os
import time

from app.config import GOOGLE_OAUTH_CLIENT_ID, GOOGLE_OAUTH_API_KEY
from app.services.drive_service import get_drive_service, list_folders, list_files_in_folder, download_file
from app.services.parser_service import extract_text
from app.services.summary_service import summarize_text
from app.services.report_service import generate_csv

app = FastAPI(title="Document Summarizer using Google Drive and LLMs")

# ────────────────────────────────────────────────
# GLOBAL STORAGE (session data)
# ────────────────────────────────────────────────
SELECTED_FOLDER_ID = None
PROCESSED_SUMMARIES = []

# Folders
os.makedirs("output", exist_ok=True)
os.makedirs("temp_uploads", exist_ok=True)

# Static & templates
app.mount("/static", StaticFiles(directory="app/static"), name="static")
templates = Jinja2Templates(directory="app/templates")

# ────────────────────────────────────────────────
# HOME PAGE
# ────────────────────────────────────────────────
@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "title": "Document Summarizer using Google Drive and LLMs",
            "current_year": datetime.now().strftime("%Y"),
            "client_id": GOOGLE_OAUTH_CLIENT_ID,
            "api_key": GOOGLE_OAUTH_API_KEY
        }
    )

# ────────────────────────────────────────────────
# Get OAuth Configuration
# ────────────────────────────────────────────────
@app.get("/api/oauth-config")
async def get_oauth_config():
    """Return OAuth configuration for Google Picker"""
    return JSONResponse({
        "clientId": GOOGLE_OAUTH_CLIENT_ID,
        "apiKey": GOOGLE_OAUTH_API_KEY
    })

# ────────────────────────────────────────────────
# List Folders in Drive
# ────────────────────────────────────────────────
@app.get("/api/folders")
async def get_folders(parent_id: str = 'root'):
    """List all folders accessible to the user"""
    try:
        service = get_drive_service()
        folders = list_folders(service, parent_id)
        return JSONResponse({"folders": folders})
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching folders: {str(e)}")

# ────────────────────────────────────────────────
# Select Folder and Process Files
# ────────────────────────────────────────────────
@app.post("/api/select-folder")
async def select_folder(request: Request):
    """
    Receives selected folder ID and access token from frontend,
    fetches files, processes them, and returns summaries.
    """
    global SELECTED_FOLDER_ID, PROCESSED_SUMMARIES
    
    try:
        data = await request.json()
        folder_id = data.get("folderId")
        access_token = data.get("accessToken")  # Get token from frontend
        
        if not folder_id:
            raise HTTPException(status_code=400, detail="No folder ID provided")
        
        if not access_token:
            raise HTTPException(status_code=400, detail="No access token provided")
        
        SELECTED_FOLDER_ID = folder_id
        
        # Step 1: Get Drive service with frontend access token
        service = get_drive_service(access_token=access_token)
        
        # Step 2: List files in folder
        files = list_files_in_folder(service, folder_id)
        
        if not files:
            return JSONResponse({
                "success": False,
                "message": "No PDF/DOCX/TXT files found in this folder"
            })
        
        # Step 3: Process each file
        results = []
        total_files = len(files)
        
        for idx, file in enumerate(files, 1):
            try:
                print(f"[{idx}/{total_files}] Processing: {file['name']}")
                
                # Create Google Drive link
                file_link = f"https://drive.google.com/file/d/{file['id']}/view"
                
                # Download file
                stream = download_file(service, file["id"], file["mimeType"])
                stream.seek(0)
                
                # Extract text
                text = extract_text(file["name"], stream)
                
                if not text.strip() or text.startswith("["):
                    results.append({
                        "file_name": file["name"],
                        "file_link": file_link,
                        "summary": text if text.startswith("[") else "[No readable text found]",
                        "status": "failed"
                    })
                    continue
                
                # Generate summary with rate limiting
                summary = summarize_text(text)
                results.append({
                    "file_name": file["name"],
                    "file_link": file_link,
                    "summary": summary,
                    "status": "success" if not summary.startswith("[") else "failed"
                })
                
                # Add delay between API calls to avoid rate limiting
                # Skip delay for last file
                if idx < total_files:
                    time.sleep(1)  # 1 second delay between files
                
            except Exception as e:
                print(f"[ERROR] Failed to process {file['name']}: {str(e)}")
                file_link = f"https://drive.google.com/file/d/{file['id']}/view"
                results.append({
                    "file_name": file["name"],
                    "file_link": file_link,
                    "summary": f"[Error] {str(e)}",
                    "status": "failed"
                })
        
        # Step 4: Save results globally and generate CSV
        PROCESSED_SUMMARIES = results
        generate_csv(results)
        
        return JSONResponse({
            "success": True,
            "message": f"Processed {len(results)} files successfully",
            "summaries": results
        })
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing folder: {str(e)}")

# ────────────────────────────────────────────────
# Download CSV
# ────────────────────────────────────────────────
@app.get("/download")
def download_report():
    path = "output/summaries.csv"
    if not os.path.exists(path):
        raise HTTPException(status_code=404, detail="No report available.")
    return FileResponse(
        path,
        media_type="text/csv",
        filename="document_summaries.csv"
    )
