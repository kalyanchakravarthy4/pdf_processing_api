import os
from fastapi import FastAPI, UploadFile, File, HTTPException
from app.extractor import extract_text_from_pdf
from app.parser import parse_resume

app = FastAPI(title="PDF Processing API")

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.get("/")
def home():
    return {"message": "PDF Processing API is running"}

@app.post("/upload-pdf/")
async def upload_pdf(file: UploadFile = File(...)):
    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Only PDF files are allowed")

    file_path = os.path.join(UPLOAD_FOLDER, file.filename)

    try:
        with open(file_path, "wb") as f:
            f.write(await file.read())

        extracted_text = extract_text_from_pdf(file_path)

        if not extracted_text.strip():
            raise HTTPException(status_code=400, detail="No text found in PDF")

        parsed_data = parse_resume(extracted_text)

        return {
            "success": True,
            "filename": file.filename,
            "data": parsed_data
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
@app.post("/extract-text/")
async def extract_text_only(file: UploadFile = File(...)):
    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Only PDF files are allowed")

    file_path = os.path.join(UPLOAD_FOLDER, file.filename)

    try:
        with open(file_path, "wb") as f:
            f.write(await file.read())

        extracted_text = extract_text_from_pdf(file_path)

        if not extracted_text.strip():
            raise HTTPException(status_code=400, detail="No text found in PDF")

        return {
            "success": True,
            "filename": file.filename,
            "text": extracted_text
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))