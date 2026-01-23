from fastapi import FastAPI, Request, UploadFile, File, HTTPException
from fastapi.responses import HTMLResponse, FileResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from googleapiclient.http import MediaIoBaseUpload
from datetime import datetime
import os
import io

from app.config import GOOGLE_DRIVE_FOLDER_ID
from app.services.drive_service import get_drive_service, download_file
from app.services.parser_service import extract_text
from app.services.summary_service import summarize_text
from app.services.report_service import generate_csv

app = FastAPI(title="Professional Document Summarizer")

# ────────────────────────────────────────────────
# GLOBAL STORAGE (only current uploads)
# ────────────────────────────────────────────────
UPLOADED_FILES = []

# Folders
os.makedirs("output", exist_ok=True)
os.makedirs("temp_uploads", exist_ok=True)

# Static & templates
app.mount("/static", StaticFiles(directory="app/static"), name="static")
templates = Jinja2Templates(directory="app/templates")

# ────────────────────────────────────────────────
# HOME PAGE  ✅ (THIS WAS MISSING)
# ────────────────────────────────────────────────
@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse(
        "index.html",
        {
            "request": request,
            "title": "Professional Document Summarizer",
            "current_year": datetime.now().strftime("%Y"),
        }
    )

# ────────────────────────────────────────────────
# Upload to Google Drive
# ────────────────────────────────────────────────
@app.post("/upload-to-drive", response_class=HTMLResponse)
async def upload_to_drive(files: list[UploadFile] = File(...)):
    if not files:
        return HTMLResponse('<p class="text-red-600">No files selected.</p>')

    service = get_drive_service()
    uploaded = []
    errors = []

    # clear previous uploads
    UPLOADED_FILES.clear()

    for file in files:
        try:
            content = await file.read()
            if not content:
                errors.append(f"{file.filename}: empty file")
                continue

            file_metadata = {
                "name": file.filename,
                "parents": [GOOGLE_DRIVE_FOLDER_ID]
            }

            media = MediaIoBaseUpload(
                io.BytesIO(content),
                mimetype=file.content_type or "application/octet-stream",
                resumable=True
            )

            uploaded_file = service.files().create(
                body=file_metadata,
                media_body=media,
                fields="id, name, mimeType"
            ).execute()

            UPLOADED_FILES.append({
                "id": uploaded_file["id"],
                "name": uploaded_file["name"],
                "mimeType": uploaded_file.get("mimeType", file.content_type)
            })

            uploaded.append(file.filename)

        except Exception as e:
            errors.append(f"{file.filename}: {str(e)}")

    message = ""
    if uploaded:
        message += f'<p class="text-green-600">Uploaded: {", ".join(uploaded)}</p>'
    if errors:
        message += f'<p class="text-red-600 mt-2">Failed:<br>{"<br>".join(errors)}</p>'

    message += '<p class="text-slate-500 mt-3">Click "Summarize Now".</p>'

    return HTMLResponse(content=message)

# ────────────────────────────────────────────────
# Summarize ONLY uploaded files  ✅ (ONE ROUTE ONLY)
# ────────────────────────────────────────────────
@app.get("/summarize", response_class=HTMLResponse)
async def summarize_documents(request: Request):
    if not UPLOADED_FILES:
        return HTMLResponse(
            '<p class="text-amber-600 text-center py-8">No uploaded files to summarize.</p>'
        )

    service = get_drive_service()
    results = []

    for file in UPLOADED_FILES:
        try:
            stream = download_file(service, file["id"], file["mimeType"])
            stream.seek(0)
            text = extract_text(file["name"], stream)

            if not text.strip():
                results.append({
                    "file_name": file["name"],
                    "summary": "[No readable text found]"
                })
                continue

            summary = summarize_text(text)
            results.append({
                "file_name": file["name"],
                "summary": summary
            })

        except Exception as e:
            results.append({
                "file_name": file["name"],
                "summary": f"[Error] {str(e)}"
            })

    # generate CSV
    generate_csv(results)

    # build inline HTML for HTMX
    html = ""
    for r in results:
        html += f"""
        <div class="mb-6">
            <p class="text-emerald-400 font-semibold text-sm">
                {r['file_name']}
            </p>
            <p class="mt-2 text-slate-200 leading-relaxed text-sm">
                {r['summary']}
            </p>
        </div>
        """

    UPLOADED_FILES.clear()
    return HTMLResponse(content=html)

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
