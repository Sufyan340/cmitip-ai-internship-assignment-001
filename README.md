# AI Engineering Talent & Salary Insights (2026) — Assignment 001

An introductory data exploration and engineering workspace project built as part of the **CMITIP AI Engineering & AI-Augmented Development Internship**. This repository demonstrates an isolated Conda environment setup, reproducible Python scripting, Jupyter Notebook exploratory data analysis (EDA), and clean Git version control workflows.

---

## Project Structure

```text
Assignment-001/
├── data/
│   └── ai_jobs_2026.csv               # Generated dataset of 120 AI/ML engineering roles
├── notebooks/
│   └── 01_ai_salary_analysis.ipynb    # Kernel verification, pandas EDA, Matplotlib plots & findings
├── src/
│   ├── verify_setup.py                # Verifies Python interpreter and core library versions
│   └── generate_data.py               # Reproducible script to generate the dataset
├── .gitignore                         # Excludes cache, checkpoints, and local IDE settings
└── README.md                          # Project documentation and SDLC AI analysis
```

---

## Environment Setup & Reproduction Steps

1. **Create and Activate an Isolated Conda Environment:**
   ```bash
   conda create --name ENV_SETUP python=3.12 -y
   conda activate ENV_SETUP
   ```

2. **Install Required Dependencies:**
   ```bash
   conda install -c conda-forge numpy pandas matplotlib ipykernel -y
   ```

3. **Register the Jupyter Kernel:**
   ```bash
   python -m ipykernel install --user --name=ENV_SETUP --display-name "Python (ENV_SETUP)"
   ```

4. **Verify Setup & Generate Dataset:**
   ```bash
   python src/verify_setup.py
   python src/generate_data.py
   ```

5. **Run Analysis Notebook:**
   Open `notebooks/01_ai_salary_analysis.ipynb` in VS Code or Jupyter Notebook, select the **`ENV_SETUP`** kernel, and click **Run All**.

---

## How AI Assists Across the Software Development Lifecycle (SDLC)

| SDLC Stage | How AI Assists Engineers | Key Caveat / Human Verification Needed |
| :--- | :--- | :--- |
| **1. Requirements & Planning** | Clarifies ambiguous user stories, drafts technical specifications, and identifies edge cases early. | Business priorities and real user constraints must still be validated by stakeholders. |
| **2. System Architecture & Design** | Suggests modular project structures, database schemas, and API contracts with trade-off comparisons. | Engineers must evaluate scalability, cost, and security trade-offs rather than accepting default patterns. |
| **3. Implementation & Coding** | Accelerates boilerplate generation, data transformations, and refactoring through inline AI assistants. | Every AI-generated snippet must be read, understood, and verified for logic or dependency mismatches. |
| **4. Testing & Quality Assurance** | Generates unit tests, edge-case fixtures, and synthetic datasets to catch regressions quickly. | Passing AI-written tests does not guarantee correctness if the test assertions share the same flawed assumptions. |
| **5. Code Review & Debugging** | Explains stack traces, spots common anti-patterns, and summarizes pull request diffs for faster reviews. | Final merge approval requires human ownership over maintainability and domain correctness. |
| **6. Deployment & Maintenance** | Assists in writing Dockerfiles, CI/CD pipelines, monitoring alerts, and clear user/developer documentation. | Production secrets, access controls, and live rollouts require strict human oversight. |

---

## Request-Response Architecture: Browser to Database & Back

When a user interacts with a web application, a single action travels through four core layers before returning a result:

```text
[Browser / Frontend]  --(1. HTTP Request)-->  [Backend API Server]  --(2. SQL/ORM Query)-->  [Database]
[Browser / Frontend] <--(4. JSON + UI Update)-- [Backend API Server] <--(3. Raw Data Rows)---- [Database]
```

1. **Browser (Client Request):** The user triggers an action (e.g., searching for AI engineer salaries). The browser constructs an HTTP request (`GET /api/salaries?role=AI`) with headers and sends it over HTTPS to the server.
2. **Backend API (Validation & Business Logic):** The API framework (such as FastAPI or Django) receives the request, authenticates the user, validates input parameters, and translates the request into a structured database query.
3. **Database (Storage & Retrieval):** The database engine (such as PostgreSQL) parses the query, uses indexes to locate matching records efficiently, and returns the raw rows back to the API layer.
4. **API to Browser (Serialization & Rendering):** The API formats the raw database rows into a clean **JSON response** with an HTTP status code (`200 OK`), and the browser's JavaScript updates the user interface to display the results.
