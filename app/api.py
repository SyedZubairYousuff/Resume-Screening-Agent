from fastapi import FastAPI
from graph import graph
from parser import extract_text
from scorer import calculate_similarity

app = FastAPI()

@app.get("/")
def home():
    return {
        "message": "Resume Screening Agent"
    }


@app.post("/screen")
def screen_resume(
    resume_path: str,
    jd_path: str
):

    resume_text = extract_text(resume_path)

    jd_text = extract_text(jd_path)

    similarity = calculate_similarity(
        jd_text,
        resume_text
    )

    state = {
        "jd_text": jd_text,
        "resume_name": resume_path,
        "resume_text": resume_text,
        "skills": [],
        "similarity_score": similarity,
        "evaluation": "",
        "final_result": {}
    }

    result = graph.invoke(state)

    return result["final_result"]