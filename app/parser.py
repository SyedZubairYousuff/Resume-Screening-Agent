import pdfplumber
from docx import Document
import os


def extract_text(path):

    ext = os.path.splitext(path)[1].lower()

    if ext == ".pdf":

        text = ""

        try:
            with pdfplumber.open(path) as pdf:
                for page in pdf.pages:
                    page_text = page.extract_text()
                    if page_text:
                        text += page_text + "\n"

        except Exception as e:
            print(f"PDF Error: {e}")

        return text

    elif ext == ".docx":

        doc = Document(path)

        return "\n".join(
            paragraph.text
            for paragraph in doc.paragraphs
        )

    elif ext == ".txt":

        with open(
            path,
            "r",
            encoding="utf-8"
        ) as f:

            return f.read()

    return ""