import os
import numpy as np
import pandas as pd

def create_ai_jobs_dataset(output_path="data/ai_jobs_2026.csv"):
    np.random.seed(42)
    n_rows = 120

    roles = ["AI Engineer", "Machine Learning Engineer", "Data Scientist", "NLP Engineer"]
    experience_levels = ["Entry-Level", "Mid-Level", "Senior"]
    work_modes = ["Remote", "Hybrid", "Onsite"]

    data = []
    for i in range(1, n_rows + 1):
        role = np.random.choice(roles, p=[0.35, 0.30, 0.25, 0.10])
        exp = np.random.choice(experience_levels, p=[0.30, 0.45, 0.25])
        mode = np.random.choice(work_modes, p=[0.50, 0.30, 0.20])

        base_salary = {"Entry-Level": 65000, "Mid-Level": 105000, "Senior": 145000}[exp]
        role_bonus = {"AI Engineer": 12000, "Machine Learning Engineer": 10000, "Data Scientist": 5000, "NLP Engineer": 9000}[role]
        mode_adj = {"Remote": 5000, "Hybrid": 2000, "Onsite": 0}[mode]

        salary = int(base_salary + role_bonus + mode_adj + np.random.normal(0, 8000))
        weekly_hours = int(np.clip(np.random.normal(42, 4), 35, 55))

        data.append({
            "job_id": f"AI-{1000 + i}",
            "role": role,
            "experience_level": exp,
            "work_mode": mode,
            "salary_usd": salary,
            "weekly_hours": weekly_hours
        })

    df = pd.DataFrame(data)
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    df.to_csv(output_path, index=False)
    print(f"Dataset generated successfully at '{output_path}' with {len(df)} records.")

if __name__ == "__main__":
    create_ai_jobs_dataset()
