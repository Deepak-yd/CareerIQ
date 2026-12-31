# CareerIQ implementation status

The original 49-section product brief is in [requirements.md](requirements.md). The connected release includes the core workflows and the advanced intelligence update; remaining production and research work are tracked here rather than exposed as inactive UI controls.

| Scope | Implemented | Remaining |
|---|---|---|
| Foundation & user workflows | Guest market/search, role-specific navigation, expiring HTTP-only sessions, editable profile and core role workspaces. | Verified email/reset, OAuth/MFA, full onboarding wizard, device management. |
| Market & eligibility | Data-driven filters, charts, source-aware rule checks, verified/unknown alternatives, salary observations, risk index. | Broader authorized sources, formal cutoff verification workflow, geospatial maps and costs of living. |
| Career planning | Stored what-if scenarios, opportunity coverage, skill ROI, role/skill connections, gap-based roadmap and portfolio evidence. | Validated market calibration, formal assessments, optimized learning constraints. |
| Job & resume workflow | Search, saved jobs, applications/stage history, PDF/DOCX/TXT parsing, user-confirmed skills, private versions. | External ATS submission, resume builder, OCR, PDF/DOCX report generation. |
| Interview & analytics | Adaptive practice sessions with a documented concept rubric; deterministic natural-language queries. | Optional consented LLM/RAG integration and evaluated coaching methodology. |
| Organization operations | Recruiter publishing and owned applications, administrator verification, institutional drives and registration. | Verified institution enrollment/cohorts, enterprise moderation and retention policies. |
| Data & machine learning | JSON ingestion, configurable public Lever source adapter, deduplication, complete-source snapshot reconciliation, baseline forecasts, Ridge/median evaluation, reference-model distribution comparison. | Scheduled refresh workers, more authorized feeds, sufficient real-data training/evaluation, model artifact serving and advanced model experiments. |
| Quality and deployment | SQLite/PostgreSQL-compatible migrations, Dockerfiles/Compose, CI, API docs, automated tests and actual desktop/mobile screenshots. | PostgreSQL/Docker runtime test and public production cloud deployment, external security review. |

Demo data is fictional. No real company eligibility policies, job opening, salary claim, generative AI response or calibrated individual prediction is fabricated. The connected data adapter is configurable and tested with isolated feed fixtures; an actual employer board must be authorized/configured and verified. The full specification remains the long-term roadmap.
