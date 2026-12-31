# CareerIQ AI

**Understand the Market. Build Your Skills. Predict Your Career.**

CareerIQ AI is an evidence-led career intelligence platform that helps students and professionals understand their skills, check listing-level academic requirements, discover opportunities, and make informed career decisions. It combines a full-stack application, data engineering, descriptive analytics, explainable statistical baselines, and model evaluation in one responsive workspace.

## Website preview

### Desktop dashboard
![CareerIQ responsive student dashboard](docs/screenshots/dashboard-desktop.png)

### Mobile market intelligence
<img src="docs/screenshots/market-mobile.png" alt="CareerIQ mobile market intelligence filters and metrics" width="340">

### Advanced career planning
![CareerIQ career planning and skill priorities](docs/screenshots/career-planner.png)

*Screenshots use isolated synthetic demonstration accounts and job data, not real personal information or real vacancies.*

## Key features

| Module | What it does |
|---|---|
| Career Planner | Compare role skill fit, saved what-if simulations, skill ROI and interactive skill connections. |
| Jobs & Eligibility | Search job/internship listings, explain published criteria, separate verified alternatives from unknown conditions, save and track applications. |
| Market Intelligence | Filter role, location, company and skill observations; salary quantiles, demand baseline, career risk and CSV export. |
| Portfolio & Learning | Recommend evidence-producing projects, save plans, mark evidence complete, and update profile/roadmap. |
| Interview Practice | Adaptive role-specific question sessions with explainable concept-coverage feedback and history. |
| Resume Intelligence | Parse PDF/DOCX/TXT, review extracted skills, track private versions. |
| Organization Workspaces | Verified recruiter publishing, owned applications, institution drives, admin moderation and analyst data tools. |
| Data Engineering & MLOps | Authorized employer feed refresh, deduplication and snapshot history, verified source links, Ridge/median model evaluation, reference approval and distribution monitoring. |

The app has a compact role-specific sidebar, accessible labels, responsive charts and light/dark modes. It does **not** predict individual hiring probability or fabricate real job openings, hiring cutoffs, salary offers or ATS scores. The interview and Ask Your Data features use transparent deterministic methods; no simulated generative AI output.

## Technology stack

- **Frontend:** Next.js App Router, React, TypeScript, Recharts, Lucide icons, CSS design system.
- **Backend:** Python, FastAPI, REST/OpenAPI, SQLAlchemy, Pydantic, expiring hashed server-side sessions.
- **Database:** PostgreSQL (Docker/production), SQLite (lightweight local), Alembic migrations.
- **Data Science:** NumPy, scikit-learn, Ridge regression, median baseline, skill matching, empirical quantiles, chronological forecasting and distribution comparisons.
- **DevOps:** Docker Compose, GitHub Actions, Pytest, Playwright smoke test.

## Run the project (Windows with Docker Desktop)

### Prerequisites
Install Git and Docker Desktop with Docker Compose. Start Docker Desktop and wait until its engine is running.

### 1. Clone and configure

Open PowerShell:

```powershell
git clone https://github.com/Deepak-yd/CareerIQ.git
cd CareerIQ
Copy-Item .env.example .env
notepad .env
```

Set a strong local database password using URL-safe characters. Keep `DEMO_MODE=true` for the practice dataset. Optionally set private admin and analyst email/password pairs to try organization verification and model tools; passwords must be at least 12 characters. Do not commit `.env`.

### 2. Build and start

```powershell
docker compose up --build
```

The first build downloads dependencies, starts PostgreSQL, applies database migrations, seeds 216 synthetic listings, then starts the web application. Wait until the services are ready.

Open:
- Website: **http://localhost:3000**
- Backend health: http://localhost:8000/health
- API documentation: http://localhost:8000/docs

Register as Student / Fresher to explore the app; no default admin password. For a recruiter or institution account, complete its organization profile before administrator approval.

### 3. Stop or update

```powershell
# Stop the processes without deleting the database
docker compose down

# Update an existing cloned copy
git pull origin main
docker compose up --build
```

Database records are retained in the Docker named volume. Do not run `docker compose down -v` unless you intentionally want to permanently remove local database records.

### Alternative: run without Docker

Requires Python 3.12 and Node 20+ (tested Node 24). Open two terminals from the repository root.

**Terminal 1** — backend:
```powershell
cd apps/api
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m uvicorn app.main:app --port 8000
```

**Terminal 2** — frontend:
```powershell
cd apps/web
npm ci
npm run dev
```

Open http://localhost:3000. SQLite is used by default for this lightweight option, and app startup adds missing core tables. Set environment variables in the backend terminal before startup to provision admin/analyst accounts if needed. If PowerShell blocks activation, use ` .\.venv\Scripts\python.exe -m pip install -r requirements.txt ` and ` .\.venv\Scripts\python.exe -m uvicorn app.main:app --port 8000 `.

## Data modes and live employer boards

**Demo mode** (default) intentionally uses fictional listings and source-tagged synthetic analytics. It does not call employer feeds. For any connected environment use a separate database and set:
```dotenv
DEMO_MODE=false
LEVER_BOARD_SLUGS=authorized-board-slug
```

Configure only employer boards you are authorized to use. Sign in as analyst/admin and open Data Pipeline → Live source refresh. The connector uses the [documented public Lever Postings API](https://github.com/lever/postings-api), validates records, deduplicates by source ID, updates active inventory and reconciles removals only on complete successful refreshes. It retains the official listing URL and extracts explicit skill mentions. Unpublished cutoff rules remain unknown; non-INR/non-annual salaries are not converted. Connected forecasts require at least seven consecutive complete daily board snapshots and are labeled active inventory forecasts, not nationwide hiring volume. Real source availability and scope depend on configured boards; no source is preconfigured.

## Architecture

```mermaid
flowchart LR
  A[Next.js UI] -->|Same-origin REST| B[Next proxy]
  B --> C[FastAPI]
  C --> D[SQLAlchemy]
  D --> E[(PostgreSQL or SQLite)]
  C --> F[Eligibility and career planning]
  C --> G[Resume parser]
  C --> H[Model evaluation and monitoring]
  C --> I[Authorized employer source adapter]
```

- [Original specification](docs/requirements.md)
- [Feature completion and limitations](docs/STATUS.md)
- [Database schema / ER diagram](docs/SCHEMA.md)
- [Verification results](docs/TEST-RESULTS.md)

## Run tests

```powershell
cd apps/api
python -m pip install pytest==8.4.2
python -m pytest -q
cd ../web
npm ci
npm run typecheck
npm run build
```

To run the isolated browser smoke test with both services running:
```powershell
cd apps/web
npm install --no-save playwright
npx playwright install chromium
node tests/browser-smoke.cjs
```

CI runs backend tests and frontend build on pushes. Use a separate synthetic test database. Tests create fictional accounts.

## Cloud deployment

The source includes Dockerfiles, compose configuration and CI. Frontend builds can set `API_BASE_URL` to the backend URL and the backend must set exact `PUBLIC_ORIGIN`, `SECURE_COOKIES=true`, `DATABASE_URL` and optional private privileged-account environment variables. Never put credentials or private resumes in the repository. A production launch still needs verified email/reset, stronger enrollment/identity review, rate-limiting infrastructure, retention/backups, independent security review and authorized real-source configuration. No public live deployment is claimed.
