from graph import graph
from parser import extract_text
from scorer import calculate_similarity

JD_PATH = "jd/backend_jd.txt"
RESUME_PATH = "resumes/resume1.pdf"

jd_text = extract_text(JD_PATH)

resume_text = extract_text(RESUME_PATH)

similarity = calculate_similarity(
    jd_text,
    resume_text
)

state = {
    "jd_text": jd_text,
    "resume_name": "10030015.pdf",
    "resume_text": resume_text,
    "skills": [],
    "similarity_score": similarity,
    "evaluation": "",
    "final_result": {}
}

result = graph.invoke(state)

print("\n===== FINAL RESULT =====\n")

for key, value in result["final_result"].items():
    print(f"{key}:")
    print(value)
    print()