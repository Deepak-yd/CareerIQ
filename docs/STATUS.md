# Implementation progress and scope

This is a first connected, testable source release, not a claim that the entire 49-section product brief has shipped. The original is in [requirements.md](requirements.md).

| Scope | Status |
|--|--|
| 1–9: core product, 7 roles, auth, profile, design, public site, personalized dashboard | Working core; onboarding is editable profile, not seven-step wizard. Guest public market and search, role API guards, hashed sessions, synthetic labels. No OAuth, verified email, MFA, reset, device list, drag-drop widget customization. |
| 10–12: market, eligibility, resume | Working filters/charts, rule-by-rule eligibility and unknowns, private file parsing/history/extraction/confirmation; no OCR, advanced embedding model, resume builder, PDF/DOCX export or proprietary ATS claims. |
| 13–24: career, twin/scenario, skills, forecast, salary, location, roadmap | Working skill coverage, scenario history, roadmap/evidence, empirical quantiles, chart-based location analytics, baseline forecast. No calibrated individual predictions, graph optimizer, geospatial map, cost-of-living data, formal assessments, live skill ROI or project generator. |
| 25–29: job portal, applications, AI & interview | Working search/filter/save/apply/stage history, deterministic question answering. No external ATS submission, interview scheduler/coaching, RAG or LLM integration yet. |
| 30–32: recruiter, university, admin | Role-gated job publishing/closing, owned applications, drive creation/registration, verification, audit and model/data operations. Institutional identity and enrollment are self-declared in demo; full verified tenant membership and student cohorts are not implemented. No recruiter ranking of candidates or automated hiring decisions. |
| 33–37: data engineering, database, APIs, ML | Normalized core relational tables with JSON profile/rules; SQLAlchemy/PostgreSQL compatible; validation, ingestion run logs and duplicates. Reproducible Ridge+median evaluation and transparent deterministic analytics. Other ML models, feature store, scheduled pipelines, real-source integrations, MLflow/drift and production model serving still pending. Approval records evaluation only; quantile inference baseline remains active. |
| 38–42: reports, alerts, privacy, demo and workflows | Market CSV, personal JSON export, notifications inbox, isolation tests, demo fixtures. No notification channels, PDF reports, full GDPR lifecycle, live update schedule. |
| 43–49: source, testing, deployment | Monorepo, API docs, lockfile, Docker, initial migration, CI. See test results and limitations. Public production deployment requires separate verified configuration. |

## Next priorities
1. Full verified email/account lifecycle and organization enrollment, database migrations beyond v1, secure deployment.
2. Real source adapters with permissions and freshness, evaluation data and scientific model selection.
3. Expand onboarding, eligibility sources, dashboard drilldowns, assessments, interview and learning features.
4. Optional configurable LLM with source retrieval, explicit limits, consent and secure provider credentials.
5. Complete browser and accessibility coverage and production security/operational review.
