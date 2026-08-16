# ResumeAI — Privacy-First Local LLM Resume Parser & ATS Analyzer

<p align="center">

**Analyze. Match. Improve.**

A privacy-first AI resume analysis platform powered by a **local Large Language Model (LLM)**.

No OpenAI API key.
No Gemini API key.
No external LLM API required.

</p>

---

## 📌 Overview

**ResumeAI** is an AI-powered Resume Parser and ATS Analyzer that extracts information from PDF/DOCX resumes, evaluates resume quality, compares resumes against job descriptions, identifies missing skills, analyzes ATS compatibility, and provides AI-powered improvement suggestions.

The project uses **Ollama + Qwen 2.5 7B** to run the language model locally.

This means sensitive resume information can remain on the user's machine instead of being sent to an external LLM API.

---

## ✨ Features

### 📄 Resume Parsing

Upload a:

* PDF resume
* DOCX resume

ResumeAI extracts:

* Name
* Email
* Phone
* Location
* Professional Summary
* Skills
* Education
* Experience
* Projects
* Certifications

---

### 📊 Resume Scoring

ResumeAI generates an overall resume score based on multiple factors.

| Category       |  Weight |
| -------------- | ------: |
| Skills         |      25 |
| Experience     |      20 |
| Projects       |      15 |
| Education      |      10 |
| Certifications |      10 |
| Structure      |      10 |
| ATS Readiness  |      10 |
| **Total**      | **100** |

The score helps users understand the overall strength of their resume.

---

### 🎯 Job Description → Resume Matching

Paste a job description and ResumeAI compares it with the candidate's resume.

The system identifies:

* Overall job match score
* Matching skills
* Relevant experience
* Missing skills
* Improvement recommendations

Example:

```text
Job Match: 78%

Matching Skills:
✓ Python
✓ FastAPI
✓ Git
✓ React

Missing Skills:
✗ Docker
✗ AWS
✗ PostgreSQL
```

---

### 🧠 Missing Skills Detection

ResumeAI identifies important skills mentioned in the job description but missing from the resume.

Skills can be categorized as:

```text
Critical
Important
Nice to Have
```

This helps candidates understand what they should learn or gain experience with.

---

### 🛡️ ATS Compatibility Analysis

ResumeAI performs a baseline ATS-readiness analysis.

It checks for:

* Contact information
* Professional summary
* Skills section
* Education
* Experience
* Projects
* Resume structure
* Keyword coverage

The system provides an ATS score and actionable suggestions.

> **Note:** The ATS score is a heuristic analysis and does not claim to reproduce the proprietary scoring systems of commercial ATS platforms.

---

### ✨ AI Resume Improvement

The local LLM reviews the parsed resume and provides suggestions for:

* Professional summary
* Skills
* Projects
* Experience
* ATS optimization
* Resume clarity
* Impact-oriented descriptions

The system is instructed **not to invent experience, projects, certifications, or skills**.

---

## 🤖 Local LLM Architecture

ResumeAI uses:

```text
Ollama
   │
   ▼
Qwen 2.5 7B
   │
   ▼
Local Inference
```

No external LLM API is required.

### Why Local LLM?

Traditional resume AI applications often send resume information to external AI APIs.

ResumeAI follows a privacy-first approach:

```text
Traditional AI Resume Tool

Resume
  ↓
Cloud API
  ↓
External LLM
  ↓
Response


ResumeAI

Resume
  ↓
FastAPI
  ↓
Ollama
  ↓
Qwen 2.5 7B
  ↓
Local Response
```

---

# 🏗️ System Architecture

