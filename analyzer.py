
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def calculate_match(resume_text, job_description):

    documents = [resume_text, job_description]

    vectorizer = TfidfVectorizer(stop_words="english")

    tfidf_matrix = vectorizer.fit_transform(documents)

    similarity = cosine_similarity(
        tfidf_matrix[0:1],
        tfidf_matrix[1:2]
    )

    match_score = round(similarity[0][0] * 100, 2)

    return match_score


def extract_skills(text):

    skills_list = [
        "python", "java", "sql", "machine learning",
        "deep learning", "artificial intelligence",
        "pandas", "numpy", "matplotlib",
        "scikit-learn", "power bi", "excel",
        "html", "css", "javascript",
        "react", "streamlit", "nlp",
        "data analysis", "data visualization",
        "tensorflow", "pytorch", "statistics"
    ]

    text = text.lower()

    found_skills = []

    for skill in skills_list:

        if skill in text:
            found_skills.append(skill.title())

    return found_skills


def compare_skills(resume_skills, job_skills):

    matched = [
        skill for skill in job_skills
        if skill.lower() in [s.lower() for s in resume_skills]
    ]

    missing = [
        skill for skill in job_skills
        if skill.lower() not in [s.lower() for s in resume_skills]
    ]

    return matched, missing
