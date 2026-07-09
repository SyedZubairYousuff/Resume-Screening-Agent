from langchain_ollama import ChatOllama

llm = ChatOllama(
    model="gemma:2b",
    temperature=0
)

SKILLS = [
    "python",
    "java",
    "sql",
    "django",
    "fastapi",
    "machine learning",
    "deep learning",
    "tensorflow",
    "pytorch",
    "docker",
    "git"
]

def extract_skills_node(state):
    text = state["resume_text"].lower()

    skills = [
        skill for skill in SKILLS
        if skill in text
    ]

    state["skills"] = skills
    return state


def llm_evaluation_node(state):
    prompt = f"""
You are a recruitment assistant.

Job Description:
{state['jd_text']}

Resume:
{state['resume_text'][:4000]}

Similarity Score:
{state['similarity_score']}

Provide:
1. Strengths
2. Weaknesses
3. Hiring Recommendation
"""

    response = llm.invoke(prompt)

    state["evaluation"] = response.content
    return state


def finalize_node(state):
    state["final_result"] = {
        "resume": state["resume_name"],
        "score": float(round(state["similarity_score"], 2)),
        "skills": state["skills"],
        "evaluation": state["evaluation"]
    }

    return state