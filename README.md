# 📄 AI Resume Screening & Candidate Ranking Tool

An AI-powered recruitment assistant that automatically analyzes resumes, compares them with job requirements, ranks candidates using **TF-IDF** and **Cosine Similarity**, and provides skill-based recommendations through an interactive Streamlit dashboard.

---

# 📌 Project Overview

Recruiters often receive hundreds of resumes for a single job opening. Manually reviewing each resume is time-consuming and increases the chances of overlooking qualified candidates.

The **AI Resume Screening & Candidate Ranking Tool** automates the resume screening process by extracting resume content, comparing it with a job description, calculating similarity scores, and presenting recruiters with ranked candidates along with skill analysis.

---

# 🎯 Objectives

- Automate resume screening
- Reduce manual recruitment effort
- Rank candidates based on job relevance
- Identify matched and missing skills
- Generate recruiter-friendly reports

---

# ✨ Features

- 📂 Upload multiple PDF resumes
- 📄 Upload a Job Description (.txt)
- 📑 Automatic PDF text extraction
- 🧹 Resume text preprocessing
- 🤖 NLP-based candidate analysis
- 📊 TF-IDF Vectorization
- 📈 Cosine Similarity scoring
- 🏆 Candidate ranking
- ✅ Matched skills detection
- ❌ Missing skills detection
- 📊 Interactive recruitment dashboard
- 📈 Candidate score visualization
- 📥 Download ranking report (CSV)

---

# 🛠️ Technology Stack

### Programming Language
- Python

### Frontend
- Streamlit

### Libraries
- Pandas
- Scikit-learn
- PDFPlumber

### AI / Machine Learning
- Natural Language Processing (NLP)
- TF-IDF Vectorization
- Cosine Similarity

---

# ⚙️ Project Workflow

```text
Recruiter Uploads Resumes
            │
            ▼
PDF Text Extraction
            │
            ▼
Text Preprocessing
            │
            ▼
TF-IDF Vectorization
            │
            ▼
Cosine Similarity Calculation
            │
            ▼
Candidate Ranking
            │
            ▼
Skill Matching
            │
            ▼
Recruitment Dashboard
            │
            ▼
CSV Report Generation

AI_Resume_Screening
│
├── app.py
├── README.md
├── requirements.txt
│
├── Images
│
├── Job_Description
│   └── job_description.txt
│
├── Uploaded_Job_Description
│
├── Uploaded_Resumes
│
├── Sample_Resumes
│
├── Modules
│   ├── pdf_reader.py
│   ├── preprocess.py
│   ├── ranking.py
│   ├── skill_extractor.py
│   ├── skill_match.py
│   └── candidate_summary.py
│
└── Output