# Verification — 31 December 2026

Initial testable release. Tested with isolated synthetic accounts and SQLite only, not live personal data.

- Next.js TypeScript check and optimized production build: **passed**.
- Pytest: **6 integration tests passed**, covering student profile, rule-based eligibility including below-cutoff and unknown requirements, resume parsing/confirmation and ownership, saved jobs, application stages, learning evidence, career scenarios, logout, recruiter verification and owned applications, university drive registration and outside-institution denial, ingestion deduplication, model evaluation/approval, reports, and authorization.
- Initial Alembic SQLite migration and reference dataset seed: **passed**.
- Chromium browser smoke: **passed** at 1440×900 and 390×844. Registered a synthetic student, saved fractional marks and skills, ran a simulation, completed a learning milestone, opened a job eligibility breakdown, uploaded a synthetic resume, confirmed extracted skills, checked dashboard and mobile navigation, set a location filter and refreshed. No browser page errors or horizontal page overflow in the tested views.
- GitHub Actions first run: **passed** (run 53008852794; commit a40f353).
- Docker/PostgreSQL and cloud production deployment were not executed in this verification session.

Run the browser smoke separately after starting both applications in isolated demo mode, using Playwright Chromium:
```sh
cd apps/web
npm install --no-save playwright
npx playwright install chromium
node tests/browser-smoke.cjs
```
Optional `CAREERIQ_URL`, `CHROMIUM_PATH` and `PLAYWRIGHT_MODULE` environment variables can point to an already running isolated instance or installed browser. The test creates a synthetic student and stores test screenshots under the OS temporary directory (Linux paths used here). Do not run against production.

## Advanced intelligence update — 31 December 2026

- **9 backend integration/unit tests passed**: all prior workflows plus advanced scenario persistence and non-mutation of the real profile, skill ROI, knowledge graph, verified/unknown alternatives, portfolio evidence, private adaptive interviews, model reference monitoring, feed validation/idempotency/closure/role access (mocked public API), and minimum historical-snapshot checks.
- SQLite migration 0001 → 0002 plus seed: **passed** with no table deletion.
- Updated TypeScript check and optimized production compilation: **passed**.
- Browser smoke on the updated source: **passed**. In addition to prior checks, verified simplified navigation, the advanced simulator, skill priorities and connections, saved/completed portfolio plans, interview feedback, and eligibility alternatives.
- Source integration is documented and fixture-tested; this environment could not independently verify a real Lever feed. No actual connected employer data or real account was imported.
