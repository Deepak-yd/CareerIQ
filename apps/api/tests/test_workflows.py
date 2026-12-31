import os, tempfile
# Set isolated database before importing app.
dbfile=tempfile.NamedTemporaryFile(suffix=".sqlite",delete=False)
dbfile.close()
os.environ["DATABASE_URL"]="sqlite:///"+dbfile.name
os.environ["DEMO_MODE"]="true"
os.environ["ADMIN_EMAIL"]="admin@example.test"
os.environ["ADMIN_PASSWORD"]="LocalTestAdmin_Only42"
os.environ["ANALYST_EMAIL"]="analyst@example.test"
os.environ["ANALYST_PASSWORD"]="LocalTestAnalyst_Only42"
from fastapi.testclient import TestClient
from app.main import app
from app.db import engine
from app.intelligence import eligibility
import pytest

P="/api/v1"
@pytest.fixture(scope="module",autouse=True)
def lifespan():
    with TestClient(app): yield
    engine.dispose()
    os.unlink(dbfile.name)

def account(name,role="student"):
    c=TestClient(app)
    r=c.post(P+"/auth/register",json={"name":name,"email":name+"@example.test","password":"TestPassword42!","role":role})
    assert r.status_code==201,r.text
    return c,r.json()

def login(user,password):
    c=TestClient(app); r=c.post(P+"/auth/login",json={"email":user+"@example.test","password":password}); assert r.status_code==200,r.text; return c

def update(c,**kwargs):
    p=c.get(P+"/profile").json(); p.update(kwargs); r=c.put(P+"/profile",json=p); assert r.status_code==200,r.text; return r.json()

def test_eligibility():
    assert eligibility({},{"marks10":58})["status"]=="Requirements unavailable"
    assert eligibility({"min_10th":60},{"marks10":58})["status"]=="Ineligible"
    assert eligibility({"min_10th":60},{})["status"]=="Partially verified"
    assert eligibility({"min_10th":60},{"marks10":60})["status"]=="Eligible"

def test_student_end_to_end():
    c,u=account("Student")
    update(c,marks10=58,marks12=57,cgpa=8.2,backlogs=0,graduation_year=2028,skills=["Python","SQL"],goal="Data Analyst",institution="Example University",degree="BTech",branch="CSE")
    dashboard=c.get(P+"/dashboard/overview").json(); assert dashboard["skill_match"]==33 and dashboard["eligible"]>0
    rows=c.get(P+"/jobs?limit=250").json()["items"]; assert rows and all(j["demo"] for j in rows)
    failed=next(j for j in rows if "min_10th" in j["rules"])
    unknown=next(j for j in rows if not j["rules"])
    assert c.get(P+"/jobs/"+failed["id"]+"/eligibility").json()["status"]=="Ineligible"
    assert c.get(P+"/jobs/"+unknown["id"]+"/eligibility").json()["status"]=="Requirements unavailable"
    assert c.post(P+"/jobs/"+failed["id"]+"/apply").status_code==400
    r=c.post(P+"/jobs/"+unknown["id"]+"/apply"); assert r.status_code==200; aid=r.json()["id"]
    assert c.patch(P+"/applications/"+aid,json={"stage":"Interview","note":"Practice"}).status_code==200
    assert c.post(P+"/jobs/"+unknown["id"]+"/save").status_code==200
    assert len(c.get(P+"/saved").json())==1
    r=c.post(P+"/resumes/upload",files={"file":("resume.txt",b"Education\nSkills\nPython SQL React\nProjects\nCreated a dashboard for 100 users","text/plain")})
    assert r.status_code==200,r.text
    rid=r.json()["id"]; assert "React" in r.json()["skills"]
    assert c.post(P+"/resumes/"+rid+"/confirm",json={"skills":["React"]}).status_code==200
    before=c.get(P+"/dashboard/overview").json()["skill_match"]
    r=c.post(P+"/career/simulate",json={"role":"Data Analyst","added_skills":["Excel","Power BI"],"hours":8}); assert r.status_code==200,r.text
    assert r.json()["change"]>0
    task=c.post(P+"/career/roadmap").json()[0]
    assert c.post(P+"/career/roadmap/"+task["id"]+"/complete",json={"evidence":"Built an example project"}).status_code==200
    assert c.get(P+"/dashboard/overview").json()["skill_match"]>before
    assert c.get(P+"/reports/profile.json").status_code==200
    other,_=account("Other")
    assert other.get(P+"/resumes/"+rid+"/results").status_code==404
    assert other.patch(P+"/applications/"+aid,json={"stage":"Offer"}).status_code==404
    assert other.post(P+"/career/roadmap/"+task["id"]+"/complete",json={"evidence":"fake evidence"}).status_code==404
    assert c.get(P+"/admin/users").status_code==403
    assert c.post(P+"/auth/logout-all").status_code==200
    assert c.get(P+"/auth/me").status_code==401

