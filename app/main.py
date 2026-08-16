import os
import uuid
import traceback

from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from app.extractor import (
    extract_pdf_text,
    extract_docx_text
)

from app.parser import parse_resume
from app.analyzer import analyze_resume


# ============================================================
# FastAPI Application
# ============================================================

app = FastAPI(
    title="ResumeAI",
    description="Privacy-First Local LLM Resume Parser & ATS Analyzer",
    version="2.0.0"
)


# ============================================================
# CORS Configuration
# ============================================================

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://127.0.0.1:3000"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ============================================================
# Upload Directory
# ============================================================

UPLOAD_DIR = "uploads"

os.makedirs(UPLOAD_DIR, exist_ok=True)


# ============================================================
# Root Endpoint
# ============================================================

@app.get("/")
def root():

    return {
        "application": "ResumeAI",
        "version": "2.0.0",
        "llm": "Qwen 2.5 7B",
        "llm_runtime": "Ollama",
        "api_key_required": False
    }


# ============================================================
# Resume Analysis Endpoint
# ============================================================

@app.post("/analyze")
async def analyze_resume_file(
    file: UploadFile = File(...),
    job_description: str = Form("")
):

    filename = (file.filename or "").lower()

    # --------------------------------------------------------
    # Validate file
    # --------------------------------------------------------

    if not filename.endswith((".pdf", ".docx")):

        raise HTTPException(
            status_code=400,
            detail="Only PDF and DOCX files are supported."
        )

    # --------------------------------------------------------
    # Generate temporary file path
    # --------------------------------------------------------

    file_id = str(uuid.uuid4())

    extension = os.path.splitext(filename)[1]

    file_path = os.path.join(
        UPLOAD_DIR,
        file_id + extension
    )

    try:

        print("\n" + "=" * 60)
        print("RESUME ANALYSIS STARTED")
        print("=" * 60)

        # ====================================================
        # 1. Save uploaded file
        # ====================================================

        print("[1/5] Saving uploaded file...")

        content = await file.read()

        with open(file_path, "wb") as f:
            f.write(content)

        print(f"      File: {file.filename}")
        print(f"      Size: {len(content)} bytes")

        # ====================================================
        # 2. Extract resume text
        # ====================================================

        print("[2/5] Extracting resume text...")

        if extension == ".pdf":

            resume_text = extract_pdf_text(
                file_path
            )

        else:

            resume_text = extract_docx_text(
                file_path
            )

        print(
            f"      Extracted characters: "
            f"{len(resume_text)}"
        )

        if not resume_text.strip():

            raise HTTPException(
                status_code=400,
                detail="Could not extract text from resume."
            )

        # ====================================================
        # 3. Parse resume using local LLM
        # ====================================================

        print("[3/5] Sending resume to local LLM...")

        resume = parse_resume(
            resume_text
        )

        print("      Resume parsed successfully.")

        print(
            "      Name:",
            resume.get("name", "")
        )

        print(
            "      Skills:",
            len(resume.get("skills", []))
        )

        print(
            "      Education:",
            len(resume.get("education", []))
        )

        print(
            "      Experience:",
            len(resume.get("experience", []))
        )

        print(
            "      Projects:",
            len(resume.get("projects", []))
        )

        # ====================================================
        # 4. Analyze resume
        # ====================================================

        print("[4/5] Running resume analysis...")

        analysis = analyze_resume(
            resume,
            job_description
        )

        print("      Analysis completed.")

        # ====================================================
        # 5. Return response
        # ====================================================

        print("[5/5] Returning result.")

        print("=" * 60)
        print("RESUME ANALYSIS SUCCESS")
        print("=" * 60)
        print()

        return {
            "success": True,
            "filename": file.filename,
            "analysis": analysis
        }

    except HTTPException:
        raise

    except Exception as e:

        print("\n" + "=" * 60)
        print("RESUME ANALYSIS FAILED")
        print("=" * 60)

        print("ERROR:", str(e))

        print("\nFULL TRACEBACK:")

        traceback.print_exc()

        print("=" * 60)
        print()

        raise HTTPException(
            status_code=500,
            detail=f"{type(e).__name__}: {str(e)}"
        )

    finally:

        # ----------------------------------------------------
        # Delete temporary uploaded file
        # ----------------------------------------------------

        if os.path.exists(file_path):

            os.remove(file_path)