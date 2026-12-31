"""Reproducible evaluation on a running CareerIQ database; does not promote a model."""
import sys,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"apps/api"))
from app.db import Session
from app.main import jobs_query
from app.training import evaluate_salary
with Session() as s: print(json.dumps(evaluate_salary(jobs_query(s)),indent=2))