def listing():
    return {"title":"Sample Data Analyst","company":"Test Company","city":"Pune","industry":"Technology","kind":"Full-time","description":"Synthetic role for integration testing.","skills":["SQL","Python"],"rules":{"min_cgpa":7},"source":"Test dataset reference","salary_min":5.5,"salary_max":8.5}

def test_org_flow():
    admin=login("admin","LocalTestAdmin_Only42")
    rec,u=account("Recruiter","recruiter")
    update(rec,company="Test Company")
    assert rec.post(P+"/recruiter/jobs",json=listing()).status_code==403
    assert admin.post(P+"/admin/users/"+u["id"]+"/verify").status_code==200
    r=rec.post(P+"/recruiter/jobs",json=listing()); assert r.status_code==200,r.text; jid=r.json()["id"]
    student,_=account("Applicant"); update(student,cgpa=8)
    assert student.post(P+"/jobs/"+jid+"/apply").status_code==200
    owned=rec.get(P+"/recruiter/applications").json(); assert len(owned)==1
    r2,_=account("OtherRecruiter","recruiter")
    assert r2.get(P+"/recruiter/applications").status_code==403
    assert r2.patch(P+"/applications/"+owned[0]["id"],json={"stage":"Offer"}).status_code==404
    assert rec.patch(P+"/applications/"+owned[0]["id"],json={"stage":"Interview"}).status_code==200

def test_university():
    admin=login("admin","LocalTestAdmin_Only42")
    university,u=account("University","university"); update(university,institution="Example University")
    admin.post(P+"/admin/users/"+u["id"]+"/verify")
    drive={"title":"Sample campus placement","institution":"Example University","company":"Test Company","deadline":"2099-12-31","rules":{"min_cgpa":7}}
    r=university.post(P+"/university/drives",json=drive); assert r.status_code==200,r.text; did=r.json()["id"]
    s,_=account("CampusStudent"); update(s,institution="Example University",cgpa=8)
    assert s.post(P+"/university/drives/"+did+"/register").status_code==200
    other,_=account("Outside"); update(other,institution="Other University",cgpa=9)
    assert other.post(P+"/university/drives/"+did+"/register").status_code==404
    assert other.get(P+"/university/drives").json()==[]

def test_ingestion_and_models():
    analyst=login("analyst","LocalTestAnalyst_Only42")
    data={"jobs":[listing()]}
    assert analyst.post(P+"/data/ingest",json=data).json()["inserted"]==1
    assert analyst.post(P+"/data/ingest",json=data).json()["duplicates"]==1
    r=analyst.post(P+"/models/train"); assert r.status_code==200,r.text
    assert r.json()["available"] and r.json()["test_n"]>0
    mid=r.json()["id"]
    assert analyst.post(P+"/models/"+mid+"/approve").status_code==403
    admin=login("admin","LocalTestAdmin_Only42")
    assert admin.post(P+"/models/"+mid+"/approve").status_code==200
    assert admin.get(P+"/admin/audit").json()
    assert analyst.get(P+"/salary/statistics?role=Missing").json()["available"]==False
    assert analyst.post(P+"/ai/analytics",json={"question":"Top skills?"}).json()["rows"]
    r=analyst.get(P+"/reports/market.csv"); assert r.status_code==200 and "source,demo" in r.text
    filtered=analyst.get(P+"/market/overview?city=Pune").json()
    assert filtered["total"]>0 and all(x["name"]=="Pune" for x in filtered["locations"])

def test_security():
    c=TestClient(app)
    assert c.post(P+"/auth/register",json={"email":"fake@example.test","password":"TestPassword42!","name":"Fake","role":"admin"}).status_code==422
    assert c.get(P+"/profile").status_code==401
    assert c.post(P+"/auth/login",headers={"Origin":"https://evil.example"},json={"email":"admin@example.test","password":"LocalTestAdmin_Only42"}).status_code==403

def test_advanced_career_intelligence():
    c,_=account("Planner")
    update(c,skills=["Python","SQL"],goal="Data Analyst",cgpa=8,marks10=55,marks12=59,backlogs=0,hours=8)
    plan=c.get(P+"/advanced/planner").json()
    assert plan["goal"]=="Data Analyst" and plan["roi"]["items"] and plan["graph"]["skills"]
    assert all(x["hours"]>0 and x["per_10_hours"]>=0 for x in plan["roi"]["items"])
    r=c.post(P+"/advanced/simulate",json={"role":"Data Analyst","added_skills":["Excel","Power BI"],"hours":10,"experience":1})
    assert r.status_code==200,r.text
    assert r.json()["after"]["score"]>r.json()["before"]["score"]
    assert r.json()["after_opportunities"]["matching"]>=r.json()["before_opportunities"]["matching"]
    assert c.get(P+"/profile").json()["skills"]==["Python","SQL"]
    alt=c.get(P+"/advanced/alternatives").json()
    assert alt["failed"]>0 and alt["unknown_count"]>0 and alt["verified_count"]>0
    assert all(x["status"]=="Eligible" for x in alt["verified"])
    assert all(x["status"]!="Eligible" for x in alt["unknown"])
    assert c.get(P+"/advanced/risk").json()["available"]
    rec=c.get(P+"/advanced/projects").json()["recommendations"][0]
    assert rec["role"]=="Data Analyst" and rec["steps"]
    r=c.post(P+"/advanced/projects",json={"role":rec["role"]}); assert r.status_code==200,r.text; pid=r.json()["id"]
    other,_=account("PlannerOther")
    assert other.post(P+"/advanced/projects/"+pid+"/complete",json={"evidence":"private evidence"}).status_code==404
    assert c.post(P+"/advanced/projects/"+pid+"/complete",json={"evidence":"Synthetic portfolio project"}).status_code==200
    assert rec["title"] in c.get(P+"/profile").json()["projects"]

