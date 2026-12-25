
import PyPDF2


def extract_resume_text(pdf_file):

    try:
        pdf_reader = PyPDF2.PdfReader(pdf_file)

        resume_text = ""

        for page in pdf_reader.pages:
            text = page.extract_text()

            if text:
                resume_text += text + "\n"

        return resume_text

    except Exception as e:
        return f"Error reading PDF: {str(e)}"