```text
                         ResumeAI
                            │
                ┌───────────┴───────────┐
                │                       │
          Resume Upload           Job Description
                │                       │
                ▼                       ▼
           PDF / DOCX              JD Text
                │                       │
                ▼                       │
         Text Extraction                │
                │                       │
                └───────────┬───────────┘
                            ▼
                      FastAPI Backend
                            │
                            ▼
                     Local LLM Layer
                            │
                       Ollama
                            │
                     Qwen 2.5 7B
                            │
             ┌──────────────┼──────────────┐
             │              │              │
             ▼              ▼              ▼
       Resume Parser   Resume Scoring   ATS Analysis
             │              │              │
             └──────────────┼──────────────┘
                            │
                    ┌───────┴────────┐
                    ▼                ▼
              Job Matching     Skill Analysis
                    │                │
                    └───────┬────────┘
                            ▼
                   AI Recommendations
                            │
                            ▼
                     Next.js Frontend
                            │
                            ▼
                    Analysis Dashboard
```

---

# 🧰 Tech Stack

## Frontend

* Next.js 16
* React
* TypeScript
* Tailwind CSS
* Framer Motion
* Lucide React

## Backend

* Python
* FastAPI
* Pydantic
* PyMuPDF
* python-docx
* Requests

## AI

* Ollama
* Qwen 2.5 7B
* Local LLM inference

## Development

* Git
* GitHub
* VS Code
* Docker — planned

---

# 📁 Project Structure

```text
resume-parser/
│
├── backend/
│   │
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py
│   │   ├── extractor.py
│   │   ├── parser.py
│   │   ├── analyzer.py
│   │   ├── scoring.py
│   │   ├── job_matcher.py
│   │   ├── ats.py
│   │   ├── improver.py
│   │   ├── schemas.py
│   │   └── prompts.py
│   │
│   ├── uploads/
│   ├── outputs/
│   ├── requirements.txt
│   └── Dockerfile
│
├── frontend/
│   │
│   ├── src/
│   │   ├── app/
│   │   │   ├── globals.css
│   │   │   ├── layout.tsx
│   │   │   ├── page.tsx
│   │   │   └── analyze/
│   │   │       └── page.tsx
│   │   │
│   │   ├── components/
│   │   └── lib/
│   │       └── api.ts
│   │
│   ├── package.json
│   └── Dockerfile
│
├── screenshots/
│
├── .gitignore
├── README.md
├── docker-compose.yml
└── LICENSE
```

---

# ⚙️ Installation

## Prerequisites

Install:

* Python 3.10+
* Node.js 20+
* npm
* Ollama
* Git

---

# 🤖 Install the Local LLM

Install Ollama and download Qwen:

```bash
ollama pull qwen2.5:7b
```

Verify:

```bash
ollama list
```

Test the model:

```bash
ollama run qwen2.5:7b
```

Then ask:

```text
What is a resume?
```

If the model responds, the local AI system is ready.

---

# 🐍 Backend Setup

Navigate to the backend directory:

```bash
cd backend
```

Create a virtual environment:

### Windows

```bash
python -m venv venv
```

Activate:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Start FastAPI:

```bash
uvicorn app.main:app --reload
```

Backend:

```text
http://127.0.0.1:8000
```

API documentation:

```text
http://127.0.0.1:8000/docs
```

---

# 💻 Frontend Setup

Open another terminal:

```bash
cd frontend
```

Install dependencies:

```bash
npm install
```

Start Next.js:

```bash
npm run dev
```

Frontend:

```text
http://localhost:3000
```

---

# 🔌 API

## Root

```http
GET /
```

Example response:

```json
{
  "application": "ResumeAI",
  "version": "2.0.0",
  "llm": "Qwen 2.5 7B",
  "llm_runtime": "Ollama",
  "api_key_required": false
}
```

---

## Analyze Resume

```http
POST /analyze
```

### Parameters

| Parameter       | Type     | Required |
| --------------- | -------- | -------- |
| file            | PDF/DOCX | Yes      |
| job_description | String   | No       |

The endpoint performs:

```text
Resume Extraction
        ↓
Local LLM Parsing
        ↓
Resume Scoring
        ↓
ATS Analysis
        ↓
Job Matching
        ↓
Missing Skills
        ↓
AI Improvements
```

