```text
You are a senior software architect, full-stack developer, data scientist,
machine learning engineer, data engineer, UI/UX designer, DevOps engineer
and product manager.

Your responsibility is to design, develop, test and deploy a complete,
production-oriented, scalable, responsive and fully functional AI-powered
career intelligence platform named "CareerIQ AI".

PRODUCT NAME
CareerIQ AI

TAGLINE
Understand the Market. Build Your Skills. Predict Your Career.

PRODUCT CATEGORY
AI-Powered Career Intelligence, Job Market Analytics, Predictive Career
Planning and Employment Intelligence Platform.

============================================================
1. PROJECT OBJECTIVE
============================================================

Build an intelligent career analytics ecosystem that helps students,
freshers, working professionals, recruiters, universities and placement
departments make data-driven career decisions.

The platform must collect and analyse job market data, employment trends,
salary patterns, skill demand, academic eligibility requirements, company
hiring behaviour, geographical opportunities and candidate profiles.

The platform must provide descriptive analytics, diagnostic analytics,
predictive analytics and prescriptive analytics.

The application must answer questions such as:

- Which skills are currently in demand?
- Which skills are expected to grow in the next two years?
- Which job roles match my qualifications?
- Which companies accept my academic profile?
- Which career path is most suitable for me?
- What salary range could I reasonably expect?
- What skills am I missing?
- How competitive is my target career?
- What happens if I learn a particular skill?
- How can I improve my career readiness?
- Which industries are expanding?
- Which cities provide better career opportunities?
- How does my profile compare with relevant market requirements?
- What should I learn before graduation?
- Which internships match my graduation year?
- Which career paths have transferable skills?

Build the complete application with working frontend, backend, database,
authentication, data pipelines, machine learning models, dashboards,
AI assistant, reporting system and deployment configuration.

Do not deliver only a landing page, static dashboard or disconnected UI.

Every visible button, form, filter, dropdown, navigation item, chart,
search bar, modal and workflow must have functional behaviour.

============================================================
2. RECOMMENDED TECHNOLOGY STACK
============================================================

FRONTEND

- Next.js with App Router
- React.js
- TypeScript
- Tailwind CSS
- Shadcn UI
- Framer Motion
- Lucide React Icons
- TanStack Query
- TanStack Table
- Zustand
- React Hook Form
- Zod
- Apache ECharts
- Plotly.js
- React Flow
- MapLibre GL
- Recharts for simple dashboard visualizations

BACKEND

- Python
- FastAPI
- SQLAlchemy
- Pydantic
- Alembic
- REST APIs
- WebSockets or Server-Sent Events
- Celery
- Redis
- Background task processing
- OpenAPI documentation

DATABASE AND STORAGE

- PostgreSQL
- pgvector for semantic embeddings
- PostGIS for geographical analytics
- Redis for caching
- S3-compatible object storage
- MinIO for local development
- Analytics-ready reporting tables and materialized views

DATA ENGINEERING

- Python
- Pandas
- Polars
- NumPy
- Apache Airflow
- dbt
- Parquet
- Scheduled ETL and ELT pipelines
- Data quality validation
- Incremental data loading

MACHINE LEARNING

- Scikit-learn
- XGBoost
- LightGBM
- CatBoost
- Statsmodels
- Prophet where appropriate
- PyTorch where justified
- Sentence Transformers
- Hugging Face
- spaCy
- SHAP
- Optuna
- MLflow

GENERATIVE AI

- Configurable LLM provider
- Retrieval-Augmented Generation
- Semantic search
- Vector embeddings
- Structured AI responses
- Natural language analytics
- Tool-based AI workflows

DEVOPS

- Docker
- Docker Compose
- GitHub Actions
- Nginx where needed
- AWS, Render or equivalent backend hosting
- Vercel or equivalent frontend hosting
- Managed PostgreSQL
- Environment-based configuration
- Logging and monitoring
- Automated testing

Use compatible stable dependency versions and maintain lockfiles.

Keep the architecture modular. Start with a modular backend application
and separate background workers. Introduce additional services only when
they provide a measurable benefit.

Provide a lightweight local development configuration that can run on
a student laptop without requiring paid cloud services.

============================================================
3. USER ROLES AND PERMISSION MANAGEMENT
============================================================

Implement role-based and resource-level access control.

ROLE 1 — GUEST

- View landing page
- Explore public market analytics
- View limited salary insights
- Explore public career paths
- Search public jobs
- Compare selected job roles
- View product features
- Register
- Login

ROLE 2 — STUDENT / FRESHER

- Create academic profile
- Upload resume
- Analyse resume
- Explore internships
- Check company eligibility
- Manage skills
- Generate career roadmap
- Track learning progress
- Predict salary range
- Explore job opportunities
- Use career simulator
- Take skill assessments
- Track applications
- Receive recommendations
- Download reports
- Use AI career assistant

ROLE 3 — WORKING PROFESSIONAL

- Manage employment history
- Analyse career growth
- Compare salary benchmarks
- Explore career transitions
- Identify transferable skills
- Predict future skill requirements
- Generate upskilling roadmap
- Compare industries
- Simulate job switching
- Track professional development

ROLE 4 — RECRUITER

- Create company profile
- Submit company verification
- Create and manage job listings
- Define eligibility requirements
- View applications to owned jobs
- Search candidates who opted into discovery
- Review skill matching explanations
- Manage interview stages
- View hiring analytics
- Export authorized recruitment reports

ROLE 5 — UNIVERSITY / PLACEMENT OFFICER

- Create institution profile
- Manage authorized student cohorts
- Import student records through CSV
- Analyse placement readiness
- View department-level skill gaps
- Manage campus drives
- Publish authorized opportunities
- Track student applications
- Monitor placement statistics
- Generate institutional reports
- Recommend training programs

ROLE 6 — DATA ANALYST / DATA SCIENTIST

- Access authorized de-identified datasets
- Monitor data pipelines
- Explore aggregated analytics
- Validate data quality
- Train candidate models
- Compare model performance
- Inspect model drift
- Create analytics reports
- Submit models for promotion

ROLE 7 — SUPER ADMIN

- Manage users
- Manage roles and permissions
- Verify recruiters
- Verify institutions
- Manage data sources
- Moderate job listings
- Manage platform configurations
- Manage model versions
- Approve model deployments
- Monitor system health
- Manage notifications
- Review audit logs
- Manage reported content
- Manage platform-wide analytics

Every protected action must be validated by the backend.
Hiding frontend buttons alone is insufficient.

============================================================
4. AUTHENTICATION AND ACCOUNT WORKFLOW
============================================================

Implement the following authentication features:

- Sign up
- Email verification
- Login
- Google OAuth
- Forgot password
- Reset password
- Optional two-factor authentication
- Session management
- Device management
- Logout
- Logout from all devices
- Account deletion
- Account data export
- Privacy preferences
- Consent management

Use secure HTTP-only cookies or an equivalent secure session design,
password hashing through established libraries, session expiry,
rate limiting and verification of protected requests.

USER REGISTRATION WORKFLOW

Landing Page
→ Sign Up
→ Select User Role
→ Enter Account Details
→ Verify Email
→ Complete Role-Specific Onboarding
→ Create Profile
→ Select Career Goals
→ Generate Initial Recommendations
→ Open Personalized Dashboard

Recruiters and institutional accounts must complete verification before
publishing jobs or accessing institution-specific student information.

Privileged administrator and data scientist roles must require an
authorized invitation or administrator approval.

============================================================
5. STUDENT ONBOARDING SYSTEM
============================================================

Build a multi-step onboarding form with progress tracking, autosave,
back navigation and resume-later functionality.

STEP 1 — PERSONAL INFORMATION

- Full name
- Profile picture
- Email
- Optional phone number
- Country
- State
- City
- Preferred work locations
- Preferred work mode
- Preferred language

STEP 2 — ACADEMIC INFORMATION

- University name
- College name
- Degree
- Branch
- Specialization
- Admission year
- Graduation year
- Current semester
- Current academic year
- 10th percentage
- 12th percentage
- Diploma percentage where applicable
- Current CGPA
- CGPA scale
- Active backlogs
- Cleared backlogs
- Education gap

STEP 3 — TECHNICAL SKILLS

- Programming languages
- Frameworks
- Databases
- Cloud platforms
- Data analytics tools
- Machine learning skills
- Cybersecurity skills
- Development tools
- Soft skills
- Skill proficiency
- Years of experience
- Last used date
- Skill evidence

STEP 4 — EXPERIENCE

- Internship history
- Employment history
- Freelancing experience
- Academic projects
- Personal projects
- Open-source contributions
- Research publications
- Certifications
- Hackathons
- Achievements

STEP 5 — CAREER PREFERENCES

- Target job roles
- Target salary
- Preferred industries
- Preferred companies
- Remote or office preference
- Preferred company size
- Relocation preference
- Available learning hours per week
- Career preparation deadline
- Learning budget
- Internship availability

STEP 6 — RESUME AND PROFESSIONAL LINKS

- Upload PDF resume
- Upload DOCX resume
- GitHub profile
- LinkedIn profile
- Portfolio website
- Coding platform profiles

STEP 7 — PROFILE ANALYSIS

Generate:

- Profile completeness
- Resume quality score
- Skill coverage score
- Academic eligibility summary
- Career readiness breakdown
- Recommended job roles
- Missing skills
- Recommended learning roadmap

Allow users to inspect and correct extracted information before saving it.

============================================================
6. UI/UX DESIGN SYSTEM
============================================================

Create a premium, modern, professional SaaS analytics interface.

The design should have the information clarity of professional business
intelligence dashboards and the usability of modern productivity tools.

Avoid excessive gradients, decorative cards, unnecessary animations,
oversized headings and clutter.

COLOR SYSTEM

Primary blue: #2563EB
Secondary indigo: #4F46E5
Accent cyan: #06B6D4
Success green: #10B981
Warning amber: #F59E0B
Danger red: #EF4444

Light background: #F7F9FC
Light surface: #FFFFFF
Dark background: #0B1120
Dark surface: #111827

Primary dark text: #111827
Secondary text: #64748B

TYPOGRAPHY

- Inter or Geist
- Clear typographic hierarchy
- Tabular numbers for financial and analytics metrics
- Consistent font weights
- Readable table and chart labels

LAYOUT

- Collapsible left sidebar
- Fixed top navigation
- Breadcrumb navigation
- Global search
- Notification centre
- Profile dropdown
- AI assistant panel
- Responsive dashboard grid
- Customizable dashboard widgets
- Light and dark mode
- Mobile navigation drawer

COMPONENTS

- KPI cards
- Interactive charts
- Sortable data tables
- Searchable dropdowns
- Filter drawers
- Date range selectors
- Comparison cards
- Progress indicators
- Heatmaps
- Geographical maps
- Skill graphs
- Timeline views
- Kanban boards
- Form steppers
- Confirmation dialogs
- Skeleton loading states
- Error states
- Empty states
- Toast notifications
- Contextual tooltips

Support desktop, laptop, tablet and mobile layouts.

Ensure keyboard navigation, accessible colour contrast, visible focus
states, responsive tables and reduced-motion preferences.

============================================================
7. PUBLIC WEBSITE
============================================================

Build the following public pages:

- Home
- Features
- Job Market
- Salary Explorer
- Career Explorer
- Skill Trends
- Company Explorer
- Internship Explorer
- Resources
- About Us
- Contact
- FAQ
- Privacy Policy
- Terms and Conditions
- Login
- Register

LANDING PAGE SECTIONS

1. Responsive navigation bar
2. Hero section
3. Interactive job market search
4. Product dashboard preview
5. Career intelligence features
6. Trending job roles
7. Fast-growing skills
8. Salary insights
9. Interactive career simulator preview
10. How it works
11. Data methodology and coverage
12. FAQ
13. Call to action
14. Footer

Main buttons:

- Get Started
- Explore Market
- Analyse My Resume
- Discover My Career
- Try Career Simulator
- View Demo

Every button must navigate to a working feature.

Use verified statistics or clearly labelled demonstration statistics.
Do not fabricate testimonials, partnerships or customer counts.

============================================================
8. STUDENT AND PROFESSIONAL SIDEBAR
============================================================

Create the following navigation hierarchy.

OVERVIEW
- Dashboard
- My Profile
- Notifications
- Saved Items

CAREER INTELLIGENCE
- Career Explorer
- Career Recommendations
- Career Digital Twin
- Career Path Comparison
- Career Transition
- Career Risk Analysis
- What-If Simulator

MARKET INTELLIGENCE
- Job Market Overview
- Hiring Trends
- Industry Analytics
- Location Intelligence
- Company Intelligence
- Market Saturation
- Future Job Forecast
- Emerging Technologies

SKILL INTELLIGENCE
- My Skills
- Skill Demand
- Skill Gap Analysis
- Skill Forecast
- Skill ROI Calculator
- Skill Dependency Graph
- Skill Assessments
- Learning Roadmap

SALARY INTELLIGENCE
- Salary Explorer
- Salary Prediction
- Salary Comparison
- Salary Growth Forecast
- Cost of Living Comparison
- Compensation Calculator

JOB AND INTERNSHIP
- Find Jobs
- Find Internships
- Personalized Matches
- Company Eligibility
- Saved Jobs
- Application Tracker
- Interview Tracker
- Job Alerts

RESUME INTELLIGENCE
- Upload Resume
- Resume Analysis
- ATS Compatibility
- Resume Builder
- Resume Comparison
- Job Description Matcher
- Resume Versions

AI TOOLS
- AI Career Assistant
- AI Interview Coach
- AI Learning Planner
- AI Project Recommender
- AI Market Research
- Ask Your Data

REPORTS
- Career Report
- Market Report
- Skill Report
- Salary Report
- Application Report
- Download Centre

SETTINGS
- Account Settings
- Preferences
- Privacy
- Security
- Connected Accounts
- Help and Support
- Logout

Each navigation item must have an implemented page, route,
backend functionality and data source.

============================================================
9. PERSONALIZED MAIN DASHBOARD
============================================================

Create a personalized dashboard that updates when the user's profile,
learning progress, applications or available market data changes.

TOP SECTION

- Personalized greeting
- Profile completion indicator
- Current career goal
- Graduation countdown
- Last data refresh
- Global search
- Date range selector
- Customize dashboard
- Export dashboard

PRIMARY KPI CARDS

1. Career readiness score
2. Resume quality score
3. Skill match percentage
4. Academically eligible listings
5. Matching jobs
6. Matching internships
7. Estimated salary range
8. Missing priority skills
9. Active applications
10. Learning progress

Each KPI should support:

- Click to open detailed analysis
- Historical comparison where available
- Trend indicator
- Explanation tooltip
- Calculation methodology
- Data freshness
- Relevant next action

DASHBOARD CHARTS

- Job demand over time — Line chart
- Skill demand comparison — Horizontal bar chart
- Skill proficiency — Radar chart
- Salary distribution — Histogram
- Industry opportunities — Treemap
- Location opportunities — Interactive map
- Applications by stage — Funnel chart
- Learning progress — Progress chart
- Profile improvement — Area chart
- Career path relationships — Network graph
- Eligibility breakdown — Donut chart

ADDITIONAL WIDGETS

- Top recommended jobs
- Upcoming internship deadlines
- Trending technologies
- Recommended certifications
- Recommended projects
- Priority skills to learn
- Recent application activity
- Upcoming interviews
- Daily learning tasks
- AI-generated career insights
- Market changes affecting the user

Add drag-and-drop widget customization and save dashboard preferences
for each user.

============================================================
10. JOB MARKET INTELLIGENCE MODULE
============================================================

Develop an advanced job market analytics dashboard.

KEY METRICS

- Active job listings
- New listings
- Unique hiring companies
- Job growth rate
- Median advertised salary
- Remote job percentage
- Internship openings
- Entry-level job percentage
- Industry growth
- Most requested skills

FILTERS

- Country
- State
- City
- Industry
- Company
- Job role
- Experience
- Salary range
- Degree
- Graduation year
- Work mode
- Employment type
- Skills
- Date range
- Data source

VISUALIZATIONS

- Job posting trends
- Monthly hiring seasonality
- Year-over-year growth
- City-wise demand heatmap
- Industry-wise hiring distribution
- Company-wise hiring volume
- Most requested skills
- Salary versus experience
- Remote versus onsite distribution
- Emerging role analysis
- Skill co-occurrence network

ADVANCED FEATURES

- Compare multiple job roles
- Compare multiple locations
- Compare different periods
- Save filter combinations
- Download filtered datasets
- Subscribe to market alerts
- Drill down from charts to job listings
- Detect unusual changes in hiring
- Identify emerging job titles
- Display market data coverage and limitations

Provide cross-filtering so selecting a chart segment updates the other
charts and detail tables.

============================================================
11. ACADEMIC ELIGIBILITY INTELLIGENCE ENGINE
============================================================

Build a dedicated eligibility engine for students.

This should be a core differentiating feature of CareerIQ AI.

Allow a student to enter:

- 10th marks
- 12th marks
- Diploma marks
- Graduation CGPA
- Degree
- Branch
- Graduation year
- Backlogs
- Education gap
- Experience
- Internship availability

Extract and store published eligibility requirements for individual
job listings and campus drives.

ELIGIBILITY STATUS

- Eligible
- Ineligible
- Partially verified
- Requirements unavailable
- Manual verification required

Do not assume that every job at a company has the same requirements.

Evaluate eligibility at listing level using a transparent,
deterministic rule engine.

Show a requirement-by-requirement comparison.

Example:

Requirement         Required     Candidate     Status
10th percentage     60%          58%           Not met
12th percentage     60%          57%           Not met
Graduation CGPA     7.0          8.2           Met
Backlogs            0            0             Met
Graduation year     2028         2028          Met

Provide:

- Eligible opportunity count
- Rejection reason breakdown
- Opportunities without published percentage restrictions
- Alternative job recommendations
- Skill-based opportunities
- Off-campus opportunities
- Internship eligibility
- Graduation-year filtering
- Upcoming eligibility deadlines

Every eligibility decision must display its source, verification date,
matched requirements and unresolved conditions.

Never invent company policies.

Missing requirements must remain unknown until verified.

============================================================
12. RESUME INTELLIGENCE AND ATS ANALYSIS
============================================================

Build an NLP-powered resume analysis system.

RESUME WORKFLOW

Upload Resume
→ Validate File
→ Extract Text
→ Identify Sections
→ Extract Candidate Information
→ Normalize Skills
→ User Reviews Extracted Data
→ Match Against Target Roles
→ Generate Analysis
→ Suggest Improvements
→ Save Resume Version
→ Download Updated Resume

Extract:

- Candidate information
- Education
- Technical skills
- Soft skills
- Work experience
- Internships
- Projects
- Certifications
- Achievements
- Professional links
- Relevant keywords

RESUME ANALYSIS COMPONENTS

- Formatting quality
- Section completeness
- Keyword relevance
- Skill coverage
- Project relevance
- Experience relevance
- Quantified achievements
- Grammar and clarity
- Readability
- Duplicate content
- Parsing compatibility
- Job description alignment

Provide an explainable resume score from 0 to 100.

Label it as CareerIQ's estimated compatibility score.
Do not claim access to proprietary ATS scoring systems.

ADVANCED FEATURES

- Resume versus job description comparison
- Missing keyword detection
- Semantic skill matching
- Resume version history
- Resume comparison
- Before-and-after improvement tracking
- Role-specific resume suggestions
- AI-assisted bullet rewriting
- Project description improvement
- Resume templates
- PDF export
- DOCX export

Preserve factual accuracy.
Never fabricate qualifications, employment, skills or achievements.

============================================================
13. CAREER RECOMMENDATION ENGINE
============================================================

Build a hybrid recommendation engine.

INPUT DATA

- Candidate skills
- Education
- Experience
- Projects
- Certifications
- Career interests
- Location preferences
- Salary preferences
- Market demand
- Job requirements
- Learning availability
- Academic eligibility

RECOMMENDATION METHODS

- Content-based filtering
- Semantic similarity
- Skill overlap
- Weighted matching
- Collaborative filtering when sufficient interaction data exists
- Learning-to-rank when labelled outcomes are available

Generate a ranked list of recommended job roles and opportunities.

Each recommendation must include:

- Match score
- Matched skills
- Missing skills
- Academic eligibility
- Relevant experience
- Salary range
- Market demand
- Future demand estimate
- Preparation time
- Required learning effort
- Recommendation explanation

Provide alternative career recommendations based on transferable skills.

Allow users to:

- Save a career
- Set a primary goal
- Compare careers
- Reject irrelevant recommendations
- Provide feedback
- Generate a roadmap
- Explore matching jobs

Use feedback to improve recommendations while preventing repeated
irrelevant suggestions.

============================================================
14. CAREER DIGITAL TWIN
============================================================

Create a dynamic digital representation of a user's professional profile.

The digital twin should contain:

- Academic profile
- Current skills
- Verified skill evidence
- Experience
- Projects
- Certifications
- Learning progress
- Resume quality
- Career goals
- Application history
- Market requirements
- Target role readiness

Generate a baseline career snapshot.

Allow users to simulate future scenarios such as:

- Completing an internship
- Learning Python
- Learning advanced SQL
- Completing a cloud certification
- Building three machine learning projects
- Improving CGPA
- Changing career goals
- Moving to another city
- Increasing weekly learning hours
- Gaining one year of experience

For each scenario calculate:

- Updated skill coverage
- Newly matching opportunities
- Changed eligibility where applicable
- Estimated salary range
- Preparation effort
- Estimated completion date
- Updated readiness score
- Remaining skill gaps

Display:

- Current profile versus simulated profile
- Before-and-after charts
- Career progression timeline
- Scenario comparison table
- Confidence indicators
- Assumptions and limitations

Users should be able to create, rename, save, duplicate and delete
multiple career scenarios.

Simulations are hypothetical estimates. Do not present correlations
between skills and salaries as guaranteed causal improvements.

============================================================
15. WHAT-IF CAREER SIMULATOR
============================================================

Develop an interactive scenario simulation interface.

INPUT CONTROLS

- Skill selection
- Proficiency sliders
- Experience sliders
- CGPA input
- Internship duration
- Number of projects
- Certifications
- Preferred location
- Target industry
- Learning hours per week
- Career preparation budget
- Simulation period

OUTPUT METRICS

- Current versus simulated job matches
- Skill match percentage
- Career readiness
- Estimated salary distribution
- Eligible opportunities
- Recommended job roles
- Learning effort
- Expected preparation duration

Allow comparison of up to five scenarios.

Include:

- Reset simulation
- Save scenario
- Compare scenarios
- Generate learning plan
- Export simulation report
- Apply selected goals to roadmap

Keep simulated information separate from the user's actual profile.

============================================================
16. SKILL INTELLIGENCE MODULE
============================================================

Build a comprehensive skill analytics platform.

MY SKILLS

- Add skill
- Remove skill
- Edit proficiency
- Attach evidence
- Add certification
- Take assessment
- View skill history
- Mark learning progress

SKILL DEMAND ANALYSIS

- Most requested skills
- Fastest-growing skills
- Declining skills
- Industry-specific demand
- Role-specific demand
- Location-specific demand
- Skill salary associations
- Skill combinations
- Emerging technologies

SKILL GAP ANALYSIS

Compare candidate skills with target job requirements.

Classify skills into:

- Strong
- Adequate
- Needs improvement
- Missing
- Optional
- High priority
- Requires verification

Generate a personalized skill priority score using:

- Market demand
- Target role relevance
- Current proficiency gap
- Learning effort
- Prerequisites
- User goals

SKILL DEPENDENCY GRAPH

Create an interactive graph showing learning prerequisites.

Example:

Python
→ NumPy and Pandas
→ Statistics
→ Exploratory Data Analysis
→ Machine Learning
→ Model Deployment
→ MLOps

Each node must provide:

- Description
- Prerequisites
- Estimated learning time
- Learning resources
- Associated job roles
- Practice projects
- Assessment
- Completion status

============================================================
17. SKILL DEMAND FORECASTING
============================================================

Develop time-series forecasting models to estimate future demand
for technical and professional skills.

Forecast periods:

- 3 months
- 6 months
- 12 months
- 24 months when historical data supports it

Compare:

- Seasonal naive baseline
- Moving average baseline
- ARIMA or SARIMA
- Exponential smoothing
- Prophet
- Gradient boosting with lag features
- Neural forecasting only when justified by data volume

Forecast normalized skill demand as a percentage of relevant job
postings, alongside raw posting counts.

Account for:

- Seasonality
- Changes in source coverage
- Duplicate listings
- Industry differences
- Location differences
- Trend changes
- Low sample sizes

Display:

- Historical demand
- Forecast demand
- Prediction intervals
- Growth estimates
- Forecast accuracy
- Model used
- Last training date
- Data coverage

Use rolling time-series validation.

Do not generate long-term forecasts when history is insufficient.

============================================================
18. SKILL ROI CALCULATOR
============================================================

Build a calculator that helps users prioritize learning investments.

INPUTS

- Current skills
- Proposed skill
- Learning cost
- Certification cost
- Learning hours
- Current salary if applicable
- Target role
- Location
- Experience
- Opportunity cost

OUTPUTS

- Additional matching jobs
- Estimated salary association
- Learning cost
- Learning duration
- Estimated payback scenarios
- Demand growth
- Skill relevance
- ROI range
- Alternative skills

Compare multiple skills side by side.

Provide conservative, typical and optimistic scenarios.

Display the calculation formula, assumptions, sample size and uncertainty.

Clearly separate observed salary differences from causal salary gains.

============================================================
19. SALARY INTELLIGENCE AND PREDICTION
============================================================

Create a complete salary analytics module.

FILTERS

- Job title
- Experience
- Company
- Industry
- Location
- Skills
- Education
- Employment type
- Work mode
- Company size

METRICS

- Median salary
- Mean salary
- 25th percentile
- 75th percentile
- Salary distribution
- Entry-level salary
- Experience-based salary
- Salary growth
- Advertised salary coverage

Implement salary prediction using:

- Linear regression baseline
- Random Forest
- XGBoost
- LightGBM
- CatBoost
- Quantile regression

Evaluate models using:

- MAE
- RMSE
- R-squared
- Quantile loss
- Prediction interval coverage

Use only appropriately labelled compensation data.

Normalize:

- Currency
- Annual and monthly compensation
- Experience
- Base salary
- Variable salary
- Total compensation
- Salary ranges

Support Indian salary formats including INR, monthly salary and LPA.

Display salary predictions as ranges with explanations and uncertainty.

COMPENSATION CALCULATOR

Allow users to compare:

- Base pay
- Variable pay
- Joining bonus
- Benefits
- Estimated deductions
- Monthly gross pay
- Annual compensation
- Estimated living expenses

Use configurable assumptions and clearly identify estimates.

============================================================
20. LOCATION AND GEOSPATIAL INTELLIGENCE
============================================================

Create an interactive map-based analytics system.

Show:

- Job concentration
- Internship concentration
- Salary distribution
- Technology hubs
- Remote job availability
- Hiring companies
- Industry clusters
- Skill demand by location
- Cost of living
- Estimated disposable income

Support comparison of cities such as:

- Bengaluru
- Hyderabad
- Pune
- Chennai
- Mumbai
- Delhi NCR
- Kolkata
- Dhanbad
- Other available locations

Allow users to compare cities using:

- Matching opportunities
- Median salary
- Estimated rent
- Transportation cost
- Living expenses
- Salary after estimated expenses
- Target industry concentration
- Remote opportunity availability

Display source dates and geographical coverage.

Do not invent unavailable local cost-of-living information.

============================================================
21. COMPANY INTELLIGENCE MODULE
============================================================

Create individual company analytics pages.

Each company page should include:

- Company overview
- Industry
- Company size
- Headquarters
- Available locations
- Active jobs
- Active internships
- Historical hiring trends
- Commonly requested skills
- Salary distribution
- Published eligibility requirements
- Graduation-year opportunities
- Work mode distribution
- Application links
- Hiring seasonality
- Data verification status

ADVANCED FEATURES

- Compare companies
- Follow companies
- Company hiring alerts
- Hiring trend forecasting
- Company-specific skill analysis
- Personalized company match
- Recruitment timeline
- Upcoming application deadlines

Forecast hiring seasons only when supported by historical evidence.

Distinguish historical trends from confirmed upcoming recruitment drives.

============================================================
22. JOB MARKET SATURATION AND CAREER RISK
============================================================

Build an explainable market competition analysis module.

Use available indicators such as:

- Number of openings
- Verified applicant counts
- Number of qualified applicants where authorized
- Job growth rate
- Entry-level opportunities
- Skill supply indicators
- Industry concentration
- Posting duration

Create a competition index with transparent weights.

Classify market conditions into:

- Lower observed competition
- Moderate observed competition
- Higher observed competition
- Insufficient data

Do not claim to measure applicant competition based only on job listings.

CAREER RISK ANALYSIS

Analyse:

- Declining job posting demand
- Declining skill demand
- Industry concentration
- Skill transferability
- Demand volatility
- Geographic concentration
- Technology changes

Recommend:

- Alternative skills
- Adjacent job roles
- Reskilling opportunities
- Transferable skill combinations
- Diversification strategies

Explain the evidence behind every risk indicator.

============================================================
23. PERSONALIZED LEARNING ROADMAP
============================================================

Generate an adaptive career learning roadmap.

INPUTS

- Current skills
- Target job role
- Available hours
- Graduation date
- Preparation deadline
- Learning budget
- Skill gaps
- Preferred learning format

Generate:

- Daily tasks
- Weekly learning goals
- Monthly milestones
- Practice exercises
- Mini projects
- Major projects
- Assessments
- Revision schedules
- Interview preparation
- Recommended resources

ROADMAP VIEWS

- Timeline
- Calendar
- Kanban
- Dependency graph
- Checklist

A user must be able to:

- Start a task
- Complete a task
- Reschedule a task
- Add a custom task
- Upload project evidence
- Take an assessment
- Pause roadmap
- Regenerate remaining roadmap
- Change target career
- Track progress

When a task is completed:

Update learning progress
→ Update skill evidence
→ Recalculate relevant skill coverage
→ Update career readiness
→ Refresh job recommendations
→ Update dashboard
→ Suggest the next learning task

Do not automatically mark self-reported learning as verified proficiency.

============================================================
24. AI PROJECT RECOMMENDATION ENGINE
============================================================

Recommend portfolio projects based on:

- Target career
- Existing skills
- Missing skills
- Market demand
- Available time
- Experience level
- Project difficulty
- Industry preference

Each recommended project must include:

- Project title
- Problem statement
- Business use case
- Suggested dataset
- Technology stack
- Functional requirements
- Advanced features
- Implementation roadmap
- Expected deliverables
- Evaluation metrics
- GitHub documentation structure
- Resume bullet suggestions

Include beginner, intermediate and advanced difficulty levels.

Allow users to save projects, start projects, track milestones and
attach completed project links.

============================================================
25. JOB AND INTERNSHIP PORTAL
============================================================

Create a complete job discovery platform.

JOB LISTING PAGE

- Search
- Advanced filtering
- Sorting
- Pagination
- Saved jobs
- Recently viewed jobs
- Recommended jobs
- Similar jobs
- Deadline reminders

JOB CARD

- Company name
- Logo where authorized
- Job title
- Location
- Salary range
- Experience
- Work mode
- Required skills
- Match percentage
- Eligibility status
- Posted date
- Application deadline
- Source
- Save button
- Apply button

JOB DETAILS PAGE

- Full description
- Responsibilities
- Required qualifications
- Preferred qualifications
- Required skills
- Benefits
- Compensation
- Application process
- Eligibility comparison
- Resume match
- Missing skills
- Preparation recommendations

INTERNSHIP-SPECIFIC FILTERS

- Graduation year
- Current academic year
- Internship duration
- Stipend
- Paid or unpaid
- Remote or onsite
- Start date
- PPO availability where published
- Branch eligibility
- Application deadline

APPLICATION WORKFLOW

For internal employer listings:

Open Job
→ Check Requirements
→ Select Resume
→ Complete Application
→ Review Application
→ Confirm Submission
→ Store Application
→ Notify Recruiter
→ Update Application Tracker

For external listings:

Open Job
→ View Original Source
→ Open External Application Link
→ Allow User to Confirm Submission
→ Update Tracker

Never mark an external application as submitted without user confirmation
or verified integration evidence.

============================================================
26. APPLICATION TRACKING SYSTEM
============================================================

Build a drag-and-drop Kanban board.

APPLICATION STAGES

- Saved
- Preparing
- Applied
- Assessment
- Shortlisted
- Interview Scheduled
- Interview Completed
- Offer Received
- Accepted
- Rejected
- Withdrawn

Each application should contain:

- Company
- Job title
- Application date
- Job link
- Resume version
- Current status
- Interview date
- Recruiter contact
- Notes
- Salary offered
- Follow-up reminder
- Status history

APPLICATION ANALYTICS

- Total applications
- Response rate
- Shortlisting rate
- Interview conversion
- Offer conversion
- Average response time
- Resume version performance
- Rejection trends
- Application source performance

Prevent users from modifying official recruiter decisions.
Keep personal tracking notes separate from employer-controlled statuses.

============================================================
27. AI CAREER ASSISTANT
============================================================

Create a conversational AI assistant named "IQ Assistant".

The assistant must understand the user's authorized profile, goals,
skills, saved jobs, market analytics and learning history.

Support questions such as:

- Which companies match my academic qualifications?
- Can I apply for software jobs if I have less than 60% in 12th?
- Which internships match my 2028 graduation year?
- What skills should I learn for data science?
- Compare data analytics and cybersecurity.
- How can I prepare for a higher-paying entry-level role?
- Which skills are growing in Hyderabad?
- Generate a three-month learning roadmap.
- Analyse my resume for this job.
- Why has my career readiness score decreased?

AI CAPABILITIES

- Context-aware conversations
- Retrieval-Augmented Generation
- Market data retrieval
- Profile analysis
- Job comparison
- Learning plan generation
- Resume assistance
- Chart generation
- Report generation
- Conversation history
- Follow-up questions
- Source citations

Use approved backend tools to access structured data.

Do not allow unrestricted SQL execution.

Ensure every data query is scoped to the user's permissions.

Require user confirmation before submitting applications, sharing
information or performing significant external actions.

Treat uploaded documents, job descriptions and retrieved text as
untrusted content.

If an AI provider is unavailable, provide working deterministic
analytics and template-based recommendations, clearly labelled.

============================================================
28. NATURAL LANGUAGE BUSINESS INTELLIGENCE
============================================================

Build an "Ask Your Data" module.

Users should be able to enter questions such as:

- Show Python job demand for the last twelve months.
- Compare Java and Python salaries.
- Show the top ten skills requested for data analysts.
- Compare hiring trends in Pune and Hyderabad.
- Show internships matching my graduation year.
- Explain changes in SQL demand.

WORKFLOW

User Question
→ Identify Analytical Intent
→ Map to Approved Dataset and Metrics
→ Generate Validated Query Plan
→ Execute Read-Only Query
→ Validate Result
→ Select Visualization
→ Generate Insight
→ Display Data Source

Support:

- Tables
- Line charts
- Bar charts
- Pie charts where appropriate
- Heatmaps
- Scatter plots
- KPI cards
- Downloadable CSV

Allow users to save generated charts to their dashboard.

============================================================
29. AI INTERVIEW COACH AND SKILL ASSESSMENT
============================================================

Build a role-specific interview preparation system.

INTERVIEW TYPES

- HR interview
- Technical interview
- Behavioural interview
- SQL interview
- Python interview
- Data analytics interview
- Machine learning interview
- Project-based interview
- Resume-based interview

FEATURES

- Personalized questions
- Difficulty selection
- Timed assessments
- Multiple-choice questions
- Written answers
- Technical exercises
- Answer evaluation
- Explanation and feedback
- Topic-level performance
- Improvement recommendations
- Question history
- Mock interview reports

Use explicit scoring rubrics.

Differentiate AI-generated feedback from verified assessment results.

Store assessment attempts and use relevant results to update skill
evidence and learning recommendations.

============================================================
30. RECRUITER DASHBOARD
============================================================

RECRUITER SIDEBAR

- Dashboard
- Company Profile
- Verification
- Post Job
- Manage Jobs
- Internships
- Candidate Applications
- Candidate Search
- Interview Management
- Offers
- Hiring Analytics
- Reports
- Team Members
- Settings

RECRUITER WORKFLOW

Register Company
→ Submit Verification
→ Admin Verification
→ Create Job
→ Define Requirements
→ Publish Job
→ Receive Applications
→ Review Candidates
→ Schedule Interview
→ Record Feedback
→ Issue Offer
→ Close Recruitment

DASHBOARD METRICS

- Active jobs
- Total applications
- Applications per job
- Candidates under review
- Shortlisted candidates
- Interviews scheduled
- Offers issued
- Offers accepted
- Average hiring duration
- Skill availability

Candidate matching must explain job-related qualifications.

Do not automatically reject candidates based on predictive scores or
sensitive personal attributes.

Require meaningful human review for hiring decisions.

============================================================
31. UNIVERSITY AND PLACEMENT DASHBOARD
============================================================

UNIVERSITY SIDEBAR

- Dashboard
- Student Management
- Departments
- Batch Management
- Placement Readiness
- Skill Gap Analysis
- Company Management
- Campus Drives
- Eligibility Management
- Internship Tracking
- Training Programs
- Placement Records
- Reports
- Settings

FEATURES

- Bulk student import
- CSV validation
- Duplicate student detection
- Department comparison
- Graduation-year analysis
- Student readiness distribution
- Skill deficiency heatmap
- Placement percentage
- Salary distribution
- Company-wise selection
- Internship participation
- Training recommendation
- Campus drive notifications

CAMPUS DRIVE WORKFLOW

Placement Officer Creates Drive
→ Adds Verified Company Details
→ Defines Eligibility Rules
→ Publishes Drive
→ System Evaluates Student Eligibility
→ Eligible Students Receive Notifications
→ Students Register
→ Placement Officer Reviews Registrations
→ Company Conducts Selection
→ Results Uploaded
→ Students Notified
→ Placement Statistics Updated

Restrict student-level information to authorized staff and approved
institutional purposes.

============================================================
32. SUPER ADMIN DASHBOARD
============================================================

ADMIN SIDEBAR

PLATFORM
- Overview
- Users
- Roles and Permissions
- Recruiters
- Universities
- Job Listings
- Reports and Complaints

DATA MANAGEMENT
- Data Sources
- Data Ingestion
- ETL Pipelines
- Dataset Management
- Data Quality
- Duplicate Records
- Data Coverage
- Scheduled Jobs

MACHINE LEARNING
- Model Registry
- Training Jobs
- Model Comparison
- Model Performance
- Model Drift
- Feature Management
- Prediction Monitoring
- Model Deployment

SYSTEM
- API Monitoring
- Background Workers
- Database Health
- Storage Usage
- AI Usage
- Notifications
- Audit Logs
- System Settings
- Backup Management

Every administrative modification must generate an audit record.

Support approval, rejection, suspension, restoration, filtering,
pagination, authorized exports and action history.

============================================================
33. DATA COLLECTION AND DATA ENGINEERING
============================================================

Design a real data ingestion architecture.

Support:

- Licensed job listing APIs
- Public employment datasets
- Government open data
- Authorized company career feeds
- Public research datasets
- Kaggle datasets with compatible licences
- Employer-submitted jobs
- University campus drives
- CSV and Excel uploads
- User-authorized integrations

Do not bypass access restrictions, authentication, robots policies
or source usage restrictions.

DATA PIPELINE

Source Registration
→ Source Validation
→ Raw Data Collection
→ Raw Data Storage
→ Schema Validation
→ Data Cleaning
→ Duplicate Detection
→ Job Title Normalization
→ Skill Extraction
→ Salary Normalization
→ Location Standardization
→ Eligibility Extraction
→ Data Quality Validation
→ PostgreSQL Storage
→ Analytics Tables
→ ML Feature Generation
→ Dashboard Refresh

Implement three logical data layers:

BRONZE
Raw source records with timestamps and provenance.

SILVER
Cleaned, normalized and deduplicated records.

GOLD
Aggregated analytics tables and model-ready datasets.

DATA QUALITY CHECKS

- Missing values
- Duplicate records
- Invalid salaries
- Impossible dates
- Invalid locations
- Expired jobs
- Inconsistent currencies
- Incorrect experience ranges
- Broken application links
- Unexpected schema changes
- Sudden changes in source volume

Provide data quality scores and quarantine invalid records.

Make ingestion jobs idempotent and support retries, incremental loading,
failure recovery and execution logs.

============================================================
34. DATABASE DESIGN
============================================================

Design a normalized PostgreSQL database.

Create actual SQLAlchemy models, migrations, foreign keys, indexes,
constraints and relationships.

AUTHENTICATION TABLES

- users
- roles
- permissions
- user_roles
- role_permissions
- sessions
- verification_tokens
- password_reset_tokens
- user_consents

PROFILE TABLES

- user_profiles
- education_records
- academic_results
- work_experiences
- internships
- projects
- certifications
- achievements
- career_preferences
- career_goals
- profile_snapshots

SKILL TABLES

- skills
- skill_aliases
- skill_categories
- user_skills
- skill_evidence
- skill_dependencies
- skill_assessments
- assessment_questions
- assessment_attempts
- assessment_answers

COMPANY AND JOB TABLES

- companies
- company_locations
- company_verifications
- company_members
- industries
- job_roles
- job_role_aliases
- job_listings
- job_skills
- job_eligibility_rules
- job_salary_ranges
- job_source_records
- job_status_history
- company_followers
- saved_jobs

APPLICATION TABLES

- applications
- application_history
- application_notes
- interview_schedules
- interview_feedback
- job_offers
- application_reminders

RESUME TABLES

- resumes
- resume_versions
- resume_parsed_data
- resume_analysis
- resume_job_matches
- resume_recommendations

ANALYTICS TABLES

- locations
- salary_observations
- cost_of_living_records
- skill_demand_history
- job_demand_history
- hiring_trends
- company_hiring_history
- market_snapshots
- competition_metrics
- role_statistics

MACHINE LEARNING TABLES

- ml_models
- model_versions
- training_runs
- model_metrics
- feature_definitions
- prediction_logs
- model_drift_logs
- model_approvals
- forecast_results
- recommendation_results
- recommendation_feedback

CAREER PLANNING TABLES

- career_paths
- career_recommendations
- digital_twins
- career_scenarios
- scenario_results
- learning_roadmaps
- learning_milestones
- learning_tasks
- learning_resources
- learning_progress
- recommended_projects

UNIVERSITY TABLES

- universities
- university_members
- departments
- batches
- student_enrollments
- campus_drives
- campus_drive_rules
- drive_registrations
- placement_results
- training_programs

AI TABLES

- ai_conversations
- ai_messages
- ai_tool_calls
- knowledge_documents
- document_chunks
- document_embeddings
- ai_feedback

SYSTEM TABLES

- notifications
- notification_preferences
- dashboard_layouts
- saved_filters
- saved_charts
- generated_reports
- data_sources
- ingestion_runs
- raw_records
- data_quality_issues
- background_jobs
- audit_logs
- system_settings

Use appropriate UUID primary keys, created_at, updated_at, unique
constraints, foreign keys and deletion policies.

Add tenant isolation for institutions and recruiters.

Create analytics fact and dimension tables where useful.

Document the complete database schema with an ER diagram.

============================================================
35. BACKEND API DEVELOPMENT
============================================================

Implement versioned REST APIs under /api/v1.

AUTHENTICATION

POST /auth/register
POST /auth/login
POST /auth/logout
POST /auth/refresh
POST /auth/verify-email
POST /auth/forgot-password
POST /auth/reset-password
GET  /auth/me

PROFILE

GET    /profile
PATCH  /profile
POST   /profile/education
POST   /profile/experience
POST   /profile/projects
POST   /profile/certifications
GET    /profile/completeness
GET    /profile/readiness

DASHBOARD

GET  /dashboard/overview
GET  /dashboard/widgets
PUT  /dashboard/layout
GET  /dashboard/insights

JOBS

GET    /jobs
GET    /jobs/{id}
GET    /jobs/{id}/eligibility
GET    /jobs/{id}/match
POST   /jobs/{id}/save
DELETE /jobs/{id}/save
POST   /jobs/{id}/apply

MARKET

GET /market/overview
GET /market/trends
GET /market/industries
GET /market/locations
GET /market/companies
GET /market/competition
GET /market/forecast

SKILLS

GET   /skills
POST  /skills
GET   /skills/demand
GET   /skills/gaps
GET   /skills/forecast
GET   /skills/dependencies
POST  /skills/roi
POST  /skills/assessment

RESUME

POST /resumes/upload
POST /resumes/{id}/analyse
GET  /resumes/{id}/results
POST /resumes/{id}/match
POST /resumes/{id}/improve
GET  /resumes/{id}/versions
GET  /resumes/{id}/download

CAREER

GET  /career/recommendations
POST /career/compare
GET  /career/digital-twin
POST /career/simulate
GET  /career/scenarios
POST /career/roadmap
GET  /career/risk
GET  /career/projects

SALARY

GET  /salary/statistics
POST /salary/predict
POST /salary/compare
POST /salary/compensation

APPLICATIONS

GET    /applications
POST   /applications
PATCH  /applications/{id}
GET    /applications/analytics
POST   /applications/{id}/reminders

AI

POST /ai/chat
GET  /ai/conversations
POST /ai/analytics
POST /ai/interview
POST /ai/learning-plan
POST /ai/project-recommendations

REPORTS

POST /reports/generate
GET  /reports
GET  /reports/{id}/download

Implement all additional CRUD endpoints required for recruiters,
universities, administrators, assessments, models, notifications,
data pipelines and dashboard management.

Every endpoint must include:

- Input validation
- Output schema
- Authentication where required
- Authorization
- Error handling
- Pagination where applicable
- Filtering
- Consistent response formats
- API documentation
- Automated tests

============================================================
36. MACHINE LEARNING MODEL DEVELOPMENT
============================================================

Build independent, reproducible ML pipelines.

MODEL 1 — SALARY PREDICTION

Problem type: Regression
Target: Annual compensation
Algorithms: Linear regression, CatBoost, XGBoost
Metrics: MAE, RMSE, R-squared and interval coverage

MODEL 2 — JOB RECOMMENDATION

Problem type: Recommendation and ranking
Methods: Semantic similarity, weighted skill matching, hybrid ranking
Metrics: Precision@K, Recall@K, NDCG@K

MODEL 3 — SKILL DEMAND FORECASTING

Problem type: Time-series forecasting
Methods: Seasonal naive, ARIMA, Prophet, gradient boosting
Metrics: MAE, WAPE, MASE

MODEL 4 — JOB DEMAND FORECASTING

Problem type: Time-series forecasting
Target: Future job posting volume by role and location
Metrics: MAE, RMSE, forecast interval coverage

MODEL 5 — RESUME SKILL EXTRACTION

Problem type: NLP and entity extraction
Methods: spaCy, dictionaries, transformer models
Metrics: Precision, Recall, F1-score

MODEL 6 — RESUME TO JOB MATCHING

Problem type: Semantic similarity and ranking
Methods: Sentence embeddings and structured skill comparison
Metrics: NDCG, Recall@K and human relevance evaluation

MODEL 7 — JOB ROLE CLASSIFICATION

Problem type: Multiclass classification
Input: Job titles and descriptions
Methods: TF-IDF, Logistic Regression, transformer embeddings
Metrics: Macro F1-score and confusion matrix

MODEL 8 — SKILL CLUSTERING

Problem type: Unsupervised learning
Methods: K-Means, hierarchical clustering, HDBSCAN
Purpose: Discover related skill groups
Metrics: Silhouette score, stability and human review

MODEL 9 — MARKET ANOMALY DETECTION

Problem type: Anomaly detection
Methods: Isolation Forest and statistical change detection
Purpose: Identify unusual hiring and demand changes

MODEL 10 — CAREER TRANSITION RECOMMENDATION

Problem type: Graph analytics and recommendation
Methods: Skill similarity, role graphs and path optimization
Purpose: Identify feasible career transitions

MODEL 11 — APPLICATION OUTCOME ANALYTICS

Use only sufficient, consented and representative historical
application outcomes.

Provide personal application funnel insights and aggregate patterns.

Avoid unsupported individual hiring probability predictions.
Do not supply automated employment decisions to recruiters.

MODEL 12 — LEARNING TIME ESTIMATION

Estimate task completion duration using skill difficulty,
prerequisites, available hours and authorized historical learning data.

Use transparent default estimates when labelled data is insufficient.

MODEL DEVELOPMENT WORKFLOW

Data Collection
→ Data Validation
→ Exploratory Data Analysis
→ Feature Engineering
→ Train/Validation/Test Split
→ Baseline Model
→ Candidate Model Training
→ Hyperparameter Tuning
→ Evaluation
→ Error Analysis
→ Explainability
→ Model Registration
→ Approval
→ Deployment
→ Monitoring
→ Retraining

Prevent target leakage.

Use chronological splits for time-dependent data and grouped splits
where duplicate companies or listings would distort evaluation.

Compare every advanced model against a simple baseline.

Register models in MLflow.

Save:

- Dataset version
- Feature schema
- Training configuration
- Model artifact
- Evaluation metrics
- Training timestamp
- Model version
- Known limitations
- Explanations

If a model cannot be trained due to insufficient data, implement a
transparent baseline and clearly mark the trained model as unavailable.

Never invent model accuracy values.

============================================================
37. EXPLAINABLE AI AND SCORING SYSTEM
============================================================

Implement transparent scoring systems.

Example configurable career readiness formula:

Technical skill coverage       30%
Project relevance              20%
Assessment evidence            15%
Relevant experience            15%
Resume quality                 10%
Learning milestones            10%

Total                         100%

Normalize each component to a 0–100 scale.

Treat academic eligibility as a separate listing-specific decision.

Do not permanently reduce general career readiness because of school
percentages or unrelated demographic characteristics.

Provide:

- Score breakdown
- Factors increasing score
- Factors decreasing score
- Missing information
- Improvement suggestions
- Historical score changes
- Calculation formula
- Score version

Use SHAP or suitable feature explanations for supported ML models.

Distinguish between:

- Rule-based scores
- Statistical estimates
- Machine learning predictions
- AI-generated recommendations
- Verified facts

============================================================
38. REPORTING AND EXPORT SYSTEM
============================================================

Generate professional downloadable reports.

REPORT TYPES

- Personalized career report
- Resume analysis report
- Salary prediction report
- Skill gap report
- Job market report
- Company comparison report
- Career simulation report
- Application performance report
- University placement report
- Recruiter hiring report
- Model performance report

EXPORT FORMATS

- PDF
- CSV
- Excel
- PNG for charts

Each report should contain:

- Title
- Generation date
- Selected filters
- Executive summary
- Key metrics
- Charts
- Detailed findings
- Recommendations
- Methodology
- Data sources
- Limitations

Support scheduled reports with user-controlled delivery preferences.

============================================================
39. NOTIFICATION SYSTEM
============================================================

Implement in-app notifications and configurable email notifications.

Notification categories:

- New matching job
- New matching internship
- Application deadline
- Resume analysis completed
- Assessment completed
- Interview reminder
- Application status changed
- New campus drive
- Skill demand change
- Learning task due
- Weekly career summary
- Market report available
- Account security notification

Users must be able to:

- Mark as read
- Mark all as read
- Delete notifications
- Configure notification frequency
- Enable or disable categories
- Manage delivery channels

============================================================
40. DATA PRIVACY AND SECURITY
============================================================

Implement privacy-by-design principles.

- Secure password handling
- Role-based authorization
- Resource ownership verification
- Organization isolation
- Secure file storage
- Request validation
- Parameterized database queries
- Rate limiting
- Secure session handling
- CSRF protection where applicable
- Restricted CORS configuration
- Security headers
- File size limits
- File type validation
- Restricted document processing
- Audit logging
- Personal data minimization
- Consent management
- Account deletion
- Data export
- Configurable data retention
- Secret management

Never expose passwords, API keys, database credentials or private
resume content in client-side code or logs.

Do not use sensitive personal characteristics to rank job candidates.

Allow users to control recruiter visibility and AI processing consent.

============================================================
41. DEMONSTRATION DATA
============================================================

Provide a reproducible synthetic data generator for local development.

Support a lightweight default dataset and an optional large dataset.

LARGE DEMO DATASET TARGET

- 10,000 fictional candidate profiles
- 50,000 fictional job listings
- 5,000 fictional internship listings
- 500 fictional companies
- 250 job roles
- 1,000 normalized skills
- 100 locations
- 36 months of historical market data
- 25,000 application records
- 10 fictional universities

Generate logically consistent relationships between salaries,
experience, skills, industries, locations and hiring periods.

Create sample accounts for every role in development mode.

DEMO STUDENT PROFILE

Name: Deepak
Degree: B.Tech
Branch: Computer Science and Engineering
Graduation Year: 2028
Current Status: Pre-final year
10th Percentage: 58% (illustrative)
12th Percentage: 57% (illustrative)
CGPA: 8.2 (illustrative)

Skills:

- Python
- SQL
- Java
- HTML
- CSS
- JavaScript
- Power BI
- Docker

Career interests:

- Data Analyst
- Data Scientist
- Software Engineer
- Security Engineer
- Cybersecurity Analyst

Preferred locations:

- Bengaluru
- Hyderabad
- Pune
- Delhi NCR
- Kolkata
- Remote

Target Salary: ₹15 LPA

Use this fictional profile to demonstrate eligibility filtering,
career simulation, skill recommendations and roadmap generation.

Clearly label all synthetic data as DEMO DATA.

Maintain separate demo and real-data environments.
Never mix synthetic performance claims with real market statistics.

============================================================
42. COMPLETE CROSS-MODULE WORKFLOWS
============================================================

WORKFLOW A — NEW STUDENT

Register
→ Verify Email
→ Complete Profile
→ Upload Resume
→ Extract Skills
→ Confirm Extracted Information
→ Select Career Goal
→ Evaluate Eligibility
→ Analyse Skill Gap
→ Generate Recommendations
→ Predict Salary Range
→ Generate Roadmap
→ Update Dashboard

WORKFLOW B — NEW JOB ARRIVES

Ingest Job
→ Validate Source
→ Remove Duplicates
→ Extract Skills
→ Extract Eligibility Rules
→ Normalize Salary
→ Store Job
→ Update Market Analytics
→ Recalculate Relevant Matches
→ Notify Matching Users

WORKFLOW C — STUDENT LEARNS A SKILL

Complete Learning Task
→ Submit Evidence
→ Take Assessment
→ Update Skill Record
→ Recalculate Skill Coverage
→ Refresh Career Readiness
→ Refresh Recommendations
→ Update Dashboard

WORKFLOW D — RESUME UPDATE

Upload New Version
→ Extract Resume
→ Compare Previous Version
→ Recalculate Resume Quality
→ Recalculate Job Matches
→ Generate Improvements
→ Save History

WORKFLOW E — CAREER GOAL CHANGE

Select New Career
→ Retrieve Role Requirements
→ Compare Existing Skills
→ Identify Transferable Skills
→ Generate New Gap Analysis
→ Update Salary Estimates
→ Generate New Roadmap
→ Refresh Dashboard

WORKFLOW F — MARKET DATA REFRESH

Scheduled Pipeline Starts
→ Collect New Data
→ Validate Records
→ Update Warehouse
→ Refresh Analytics
→ Detect Significant Changes
→ Check Model Drift
→ Generate Alerts
→ Refresh Dashboard Cache

WORKFLOW G — MODEL RETRAINING

Detect Drift or Reach Schedule
→ Prepare Versioned Dataset
→ Train Candidate Models
→ Compare Against Current Model
→ Validate Metrics
→ Review Limitations
→ Submit for Approval
→ Deploy Approved Model
→ Monitor Performance
→ Support Rollback

WORKFLOW H — JOB APPLICATION

Find Job
→ Check Eligibility
→ Analyse Resume Match
→ Improve Resume
→ Select Resume Version
→ Apply
→ Track Application
→ Schedule Interview
→ Record Outcome
→ Update Application Analytics

WORKFLOW I — CAREER SIMULATION

Open Digital Twin
→ Create Scenario
→ Modify Skills or Experience
→ Run Simulation
→ Compare Results
→ Save Scenario
→ Select Preferred Goals
→ Generate Learning Tasks

============================================================
43. PROJECT FOLDER STRUCTURE
============================================================

Create a maintainable monorepo similar to:

careeriq-ai/
  apps/
    web/
      app/
      components/
      features/
      hooks/
      services/
      stores/
      types/
      public/
      tests/

    api/
      app/
        api/
        core/
        models/
        schemas/
        services/
        repositories/
        permissions/
        middleware/
        workers/
        main.py
      migrations/
      tests/

  machine-learning/
    datasets/
    notebooks/
    preprocessing/
    feature_engineering/
    recommendation/
    salary_prediction/
    skill_forecasting/
    job_forecasting/
    resume_nlp/
    clustering/
    evaluation/
    inference/
    monitoring/
    tests/

  data-engineering/
    connectors/
    ingestion/
    transformations/
    validation/
    airflow/
    dbt/
    generators/

  infrastructure/
    docker/
    nginx/
    deployment/
    monitoring/

  packages/
    shared-types/
    design-system/
    configuration/

  docs/
    architecture/
    database/
    api/
    machine-learning/
    workflows/
    deployment/

  scripts/
  .github/workflows/
  docker-compose.yml
  .env.example
  README.md
  LICENSE

============================================================
44. TESTING AND QUALITY ASSURANCE
============================================================

Implement:

- Frontend unit tests
- Backend unit tests
- API integration tests
- Database migration tests
- Data validation tests
- ML pipeline tests
- Authorization tests
- End-to-end tests
- Accessibility tests
- Responsive layout tests

Use:

- Pytest
- Vitest
- React Testing Library
- Playwright

TEST IMPORTANT SCENARIOS

1. Student registers and completes onboarding.
2. Student uploads a resume and reviews extracted skills.
3. Student receives matching job recommendations.
4. Student below a published academic cutoff sees the correct reason.
5. Missing eligibility criteria remain unknown.
6. Student creates and compares career scenarios.
7. Completing a learning task updates dashboard progress.
8. Recruiter creates a job after verification.
9. University publishes a campus drive.
10. Student registers for an eligible drive.
11. Admin approves a submitted ML model.
12. Data ingestion does not create duplicate jobs.
13. Salary prediction handles missing data.
14. Users cannot access another user's private resume.
15. Recruiters cannot access unrelated applications.
16. University staff cannot view another institution's students.
17. Dashboard filters update charts and tables.
18. Reports generate and download successfully.
19. The application works when AI API keys are missing.
20. Demo mode is clearly distinguished from live data.
21. Mobile and desktop navigation work correctly.

Check for:

- Broken routes
- Non-functional buttons
- Console errors
- Failed API calls
- Form validation issues
- Incorrect calculations
- Missing loading states
- Data persistence failures
- Overflow and layout issues

============================================================
45. DEPLOYMENT AND DOCUMENTATION
============================================================

Provide:

- Dockerfiles
- Docker Compose configuration
- Development environment configuration
- Production environment configuration
- .env.example
- Database initialization
- Database migrations
- Seed data commands
- ML training commands
- Data ingestion commands
- Automated test commands
- CI/CD configuration
- Health check endpoints
- Logging configuration
- Deployment instructions

Support a local startup workflow equivalent to:

docker compose up --build

Provide a lightweight development profile without unnecessary
infrastructure services.

Prepare deployment configuration for:

- Frontend hosting
- Backend hosting
- PostgreSQL
- Redis
- Background workers
- Object storage
- ML inference
- Scheduled data pipelines

Write a detailed README containing:

- Project overview
- Problem statement
- Features
- Architecture diagram
- Technology stack
- Installation instructions
- Environment variables
- Demo accounts
- Database schema
- API documentation
- Dataset information
- ML methodology
- Model evaluation
- Screenshots
- Testing instructions
- Deployment instructions
- Known limitations
- Future enhancements

============================================================
46. DEVELOPMENT EXECUTION ORDER
============================================================

Implement the project in the following phases.

PHASE 1 — FOUNDATION

- Repository setup
- Design system
- Database
- Authentication
- User roles
- Navigation
- Local development environment

PHASE 2 — CORE PRODUCT

- Onboarding
- Profile management
- Dashboard
- Job listings
- Skill management
- Application tracker
- Demo data

PHASE 3 — DATA ANALYTICS

- Data ingestion
- Data cleaning
- SQL analytics
- Market intelligence
- Salary analytics
- Company analytics
- Location analytics

PHASE 4 — MACHINE LEARNING

- Resume parsing
- Recommendation engine
- Salary prediction
- Skill forecasting
- Job forecasting
- Model evaluation
- Model registry

PHASE 5 — ADVANCED INNOVATION

- Academic eligibility engine
- Career digital twin
- What-if simulator
- Skill ROI calculator
- Skill dependency graph
- Career risk analytics
- Adaptive learning roadmap

PHASE 6 — GENERATIVE AI

- AI career assistant
- Natural language analytics
- AI interview coach
- AI project recommender
- Resume improvement
- Retrieval-Augmented Generation

PHASE 7 — ORGANIZATION MODULES

- Recruiter dashboard
- University dashboard
- Placement management
- Super admin
- Data scientist dashboard

PHASE 8 — QUALITY AND DEPLOYMENT

- Automated testing
- Performance optimization
- Accessibility
- Security review
- Documentation
- Docker deployment
- Deployment verification

Complete and verify each phase before declaring it finished.

Maintain a development progress file with completed, in-progress,
blocked and remaining features.

Continue implementation across phases without repeatedly asking for
routine design or technical decisions.

============================================================
47. STRICT DEVELOPMENT REQUIREMENTS
============================================================

1. Generate actual working source code.
2. Do not stop after generating the architecture.
3. Do not deliver only frontend screens.
4. Implement real database persistence.
5. Connect frontend components to backend endpoints.
6. Implement functional authentication and authorization.
7. Implement working CRUD operations.
8. Make charts data-driven.
9. Implement working filters and search.
10. Avoid hardcoded analytics values in live mode.
11. Do not fabricate machine learning accuracy.
12. Do not fabricate job opportunities.
13. Do not fabricate hiring criteria.
14. Clearly distinguish demo and real data.
15. Implement functional machine learning training scripts.
16. Implement reproducible data science notebooks.
17. Implement explainable predictions.
18. Implement working export functionality.
19. Implement responsive layouts.
20. Use reusable components.
21. Handle empty datasets gracefully.
22. Provide loading, success and error states.
23. Document every external integration.
24. Do not commit secrets or credentials.
25. Do not leave visible buttons without working actions.
26. Do not silently substitute fake AI responses.
27. Preserve user data across sessions.
28. Run tests and report actual results.
29. Clearly document functionality requiring external credentials.
30. Never claim successful deployment or testing without verification.

============================================================
48. FINAL DELIVERABLES
============================================================

Deliver the following:

1. Complete frontend source code.
2. Complete backend source code.
3. PostgreSQL database schema.
4. Database migrations.
5. ER diagram.
6. Functional role-based dashboards.
7. Data engineering pipelines.
8. Synthetic dataset generator.
9. Real-data integration connectors where authorized.
10. Machine learning training pipelines.
11. Machine learning inference APIs.
12. Model evaluation reports.
13. Exploratory data analysis notebooks.
14. Interactive analytics dashboards.
15. API documentation.
16. Docker configuration.
17. Automated testing suite.
18. Deployment configuration.
19. Complete README.
20. System architecture diagram.
21. Data flow diagram.
22. User workflow documentation.
23. Demo accounts.
24. Installation guide.
25. Feature completion checklist.
26. Known limitations report.
27. Verified running application where environment permits.

============================================================
49. FINAL PRODUCT VISION
============================================================

CareerIQ AI should function as a unified career intelligence ecosystem
where a student can:

Create a profile
→ Analyse their academic qualifications
→ Upload and improve their resume
→ Understand the job market
→ Discover eligible companies
→ Identify suitable career paths
→ Predict salary ranges
→ Identify missing skills
→ Forecast future skill demand
→ Simulate different career decisions
→ Generate a personalized learning roadmap
→ Build relevant portfolio projects
→ Find matching internships
→ Apply for opportunities
→ Prepare for interviews
→ Track career development

The finished product should demonstrate strong practical knowledge of:

- Data analytics
- Advanced SQL
- Python programming
- Statistics
- Exploratory data analysis
- Data visualization
- Business intelligence
- Machine learning
- Natural language processing
- Recommendation systems
- Time-series forecasting
- Explainable AI
- Generative AI
- Data engineering
- MLOps
- Database architecture
- Full-stack development
- Cloud deployment

Begin by inspecting the existing workspace, creating the implementation
plan and setting up the repository.

Then immediately start implementing the complete project.

Do not finish with a conceptual explanation. Build, connect, execute,
test and document the application.
```
