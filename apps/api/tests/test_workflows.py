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
