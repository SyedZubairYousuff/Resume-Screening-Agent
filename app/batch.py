import os
import json
import pandas as pd

from graph import graph
from parser import extract_text
from scorer import calculate_similarity

JD_PATH = "jd/backend_jd.txt"
RESUME_FOLDER = "resumes"
OUTPUT_FOLDER = "outputs"

os.makedirs(OUTPUT_FOLDER, exist_ok=True)

jd_text = extract_text(JD_PATH)

results = []

for filename in os.listdir(RESUME_FOLDER):

    file_path = os.path.join(RESUME_FOLDER, filename)

    if not filename.lower().endswith((".pdf", ".docx", ".txt")):
        continue

    try:
        resume_text = extract_text(file_path)

        similarity = calculate_similarity(
            jd_text,
            resume_text
        )

        state = {
            "jd_text": jd_text,
            "resume_name": filename,
            "resume_text": resume_text,
            "skills": [],
            "similarity_score": similarity,
            "evaluation": "",
            "final_result": {}
        }

        result = graph.invoke(state)

        results.append(result["final_result"])

    except Exception as e:
        print(f"Error processing {filename}: {e}")

# Sort descending by score
results.sort(
    key=lambda x: x["score"],
    reverse=True
)

# JSON output
with open(
    os.path.join(OUTPUT_FOLDER, "ranked_candidates.json"),
    "w",
    encoding="utf-8"
) as f:
    json.dump(results, f, indent=4, ensure_ascii=False)

# CSV output
pd.DataFrame(results).to_csv(
    os.path.join(OUTPUT_FOLDER, "ranked_candidates.csv"),
    index=False
)

print("\nRanking Complete\n")
print(f"Candidates Processed: {len(results)}")