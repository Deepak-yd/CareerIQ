"""Generate explicitly synthetic input dataset to stdout."""
import sys,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"apps/api"))
from app.intelligence import demo_jobs
print(json.dumps(list(demo_jobs()),indent=2))
