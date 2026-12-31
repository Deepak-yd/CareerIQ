# CareerIQ AI
**Understand the Market. Build Your Skills. Predict Your Career.**

An evidence-led career intelligence platform for students, working professionals, recruiters, placement offices, data analysts and administrators. This first runnable release implements a substantial connected subset of the supplied 49-section product specification; see [implementation status](docs/STATUS.md) for honest coverage and remaining work.

## Run
Requires Python 3.12 and Node 20+ (tested Node 24). No paid services or AI key required.
```bash
cd apps/api
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --port 8000
```
Open another terminal:
```bash
cd apps/web
npm ci
npm run dev
```
Open http://localhost:3000. Register a student account and complete My Profile. Open API docs at http://localhost:8000/docs. For local Docker/PostgreSQL use `docker compose up --build` from the repo root after copying the environment example and setting strong database credentials.

### Data and credentials
Default local mode is clearly labeled **synthetic demo**: 216 deterministic fictional job listings are generated once. No real company, vacancy, hiring requirement, salary, employment forecast or performance claim is implied. In connected mode (`DEMO_MODE=false`), synthetic jobs are excluded; import authorized source data with the analyst interface. Do not use demonstration fixtures for employment decisions. Salary units are INR lakh/year, full-time ranges only.

Student/professional/recruiter/university accounts sign up normally. Admin/analyst are provisioned via `ADMIN_EMAIL` + `ADMIN_PASSWORD`, `ANALYST_EMAIL` + `ANALYST_PASSWORD` (at least 12 characters), stored in environment; no default elevated credentials. Organization publishing requires an administrator's manual identity verification. Local sign-up is not email verification; do not treat public account registration as proof of identity. Use an isolated demo database and a separate real-data database.

## Connected features
- Role-specific navigation, responsive dashboard, light/dark theme, account sessions.
- Academic profile and explicit listing-level eligibility with unknown cases preserved; separate readiness breakdown.
- Resume PDF/DOCX/TXT parsing, version history, user-confirmed skills, private exports.
- Job search, pagination, saved listings, applications and stage history.
- Filtered market charts by skill, role, city, industry, work mode and company; CSV download.
- Career recommendations, saved what-if scenarios, skill roadmap and completed evidence feeding profile/dashboard.
- Explainable salary quantiles, transparent demand time-series naive forecast with backtest MAE.
- Recruiter job publishing/closing and owned applications; university campus drive publishing and registration; admin verification.
- Analyst/admin JSON ingestion with duplicate checks, evaluation of Ridge candidate vs median baseline, chronological evaluation, model evaluation approval audit.
- Deterministic natural language analytics queries. No simulated LLM output.

## Architecture
```mermaid
flowchart LR
  A[Next.js browser UI] -->|same-origin cookie REST| B[Next proxy]
  B --> C[FastAPI]
  C --> D[SQLAlchemy]
  D --> E[(SQLite or PostgreSQL)]
  C --> F[Eligibility and analytics]
  C --> G[Resume parsing]
  C --> H[ML evaluation]
```
The session cookie is random, server-side hashed, expiring, HTTP-only; state changes check Origin, account resources are owner-scoped, organization jobs are owner-scoped, and privileged registration is disabled. See [schema](docs/SCHEMA.md) and OpenAPI. Database creation is additive with the initial Alembic migration supplied; run migrations for changes instead of deleting data.

## Tests
```bash
cd apps/api
pip install pytest==8.4.2 httpx==0.28.1
python -m pytest -q
cd ../web
npm ci
npm run typecheck
npm run build
```
Backend integration tests exercise multi-account student, recruiter, university, analyst, admin, data import, model evaluation, exports, privacy, auth and unknown eligibility. CI runs them on each push.

## Deployment
A Docker Compose setup is provided for PostgreSQL, API and web. For cloud hosting deploy the API as a Python app (or its Dockerfile) and frontend as a Next.js project, using the API URL at web build time. Set `DATABASE_URL`, `DEMO_MODE`, `PUBLIC_ORIGIN` (exact frontend HTTPS origin), `SECURE_COOKIES=true`, admin credentials in the API environment, and `API_BASE_URL` at frontend build time. Never set privileged credentials in browser-visible variables; never expose a private DB. Health endpoint `/health`. A production launch still needs email verification/reset, rate-limit infrastructure, consent/identity policies, moderation, stronger organization enrollment verification, security review, backups/retention and independently verified real-data sources. No live deployment is claimed here.
