from typing import TypedDict, List, Dict

class ResumeState(TypedDict):
    jd_text: str
    resume_name: str
    resume_text: str
    skills: List[str]
    similarity_score: float
    evaluation: str
    final_result: Dict