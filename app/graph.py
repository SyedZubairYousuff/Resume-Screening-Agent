from langgraph.graph import StateGraph, END

from state import ResumeState
from nodes import (
    extract_skills_node,
    llm_evaluation_node,
    finalize_node
)

builder = StateGraph(ResumeState)

builder.add_node(
    "extract_skills",
    extract_skills_node
)

builder.add_node(
    "llm_evaluation",
    llm_evaluation_node
)

builder.add_node(
    "finalize",
    finalize_node
)

builder.set_entry_point("extract_skills")

builder.add_edge(
    "extract_skills",
    "llm_evaluation"
)

builder.add_edge(
    "llm_evaluation",
    "finalize"
)

builder.add_edge(
    "finalize",
    END
)

graph = builder.compile()