---

# 🔐 Privacy

ResumeAI is designed with privacy in mind.

### No external LLM API

The application does not require:

```text
❌ OpenAI API
❌ Gemini API
❌ Anthropic API
❌ Paid AI API
```

Instead:

```text
User Resume
     ↓
Local Computer
     ↓
FastAPI
     ↓
Ollama
     ↓
Qwen 2.5
```

Uploaded files are processed temporarily and removed after analysis by the backend.

> Always review your local deployment, logs, backups, and operating-system storage if you require strict privacy guarantees.

---

# 📸 Screenshots

Screenshots will be added as the UI is completed.

### Home

```text
screenshots/home.png
```

### Resume Upload

```text
screenshots/upload.png
```

### Resume Analysis

```text
screenshots/analysis.png
```

### Job Matching

```text
screenshots/job-match.png
```

### ATS Analysis

```text
screenshots/ats-analysis.png
```

---

# 🚀 Roadmap

## Phase 1 — Core Parser

* [x] PDF resume extraction
* [x] DOCX resume extraction
* [x] Local LLM integration
* [x] Structured resume JSON

## Phase 2 — Resume Intelligence

* [x] Resume scoring
* [x] ATS compatibility analysis
* [x] Job description matching
* [x] Missing skill detection
* [x] AI improvement suggestions

## Phase 3 — Frontend

* [x] Next.js setup
* [x] Resume upload interface
* [ ] Premium analysis dashboard
* [ ] Animated score visualization
* [ ] Skill matching UI
* [ ] ATS analysis UI
* [ ] AI recommendation UI
* [ ] Responsive mobile design

## Phase 4 — Production

* [ ] Docker
* [ ] Docker Compose
* [ ] One-command setup
* [ ] Improved error handling
* [ ] Pydantic response validation
* [ ] Automated tests
* [ ] CI/CD
* [ ] Production documentation

---

# 🔮 Future Improvements

Potential future features:

* Resume version comparison
* Multiple resume profiles
* Resume keyword heatmap
* Job recommendation engine
* LinkedIn profile analysis
* Cover letter generation
* Interview question generation
* Career skill roadmap
* Resume section rewriting
* Semantic skill matching
* Embedding-based job matching
* RAG-based career assistant
* Local OCR for scanned resumes

---

# 🧪 Example Workflow

```text
1. Start Ollama

ollama run qwen2.5:7b


2. Start FastAPI

uvicorn app.main:app --reload


3. Start Next.js

npm run dev


4. Open

http://localhost:3000


5. Upload Resume


6. Paste Job Description


7. Click Analyze


8. Receive:

Resume Score
ATS Score
Job Match
Matching Skills
Missing Skills
AI Recommendations
```

---

# ⚠️ Limitations

ResumeAI is an AI-assisted analysis tool and should not be treated as an authoritative hiring or ATS decision system.

The analysis can be affected by:

* Resume formatting
* Poor text extraction
* Ambiguous job descriptions
* LLM interpretation errors
* Missing contextual information
* Model limitations

Users should verify AI-generated recommendations before making career decisions.

---

# 🤝 Contributing

Contributions are welcome.

```bash
git clone <repository-url>

cd resume-parser

git checkout -b feature/your-feature

git add .

git commit -m "Add your feature"

git push origin feature/your-feature
```

Then open a Pull Request.

---

# 📄 License

This project is intended as an educational and portfolio project.

Add your preferred open-source license before publishing the repository.

---

# 👨‍💻 Author

**Sajan S**

BE Computer Science Engineering — Cyber Security

Interested in:

* Generative AI
* Local LLMs
* AI Engineering
* Cybersecurity
* AI-powered developer tools

---

<p align="center">

**ResumeAI — Analyze. Match. Improve.**

Built with Python, FastAPI, Next.js, Ollama and Qwen.

</p>
