# Database schema
```mermaid
erDiagram
 USERS ||--o{ SESSIONS : owns
 USERS ||--|| USER_PROFILES : has
 USERS ||--o{ JOB_LISTINGS : publishes
 USERS ||--o{ APPLICATIONS : submits
 JOB_LISTINGS ||--o{ APPLICATIONS : receives
 USERS ||--o{ SAVED_JOBS : saves
 JOB_LISTINGS ||--o{ SAVED_JOBS : referenced
 USERS ||--o{ RESUME_VERSIONS : owns
 USERS ||--o{ CAREER_SCENARIOS : simulates
 USERS ||--o{ LEARNING_TASKS : completes
 USERS ||--o{ NOTIFICATIONS : receives
 USERS ||--o{ CAMPUS_DRIVES : publishes
 CAMPUS_DRIVES ||--o{ DRIVE_REGISTRATIONS : receives
 USERS ||--o{ DRIVE_REGISTRATIONS : registers
 USERS ||--o{ MODEL_VERSIONS : evaluates
```
Core tables are SQLAlchemy models in apps/api/app/db.py. Relationships use foreign keys and ownership filters. Unique constraints protect duplicate saves, registrations, learning tasks, user email and application pairs. Login tokens are stored only as SHA-256 digests. Profile academic/skills and listing requirements use JSON for flexible representation; expand to normalized dimensions in subsequent releases. The demo and connected datasets filter on a demo flag; use separate databases in deployed environments.

Advanced tables:
- `source_snapshots`: one complete employer-board inventory per source/day, with active/closed/updated counts and skill/role counts.
- `practice_sessions`: owner-scoped role, questions, answers and rubric feedback.
- `project_plans`: owner-scoped role/project plan and completion evidence; unique user-role pair.
Migration 0002 adds these three tables without touching existing records.
