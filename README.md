# AI Resume Analyzer

An AI-powered Resume Analyzer built using Python and Streamlit that helps users evaluate how closely a resume matches a given job description.

## Project Overview

The AI Resume Analyzer extracts text from PDF resumes, identifies relevant skills, compares them with job requirements, and calculates a text similarity score.

## Features

- PDF Resume Upload
- Automatic Resume Text Extraction
- Resume and Job Description Matching
- Match Score Visualization
- Matched and Missing Skills Detection
- Personalized Improvement Suggestions
- Interactive Dashboard
- Downloadable PDF Analysis Report

## Technologies Used

- Python
- Streamlit
- Pandas
- NumPy
- Scikit-learn
- PyPDF2
- Plotly
- Matplotlib
- ReportLab

## Machine Learning Approach

- TF-IDF Vectorization
- Cosine Similarity
- Predefined Skill Extraction
- Skill Comparison

## Project Structure

```text
AI_Resume_Analyzer/
│
├── app.py
├── analyzer.py
├── resume_parser.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation and Setup

1. Clone the repository:

```bash
git clone https://github.com/shruti11082006/AI-Resume-Analyzer.git
```

2. Open the project folder:

```bash
cd AI-Resume-Analyzer
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Run the application:

```bash
streamlit run app.py
```

## How It Works

1. Upload a resume in PDF format.
2. Enter the job description.
3. Click Analyze Resume.
4. View the match score and skills analysis.
5. Download the PDF analysis report.

## Future Improvements

- Advanced NLP-based skill extraction
- Support for DOCX resumes
- More detailed job-role recommendations
- Enhanced resume analysis

## Disclaimer

The match score represents estimated text similarity and predefined skill matching. It is not a hiring probability or an official ATS score.

## Author

Shruti Patel

AI / ML Project | Python | Streamlit
