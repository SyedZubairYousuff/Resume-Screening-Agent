from parser import extract_text

text = extract_text("resumes/sample_resume.txt")

assert len(text) > 0

print("Parser test passed")