import PyPDF2
import re

def extract_text_from_pdf(file_path):
    text = ""
    with open(file_path, "rb") as file:
        reader = PyPDF2.PdfReader(file)
        for page in reader.pages:
            text += page.extract_text()
    return text.lower()

def extract_keywords(text):
    # Keep only words
    words = re.findall(r"[a-zA-Z]+", text.lower())
    # Filter words longer than 2 letters
    keywords = [word for word in words if len(word) > 2]
    return set(keywords)

def calculate_match(jd_keywords, resume_keywords):
    matched = jd_keywords.intersection(resume_keywords)
    missing = jd_keywords - resume_keywords
    match_percent = (len(matched) / len(jd_keywords)) * 100
    return matched, missing, match_percent


jd = input("Paste Job Description here:\n").lower()

resume_path = input("Enter your resume PDF path: ")

resume_text = extract_text_from_pdf(resume_path)

jd_keywords = extract_keywords(jd)
resume_keywords = extract_keywords(resume_text)

matched, missing, percent = calculate_match(jd_keywords, resume_keywords)

print("\n---- RESULT ----")
print("Match Percentage:", round(percent, 2), "%")
print("\nMatched Keywords:", matched)
print("\nMissing Keywords:", missing)

