
import streamlit as st
import plotly.graph_objs as go
from io import BytesIO
from html import escape

from reportlab.lib.pagesizes import A4
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors

from resume_parser import extract_resume_text
from analyzer import (
    calculate_match,
    extract_skills,
    compare_skills
)


# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide"
)


# ==========================================
# 2. CUSTOM CSS
# ==========================================

st.markdown("""
<style>

.stApp {
    background-color: #F4F7FB;
}

/* Main Title */

.main-title {
    font-size: 40px;
    font-weight: bold;
    color: #17365D !important;
    text-align: center;
}

/* Subtitle */

.subtitle {
    font-size: 17px;
    color: #475569 !important;
    text-align: center;
}

/* Headings */

h1, h2, h3, h4,
.stMarkdown h1,
.stMarkdown h2,
.stMarkdown h3 {
    color: #17365D !important;
}

/* Match Score */

[data-testid="stMetricLabel"],
[data-testid="stMetricLabel"] p,
[data-testid="stMetricValue"],
[data-testid="stMetricValue"] div {
    color: #17365D !important;
}

/* Normal Text */

.stMarkdown p,
.stMarkdown li {
    color: #334155;
}

/* Sidebar */

section[data-testid="stSidebar"] {
    background-color: #E6EDF7 !important;
}

section[data-testid="stSidebar"] h1,
section[data-testid="stSidebar"] h2,
section[data-testid="stSidebar"] h3,
section[data-testid="stSidebar"] p,
section[data-testid="stSidebar"] label,
section[data-testid="stSidebar"] span,
section[data-testid="stSidebar"] div {
    color: #17365D !important;
}

/* Upload Labels */

.stFileUploader label,
.stTextArea label,
[data-testid="stWidgetLabel"] p {
    color: #17365D !important;
    font-size: 17px !important;
    font-weight: bold !important;
}

/* Upload Area */

[data-testid="stFileUploader"] section span {
    color: #FFFFFF !important;
}

/* Text Area */

.stTextArea textarea {
    color: #FFFFFF !important;
    background-color: #303030 !important;
}

.stTextArea textarea::placeholder {
    color: #D1D5DB !important;
}

/* Buttons */

.stButton button,
.stDownloadButton button {
    background-color: #2457A6;
    color: white !important;
    border-radius: 8px;
    border: none;
    font-weight: bold;
}

.stButton button:hover,
.stDownloadButton button:hover {
    background-color: #17365D;
    color: white !important;
}

/* Footer */

[data-testid="stMarkdownContainer"] center {
    color: #17365D !important;
    font-size: 16px;
    font-weight: bold;
}

/* Cards */

div[data-testid="stMetric"] {
    background-color: white;
    padding: 15px;
    border-radius: 12px;
    border: 1px solid #DCE4F0;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# 3. PDF REPORT FUNCTION
# ==========================================

def create_pdf_report(
    match_score,
    matched,
    missing,
    resume_skills
):

    buffer = BytesIO()

    doc = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=45,
        leftMargin=45,
        topMargin=45,
        bottomMargin=45
    )

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "ReportTitle",
        parent=styles["Title"],
        fontSize=23,
        textColor=colors.HexColor("#17365D"),
        spaceAfter=20
    )

    heading_style = ParagraphStyle(
        "ReportHeading",
        parent=styles["Heading2"],
        fontSize=15,
        textColor=colors.HexColor("#2457A6"),
        spaceBefore=12,
        spaceAfter=8
    )

    story = []

    story.append(
        Paragraph(
            "AI Resume Analysis Report",
            title_style
        )
    )

    story.append(
        Paragraph(
            f"<b>Resume Match Score: {match_score}%</b>",
            styles["Normal"]
        )
    )

    story.append(Spacer(1, 20))

    story.append(
        Paragraph("Matched Skills", heading_style)
    )

    if matched:
        for skill in matched:
            story.append(
                Paragraph(
                    f"- {escape(str(skill))}",
                    styles["Normal"]
                )
            )
    else:
        story.append(
            Paragraph("No matched skills found.", styles["Normal"])
        )

    story.append(
        Paragraph("Missing Skills", heading_style)
    )

    if missing:
        for skill in missing:
            story.append(
                Paragraph(
                    f"- {escape(str(skill))}",
                    styles["Normal"]
                )
            )
    else:
        story.append(
            Paragraph(
                "No missing predefined skills.",
                styles["Normal"]
            )
        )

    story.append(
        Paragraph("All Resume Skills", heading_style)
    )

    if resume_skills:
        safe_skills = escape(
            ", ".join(str(skill) for skill in resume_skills)
        )

        story.append(
            Paragraph(safe_skills, styles["Normal"])
        )
    else:
        story.append(
            Paragraph("No skills detected.", styles["Normal"])
        )

    story.append(
        Paragraph("Improvement Suggestions", heading_style)
    )

    if missing:
        for skill in missing:
            story.append(
                Paragraph(
                    f"Consider learning {escape(str(skill))}.",
                    styles["Normal"]
                )
            )
    else:
        story.append(
            Paragraph(
                "Your detected skills cover all predefined job skills.",
                styles["Normal"]
            )
        )

    story.append(Spacer(1, 20))

    story.append(
        Paragraph(
            "Note: This report provides estimated text similarity "
            "and predefined skill matching, not a hiring guarantee.",
            styles["Italic"]
        )
    )

    doc.build(story)

    pdf_data = buffer.getvalue()

    buffer.close()

    return pdf_data


# ==========================================
# 4. SESSION STATE
# ==========================================

if "analysis_result" not in st.session_state:
    st.session_state.analysis_result = None


# ==========================================
# 5. HEADER
# ==========================================

st.markdown(
    '<div class="main-title">AI-Powered Resume Analyzer</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Smart Resume Analysis using NLP and Machine Learning'
    '</div>',
    unsafe_allow_html=True
)

st.write("")
st.divider()


# ==========================================
# 6. SIDEBAR
# ==========================================

st.sidebar.title("AI Resume Analyzer")

page = st.sidebar.radio(
    "Navigation",
    [
        "Home",
        "Resume Analyzer",
        "About Project"
    ]
)


# ==========================================
# 7. HOME PAGE
# ==========================================

if page == "Home":

    st.header("Welcome to AI Resume Analyzer")

    st.write(
        "Analyze your resume against job descriptions "
        "and discover your matching skills."
    )

    st.info(
        "Upload your resume and enter a job description "
        "to start your analysis."
    )

    st.subheader("Project Features")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Feature 1", "PDF Upload")

    with col2:
        st.metric("Feature 2", "AI Matching")

    with col3:
        st.metric("Feature 3", "Skill Analysis")

    st.divider()

    st.subheader("How It Works")

    st.write("1. Upload your Resume PDF.")
    st.write("2. Enter the Job Description.")
    st.write("3. Click Analyze Resume.")
    st.write("4. View your matching score.")
    st.write("5. Download your PDF analysis report.")


# ==========================================
# 8. RESUME ANALYZER PAGE
# ==========================================

elif page == "Resume Analyzer":

    st.header("Resume Analysis")

    st.write(
        "Upload your resume and compare it with "
        "your desired job requirements."
    )

    uploaded_file = st.file_uploader(
        "Upload Your Resume (PDF)",
        type=["pdf"],
        key="resume_upload"
    )

    job_description = st.text_area(
        "Paste Job Description Here",
        height=150,
        placeholder="Enter job requirements...",
        key="job_description"
    )

    if st.button("Analyze Resume", type="primary"):

        if uploaded_file is None:

            st.warning("Please upload your resume PDF.")

        elif not job_description.strip():

            st.warning("Please enter a job description.")

        else:

            with st.spinner("Analyzing your resume..."):

                try:

                    resume_text = extract_resume_text(
                        uploaded_file
                    )

                    if not resume_text or not resume_text.strip():

                        st.error(
                            "Could not extract text from PDF. "
                            "Please upload a text-based PDF."
                        )

                        st.session_state.analysis_result = None

                    elif resume_text.startswith(
                        "Error reading PDF:"
                    ):

                        st.error(resume_text)

                        st.session_state.analysis_result = None

                    else:

                        match_score = calculate_match(
                            resume_text,
                            job_description
                        )

                        resume_skills = extract_skills(
                            resume_text
                        )

                        job_skills = extract_skills(
                            job_description
                        )

                        matched, missing = compare_skills(
                            resume_skills,
                            job_skills
                        )

                        st.session_state.analysis_result = {
                            "match_score": match_score,
                            "matched": matched,
                            "missing": missing,
                            "resume_skills": resume_skills
                        }

                except Exception as e:

                    st.error(
                        f"An error occurred during analysis: {e}"
                    )

                    st.session_state.analysis_result = None


    # ======================================
    # 9. DISPLAY ANALYSIS RESULTS
    # ======================================

    result = st.session_state.analysis_result

    if result is not None:

        match_score = result["match_score"]
        matched = result["matched"]
        missing = result["missing"]
        resume_skills = result["resume_skills"]

        st.success("Resume Analysis Completed!")

        st.divider()

        # MATCH SCORE

        st.subheader("Resume Match Score")

        st.metric(
            label="Job Description Similarity",
            value=f"{match_score}%"
        )

        st.progress(
            max(0.0, min(1.0, float(match_score) / 100))
        )

        st.caption(
            "This is a text similarity score, "
            "not a hiring probability."
        )

        # ======================================
        # MATCH SCORE GAUGE CHART
        # ======================================

        st.subheader("Visual Resume Match Score")

        fig = go.Figure(
            go.Indicator(
                mode="gauge+number",
                value=match_score,
                number={
                    "suffix": "%",
                    "font": {"size": 35, "color": "#17365D"}
                },
                title={
                    "text": "Resume Match Score",
                    "font": {"size": 20, "color": "#17365D"}
                },
                gauge={
                    "axis": {
                        "range": [0, 100],
                        "tickcolor": "#17365D"
                    },
                    "bar": {"color": "#2457A6"},
                    "bgcolor": "white",
                    "borderwidth": 2,
                    "bordercolor": "#DCE4F0",
                    "steps": [
                        {"range": [0, 40], "color": "#FCE4E4"},
                        {"range": [40, 70], "color": "#FFF0CC"},
                        {"range": [70, 100], "color": "#D9F2E6"}
                    ]
                }
            )
        )

        fig.update_layout(
            height=300,
            margin=dict(l=30, r=30, t=60, b=20),
            paper_bgcolor="#F4F7FB"
        )

        st.plotly_chart(fig, use_container_width=True)

        # ======================================
        # SKILLS COMPARISON BAR CHART
        # ======================================

        st.subheader("Skills Comparison")

        skills_chart = go.Figure(
            data=[
                go.Bar(
                    x=["Matched Skills", "Missing Skills"],
                    y=[len(matched), len(missing)],
                    text=[len(matched), len(missing)],
                    textposition="auto",
                    marker_color=["#2457A6", "#F0A34A"]
                )
            ]
        )

        skills_chart.update_layout(
            height=350,
            xaxis_title="Skill Category",
            yaxis_title="Number of Skills",
            paper_bgcolor="#F4F7FB",
            plot_bgcolor="white",
            font=dict(color="#17365D"),
            showlegend=False
        )

        st.plotly_chart(
            skills_chart,
            use_container_width=True
        )

        st.divider()

        st.divider()

        # SKILLS ANALYSIS

        st.subheader("Skills Analysis")

        col1, col2 = st.columns(2)

        with col1:

            st.markdown("### Matched Skills")

            if matched:

                for skill in matched:
                    st.success(f"✓ {skill}")

            else:

                st.info("No matching skills found.")

        with col2:

            st.markdown("### Missing Skills")

            if missing:

                for skill in missing:
                    st.warning(f"• {skill}")

            else:

                st.success(
                    "No missing predefined skills!"
                )

        st.divider()

        # ALL RESUME SKILLS

        st.subheader("All Resume Skills")

        if resume_skills:

            st.write(", ".join(resume_skills))

        else:

            st.info("No predefined skills detected.")

        st.divider()

        # IMPROVEMENT SUGGESTIONS

        st.subheader("Improvement Suggestions")

        if missing:

            st.write(
                "Consider developing these skills "
                "if they are relevant to your career goals:"
            )

            for skill in missing:
                st.write(f"• {skill}")

        else:

            st.success(
                "Your detected skills cover all "
                "the predefined skills in this job description."
            )

        st.divider()

        # PDF DOWNLOAD

        st.subheader("Download Your Analysis Report")

        pdf_report = create_pdf_report(
            match_score,
            matched,
            missing,
            resume_skills
        )

        st.download_button(
            label="Download PDF Report",
            data=pdf_report,
            file_name="Resume_Analysis_Report.pdf",
            mime="application/pdf",
            type="primary"
        )


# ==========================================
# 10. ABOUT PROJECT PAGE
# ==========================================

elif page == "About Project":

    st.header("About This Project")

    st.write("""
    AI-Powered Resume Analyzer is an intelligent
    application that analyzes resumes using
    Natural Language Processing and Machine Learning.

    The application extracts text from PDF resumes,
    identifies predefined skills and compares the
    resume with a job description.
    """)

    st.subheader("Technologies Used")

    st.write("""
    - Python
    - Streamlit
    - Scikit-learn
    - TF-IDF
    - Cosine Similarity
    - NLP
    - PyPDF2
    - Pandas
    - NumPy
    - ReportLab
    """)

    st.subheader("Key Features")

    st.write("""
    - Resume PDF Text Extraction
    - Job Description Matching
    - Skill Identification
    - Match Score Calculation
    - Missing Skill Detection
    - PDF Analysis Report Download
    """)

    st.info(
        "This project provides estimated resume matching "
        "and skill analysis results."
    )


# ==========================================
# 11. FOOTER
# ==========================================

st.divider()

st.markdown(
    "<center>AI Resume Analyzer | Python + NLP + ML</center>",
    unsafe_allow_html=True
)