def test_interview_monitor_and_sources(monkeypatch):
    c,_=account("Practicer")
    session=c.post(P+"/advanced/interviews",json={"role":"Data Analyst"}).json(); sid=session["id"]
    assert session["question"] and "terms" not in session["question"]
    other,_=account("OtherPracticer")
    assert other.post(P+"/advanced/interviews/"+sid+"/answer",json={"answer":"This is my long synthetic answer."}).status_code==404
    for j in range(session["total"]):
        r=c.post(P+"/advanced/interviews/"+sid+"/answer",json={"answer":"I validate inputs and test assumptions, baseline metrics, and data quality."});assert r.status_code==200,r.text; session=r.json()
    assert session["completed"] and len(session["answers"])==session["total"]
    assert c.get(P+"/advanced/interviews").json()[0]["id"]==sid
    assert c.post(P+"/advanced/interviews/"+sid+"/answer",json={"answer":"Another test answer."}).status_code==409
    analyst=login("analyst","LocalTestAnalyst_Only42"); admin=login("admin","LocalTestAdmin_Only42")
    assert c.get(P+"/advanced/model-monitor").status_code==403
    train=analyst.post(P+"/models/train").json(); admin.post(P+"/models/"+train["id"]+"/approve")
    monitor=analyst.get(P+"/advanced/model-monitor").json();assert monitor["reference"] and monitor["drift"]
    assert analyst.post(P+"/advanced/source-sync",json={"board":"example"}).status_code==409
    from app import main,advanced
    assert advanced.normalize_lever({"id":"abc","text":"Data Analyst","hostedUrl":"https://evil.example/jobs"},"example") is None
    sample={"id":"abc","text":"Data Analyst","hostedUrl":"https://jobs.lever.co/example/abc","categories":{"location":"India","commitment":"Full-time","team":"Analytics"},"descriptionPlain":"SQL and Python","salaryRange":{"currency":"USD","min":100,"max":200,"interval":"per-year-salary"},"createdAt":1820000000000}
    j=advanced.normalize_lever(sample,"example");assert j["skills"]==["Python","SQL"] and j["rules"]=={} and j["salary_min"] is None
    monkeypatch.setattr(main,"DEMO",False);monkeypatch.setenv("LEVER_BOARD_SLUGS","example")
    assert c.post(P+"/advanced/source-sync",json={"board":"example"}).status_code==403
    assert analyst.post(P+"/advanced/source-sync",json={"board":"unconfigured"}).status_code==403
    import httpx
    class Fake:
        records=[sample]
        def __init__(self,**kwargs):pass
        def __enter__(self):return self
        def __exit__(self,*args):pass
        def get(self,url,params):
            assert url=="https://api.lever.co/v0/postings/example"
            class R:
                def raise_for_status(self):pass
                def json(self):return Fake.records
            return R()
    monkeypatch.setattr(httpx,"Client",Fake)
    r=analyst.post(P+"/advanced/source-sync",json={"board":"example"});assert r.status_code==200,r.text;assert r.json()["inserted"]==1
    r=analyst.post(P+"/advanced/source-sync",json={"board":"example"});assert r.json()["inserted"]==0 and r.json()["updated"]==1
    assert analyst.get(P+"/jobs").json()["total"]==1
    assert analyst.get(P+"/advanced/source-status").json()["snapshots"][0]["active"]==1
    Fake.records=[];r=analyst.post(P+"/advanced/source-sync",json={"board":"example"});assert r.json()["closed"]==1
    assert analyst.get(P+"/jobs").json()["total"]==0

def test_snapshot_forecast_requires_complete_observations():
    from app.advanced import source_forecast
    from types import SimpleNamespace
    from datetime import date,timedelta
    records=[SimpleNamespace(source="lever:example",day=(date(2026,12,1)+timedelta(days=i)).isoformat(),data={"active":10+i,"skills":{"SQL":4+i},"roles":{"Data Analyst":3+i}}) for i in range(7)]
    assert not source_forecast(records[:6],["example"])["available"]
    assert not source_forecast(records,["example","second"])["available"]
    r=source_forecast(records,["example"],skill="SQL")
    assert r["available"] and len(r["forecast"])==7 and r["forecast"][0]["value"]==10
