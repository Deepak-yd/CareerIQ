import os, time, secrets, hashlib, hmac, re, io, csv, json
from collections import Counter
from datetime import datetime, timezone
from contextlib import asynccontextmanager
from typing import Literal, Annotated
from fastapi import FastAPI, Depends, HTTPException, Response, Request, UploadFile, File, Query
from pydantic import BaseModel, Field, ConfigDict, field_validator, model_validator
from sqlalchemy import select, delete, func
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session as DB
from .db import *
from .intelligence import *

DEMO=os.getenv("DEMO_MODE","true").lower()=="true"
SECURE=os.getenv("SECURE_COOKIES","false").lower()=="true"
ORIGIN=os.getenv("PUBLIC_ORIGIN","http://localhost:3000")
ROLES_USER=["student","professional","recruiter","university"]
def password_hash(p, salt=None):
    salt=salt or secrets.token_hex(16)
    return salt+":"+hashlib.scrypt(p.encode(),salt=bytes.fromhex(salt),n=16384,r=8,p=1).hex()
def check_password(p, hashed):
    return hmac.compare_digest(password_hash(p,hashed.split(":")[0]),hashed)
def token_hash(t): return hashlib.sha256(t.encode()).hexdigest()
def db():
    with Session() as s: yield s
D=Annotated[DB,Depends(db)]
def user_view(u): return {"id":u.id,"name":u.name,"email":u.email,"role":u.role,"verified":u.verified}
def record(s,u,action,detail=""): s.add(Audit(actor=u.id,action=action,detail=detail))
def notify(s,u,message): s.add(Notification(user_id=u,message=message))
def commit(s):
    try: s.commit()
    except IntegrityError: s.rollback(); raise HTTPException(409,"This record already exists.")
def get_user(request:Request,s:D):
    t=request.cookies.get("ciq_session")
    if not t: raise HTTPException(401,"Sign in to continue.")
    ses=s.get(LoginSession,token_hash(t))
    if not ses or ses.expires<time.time(): raise HTTPException(401,"Session expired. Sign in again.")
    u=s.get(User,ses.user_id)
    if not u: raise HTTPException(401,"Session expired.")
    return u
U=Annotated[User,Depends(get_user)]
def allow(u,*roles,verified=False):
    if u.role not in roles: raise HTTPException(403,"Your role cannot perform this action.")
    if verified and not u.verified: raise HTTPException(403,"Administrator verification required.")
def profile(s,u):
    p=s.get(Profile,u.id)
    return p.data if p else {}
def job_view(j):
    return {k:getattr(j,k) for k in ["id","title","company","city","industry","kind","mode","description","skills","rules","salary_min","salary_max","source","demo","created_at","published"]}
def job_get(s,id):
    j=s.get(Job,id)
    if not j or not j.published or j.demo!=DEMO: raise HTTPException(404,"Listing not found.")
    return j
def jobs_query(s, q="", city="", role="", kind="", mode="", company="", industry="", skill=""):
    stmt=select(Job).where(Job.published==True, Job.demo==DEMO).order_by(Job.created_at.desc())
    for field,v in [(Job.city,city),(Job.title,role),(Job.kind,kind),(Job.mode,mode),(Job.company,company),(Job.industry,industry)]:
        if v: stmt=stmt.where(field==v)
    if q:
        pattern="%"+q.lower()+"%"
        stmt=stmt.where(func.lower(Job.title).like(pattern)|func.lower(Job.company).like(pattern)|func.lower(Job.description).like(pattern))
    rows=s.scalars(stmt).all()
    return [j for j in rows if not skill or skill.casefold() in [x.casefold() for x in j.skills]]
def eligibility_for(j,p):
    return {**eligibility(j.rules,p),"source":j.source,"record_date":j.created_at,"demo":j.demo}
def set_session(s,u,res):
    t=secrets.token_urlsafe(48)
    s.add(LoginSession(token_hash=token_hash(t),user_id=u.id,expires=time.time()+7*86400))
    commit(s)
    res.set_cookie("ciq_session",t,httponly=True,secure=SECURE,samesite="lax",max_age=7*86400,path="/")
def init():
    Base.metadata.create_all(engine)
    with Session() as s:
        if DEMO and not s.scalar(select(Job.id).where(Job.demo==True).limit(1)):
            s.add_all(Job(**j) for j in demo_jobs())
        # Privileged accounts are provisioned only via environment, never public self-signup.
        for role,env in [("admin","ADMIN"),("analyst","ANALYST")]:
            email=os.getenv(env+"_EMAIL"); password=os.getenv(env+"_PASSWORD")
            if email and password and len(password)>=12 and not s.scalar(select(User).where(User.email==email.lower())):
                s.add(User(name="CareerIQ "+role,email=email.lower(),password=password_hash(password),role=role,verified=True))
        commit(s)
@asynccontextmanager
async def lifespan(app):
    init()
    yield
app=FastAPI(title="CareerIQ AI API",version="0.1.0",lifespan=lifespan)
@app.middleware("http")
async def guard(request,call_next):
    # Same-origin cookie API. Reject cross-site unsafe requests; requests without Origin allowed for CLI/tests.
    if request.method in ("POST","PUT","PATCH","DELETE"):
        origin=request.headers.get("origin")
        if origin and origin.rstrip("/")!=ORIGIN.rstrip("/") and origin.rstrip("/")!=str(request.base_url).rstrip("/"):
            return Response("Invalid request origin",status_code=403)
    response=await call_next(request)
    response.headers["X-Content-Type-Options"]="nosniff"
    response.headers["Cache-Control"]="no-store"
    return response
api="/api/v1"
class Account(BaseModel):
    email:str=Field(min_length=5,max_length=254)
    password:str=Field(min_length=10,max_length=128)
    @field_validator("email")
    @classmethod
    def normalized(cls,v):
        v=v.lower().strip()
        if not re.fullmatch(r"[^\s@]+@[^\s@]+\.[^\s@]+",v): raise ValueError("Invalid email")
        return v
class Register(Account):
    name:str=Field(min_length=2,max_length=120)
    role:Literal["student","professional","recruiter","university"]
class ProfileInput(BaseModel):
    model_config=ConfigDict(extra="forbid")
    country:str=Field(default="India",max_length=100)
    city:str=Field(default="",max_length=100)
    institution:str=Field(default="",max_length=150)
    degree:str=Field(default="",max_length=100)
    branch:str=Field(default="",max_length=100)
    graduation_year:int|None=Field(default=None,ge=1950,le=2100)
    marks10:float|None=Field(default=None,ge=0,le=100)
    marks12:float|None=Field(default=None,ge=0,le=100)
    cgpa:float|None=Field(default=None,ge=0,le=10)
    backlogs:int|None=Field(default=None,ge=0,le=100)
    skills:list[str]=Field(default_factory=list,max_length=80)
    goal:str=Field(default="Data Analyst",max_length=100)
    experience:float=Field(default=0,ge=0,le=60)
    hours:int=Field(default=5,ge=1,le=80)
    company:str=Field(default="",max_length=150)
    projects:list[str]=Field(default_factory=list,max_length=30)
    discovery:bool=False
    @field_validator("skills")
    @classmethod
    def validate_skills(cls,vs):
        if any(not v.strip() or len(v)>100 for v in vs): raise ValueError("Invalid skill.")
        return list(dict.fromkeys(v.strip() for v in vs))
class Rules(BaseModel):
    min_10th:float|None=Field(default=None,ge=0,le=100)
    min_12th:float|None=Field(default=None,ge=0,le=100)
    min_cgpa:float|None=Field(default=None,ge=0,le=10)
    max_backlogs:int|None=Field(default=None,ge=0,le=100)
    graduation_year:int|None=Field(default=None,ge=1950,le=2100)
    degree:str|None=Field(default=None,max_length=100)
    branch:str|None=Field(default=None,max_length=100)
class JobInput(BaseModel):
    title:str=Field(min_length=2,max_length=150)
    company:str=Field(min_length=2,max_length=150)
    city:str=Field(min_length=2,max_length=100)
    industry:str=Field(min_length=2,max_length=100)
    kind:Literal["Full-time","Internship","Contract"]="Full-time"
    mode:Literal["Remote","Hybrid","On-site"]="Hybrid"
    description:str=Field(min_length=10,max_length=10000)
    skills:list[str]=Field(min_length=1,max_length=40)
    rules:Rules=Field(default_factory=Rules)
    salary_min:float|None=Field(default=None,ge=0,le=10000)
    salary_max:float|None=Field(default=None,ge=0,le=10000)
    source:str=Field(min_length=3,max_length=500)
    @model_validator(mode="after")
    def validate_range(self):
        if (self.salary_min is None)!=(self.salary_max is None) or self.salary_min is not None and self.salary_min>self.salary_max: raise ValueError("Both salary bounds must be provided in ascending order.")
        if any(not sk.strip() or len(sk)>100 for sk in self.skills): raise ValueError("Invalid skill.")
        return self
@app.get("/health")
def health():
    with Session() as s: s.execute(select(func.count(User.id)))
    return {"status":"ok","demo":DEMO}
@app.get(api+"/catalog")
def catalog(): return {"roles":ROLES,"skills":SKILLS,"demo":DEMO,"coverage":"Synthetic practice records, no real vacancies." if DEMO else "User-published and imported listings; verify source and freshness.","salary_unit":"INR lakh/year"}
@app.post(api+"/auth/register",status_code=201)
def register(data:Register,res:Response,s:D):
    u=User(name=data.name.strip(),email=data.email,password=password_hash(data.password),role=data.role,verified=False)
    s.add(u); commit(s); s.add(Profile(user_id=u.id,data=ProfileInput().model_dump())); notify(s,u.id,"Welcome to CareerIQ. Complete your profile to personalize insights."); set_session(s,u,res)
    return user_view(u)
@app.post(api+"/auth/login")
def login(data:Account,res:Response,s:D):
    u=s.scalar(select(User).where(User.email==data.email))
    if not u or not check_password(data.password,u.password): raise HTTPException(401,"Invalid email or password.")
    set_session(s,u,res); return user_view(u)
@app.get(api+"/auth/me")
def me(u:U): return user_view(u)
@app.post(api+"/auth/logout")
def logout(req:Request,res:Response,s:D):
    t=req.cookies.get("ciq_session")
    if t: s.execute(delete(LoginSession).where(LoginSession.token_hash==token_hash(t))); commit(s)
    res.delete_cookie("ciq_session",path="/"); return {"ok":True}
@app.post(api+"/auth/logout-all")
def logout_all(u:U,res:Response,s:D):
    s.execute(delete(LoginSession).where(LoginSession.user_id==u.id)); commit(s); res.delete_cookie("ciq_session",path="/"); return {"ok":True}
@app.get(api+"/profile")
def get_profile(u:U,s:D): return profile(s,u)
@app.put(api+"/profile")
def update_profile(data:ProfileInput,u:U,s:D):
    p=s.get(Profile,u.id)
    if not p: p=Profile(user_id=u.id); s.add(p)
    if u.verified and u.role in ("recruiter","university") and p.data and any(p.data.get(k)!=getattr(data,k) for k in ("company","institution")): raise HTTPException(403,"Verified organization identity cannot be edited without re-verification.")
    p.data=data.model_dump(); p.updated_at=now(); record(s,u,"profile.updated"); commit(s); return p.data
@app.get(api+"/jobs")
def jobs(s:D,q:str="",city:str="",role:str="",kind:str="",mode:str="",company:str="",industry:str="",skill:str="",offset:int=Query(0,ge=0),limit:int=Query(50,ge=1,le=250)):
    rows=jobs_query(s,q,city,role,kind,mode,company,industry,skill)
    return {"total":len(rows),"items":[job_view(j) for j in rows[offset:offset+limit]],"demo":DEMO}
@app.get(api+"/jobs/{id}")
def job(id:str,s:D): return job_view(job_get(s,id))
@app.get(api+"/jobs/{id}/eligibility")
def check(id:str,u:U,s:D): return eligibility_for(job_get(s,id),profile(s,u))
@app.get(api+"/jobs/{id}/match")
def job_match(id:str,u:U,s:D): return match(job_get(s,id).skills,profile(s,u).get("skills",[]))
@app.post(api+"/jobs/{id}/save")
def save(id:str,u:U,s:D):
    job_get(s,id)
    if not s.get(Saved,(u.id,id)): s.add(Saved(user_id=u.id,job_id=id)); commit(s)
    return {"ok":True}
@app.delete(api+"/jobs/{id}/save")
def unsave(id:str,u:U,s:D):
    x=s.get(Saved,(u.id,id))
    if x: s.delete(x); commit(s)
    return {"ok":True}
@app.get(api+"/saved")
def saved(u:U,s:D):
    return [job_view(j) for j in s.scalars(select(Job).join(Saved,Job.id==Saved.job_id).where(Saved.user_id==u.id,Job.demo==DEMO,Job.published==True)).all()]
@app.post(api+"/jobs/{id}/apply")
def apply(id:str,u:U,s:D):
    allow(u,"student","professional"); j=job_get(s,id); result=eligibility_for(j,profile(s,u))
    if result["status"]=="Ineligible": raise HTTPException(400,"Published eligibility requirements not met.")
    if not DEMO and not j.owner_id: raise HTTPException(400,"This external listing is not accepting applications through CareerIQ; visit the original source.")
    a=s.scalar(select(Application).where(Application.user_id==u.id,Application.job_id==id))
    if not a:
        a=Application(user_id=u.id,job_id=id,history=[{"stage":"Applied","at":now()}]); s.add(a); notify(s,u.id,"Application recorded for "+j.title); commit(s)
    return {"id":a.id,"stage":a.stage,"demo":j.demo}
STAGES=["Applied","Screening","Interview","Offer","Rejected","Withdrawn"]
class StageInput(BaseModel):
    stage:Literal["Applied","Screening","Interview","Offer","Rejected","Withdrawn"]
    note:str=Field(default="",max_length=1000)
def app_view(a,j): return {"id":a.id,"job":job_view(j),"stage":a.stage,"note":a.note,"history":a.history,"created_at":a.created_at}
@app.get(api+"/applications")
def applications(u:U,s:D):
    return [app_view(a,j) for a,j in s.execute(select(Application,Job).join(Job,Job.id==Application.job_id).where(Application.user_id==u.id,Job.demo==DEMO)).all()]
@app.patch(api+"/applications/{id}")
def update_application(id:str,data:StageInput,u:U,s:D):
    a=s.get(Application,id)
    if not a: raise HTTPException(404,"Application not found.")
    j=s.get(Job,a.job_id)
    if not j or j.demo!=DEMO or (a.user_id!=u.id and j.owner_id!=u.id): raise HTTPException(404,"Application not found.")
    # Candidate may track their own observations, recruiters manage owned applications. No hiring probability scoring.
    if j.owner_id==u.id: allow(u,"recruiter",verified=True)
    if a.user_id==u.id and not j.demo and j.owner_id and data.stage!="Withdrawn": raise HTTPException(403,"Only the recruiter can change an active application stage; you may withdraw.")
    a.stage=data.stage; a.note=data.note; a.history=[*a.history,{"stage":data.stage,"at":now()}]; notify(s,a.user_id,"Application stage: "+data.stage); commit(s); return app_view(a,j)
@app.get(api+"/market/overview")
def market_view(s:D,q:str="",city:str="",role:str="",kind:str="",mode:str="",company:str="",industry:str="",skill:str=""):
    return {**market(jobs_query(s,q,city,role,kind,mode,company,industry,skill)),"demo":DEMO}
@app.get(api+"/market/forecast")
def market_forecast(s:D,skill:str="",role:str=""):
    return {**(forecast(jobs_query(s),skill or None,role or None) if DEMO else adv.source_forecast(s.scalars(select(SourceSnapshot)).all(),adv.allowed_boards(),skill,role)),"demo":DEMO}
@app.get(api+"/salary/statistics")
def salary(s:D,role:str="Data Analyst",city:str=""): return {**salary_estimate(jobs_query(s),role,city or None),"demo":DEMO}
def recs(p):
    return sorted([{"role":r,**match(sk,p.get("skills",[]))} for r,sk in ROLES.items()],key=lambda x:x["score"],reverse=True)
@app.get(api+"/career/recommendations")
def recommendations(u:U,s:D): return recs(profile(s,u))
@app.get(api+"/dashboard/overview")
def dashboard(u:U,s:D):
    p=profile(s,u); rs=recs(p); goal=p.get("goal","Data Analyst"); relevant=match(ROLES.get(goal,[]),p.get("skills",[]))
    j=jobs_query(s); rows=[{"job":job_view(x),"eligibility":eligibility_for(x,p),"match":match(x.skills,p.get("skills",[]))} for x in j]
    eligible=[x for x in rows if x["eligibility"]["status"]=="Eligible"]
    matches=sorted(rows,key=lambda x:x["match"]["score"] or 0,reverse=True)
    tasks=s.scalars(select(Task).where(Task.user_id==u.id)).all()
    resumes=s.scalars(select(Resume).where(Resume.user_id==u.id).order_by(Resume.created_at.desc())).all()
    apps=s.scalars(select(Application).where(Application.user_id==u.id)).all()
    learning=round(100*sum(t.completed for t in tasks)/len(tasks)) if tasks else 0
    components={"skills":(relevant["score"] or 0,30),"projects":(min(100,len(p.get("projects",[]))*25),20),"assessments":(0,15),"experience":(min(100,p.get("experience",0)*25),15),"resume":(resumes[0].insights["score"] if resumes else 0,10),"learning":(learning,10)}
    return {"goal":goal,"readiness":round(sum(v*w/100 for v,w in components.values())),"breakdown":components,"method":"Rule-based v1; unassessed evidence contributes zero. Academic eligibility is separate.","profile_completion":round(100*sum(p.get(k) is not None and p.get(k)!="" and p.get(k)!=[] for k in ["city","institution","degree","branch","graduation_year","marks10","marks12","cgpa","backlogs","skills","goal"])/11),"resume_score":resumes[0].insights["score"] if resumes else None,"skill_match":relevant["score"],"missing":relevant["missing"],"eligible":len(eligible),"matching_jobs":sum((x["match"]["score"] or 0)>=50 and x["eligibility"]["status"]!="Ineligible" and x["job"]["kind"]!="Internship" for x in rows),"matching_internships":sum((x["match"]["score"] or 0)>=50 and x["eligibility"]["status"]!="Ineligible" and x["job"]["kind"]=="Internship" for x in rows),"recommendations":rs,"top_jobs":matches[:6],"salary":salary_estimate(j,goal),"learning":learning,"applications":len(apps),"stages":counts(a.stage for a in apps),"eligibility":counts(x["eligibility"]["status"] for x in rows),"market":market(j),"demo":DEMO}
class Simulation(BaseModel):
    role:str=Field(max_length=100)
    added_skills:list[str]=Field(default_factory=list,max_length=40)
    hours:int=Field(default=5,ge=1,le=80)
@app.post(api+"/career/simulate")
def simulate(data:Simulation,u:U,s:D):
    if data.role not in ROLES: raise HTTPException(422,"Choose a catalog role.")
    p=profile(s,u); before=match(ROLES[data.role],p.get("skills",[])); after=match(ROLES[data.role],p.get("skills",[])+data.added_skills)
    result={"role":data.role,"added_skills":data.added_skills,"before":before,"after":after,"change":(after["score"] or 0)-(before["score"] or 0),"estimated_weeks":round(len(after["missing"])*20/data.hours,1),"salary":salary_estimate(jobs_query(s),data.role),"method":"Scenario skill overlap, not an employment or salary guarantee. Learning estimate assumes 20 hours per missing skill."}
    scenario=Scenario(user_id=u.id,data=result); s.add(scenario); commit(s); return {"id":scenario.id,**result}
@app.get(api+"/career/scenarios")
def scenarios(u:U,s:D): return [{"id":x.id,**x.data,"created_at":x.created_at} for x in s.scalars(select(Scenario).where(Scenario.user_id==u.id).order_by(Scenario.created_at.desc())).all()]
@app.post(api+"/career/roadmap")
def create_roadmap(u:U,s:D):
    p=profile(s,u); role=p.get("goal","Data Analyst")
    for sk in match(ROLES.get(role,[]),p.get("skills",[]))["missing"]:
        if not s.scalar(select(Task).where(Task.user_id==u.id,Task.skill==sk)): s.add(Task(user_id=u.id,skill=sk))
    commit(s); return roadmap(u,s)
@app.get(api+"/career/roadmap")
def roadmap(u:U,s:D):
    return [{"id":t.id,"skill":t.skill,"completed":t.completed,"evidence":t.evidence,"hours":20} for t in s.scalars(select(Task).where(Task.user_id==u.id)).all()]
class Evidence(BaseModel): evidence:str=Field(min_length=3,max_length=2000)
@app.post(api+"/career/roadmap/{id}/complete")
def complete_task(id:str,data:Evidence,u:U,s:D):
    t=s.get(Task,id)
    if not t or t.user_id!=u.id: raise HTTPException(404,"Task not found.")
    t.completed=True; t.evidence=data.evidence; p=s.get(Profile,u.id)
    if p: p.data={**p.data,"skills":list(dict.fromkeys(p.data.get("skills",[])+[t.skill]))}
    notify(s,u.id,"Learning milestone completed: "+t.skill); commit(s); return {"ok":True}
@app.post(api+"/resumes/upload")
async def upload_resume(u:U,s:D,file:UploadFile=File(...)):
    data=await file.read(5*1024*1024+1)
    if len(data)>5*1024*1024: raise HTTPException(413,"Resume exceeds 5 MB.")
    filename=(file.filename or "resume.txt")[:200]
    try:
        if filename.lower().endswith(".pdf"):
            from pypdf import PdfReader
            reader=PdfReader(io.BytesIO(data)); text="\n".join((p.extract_text() or "") for p in reader.pages[:30])
        elif filename.lower().endswith(".docx"):
            import zipfile
            from docx import Document
            with zipfile.ZipFile(io.BytesIO(data)) as z:
                if sum(i.file_size for i in z.infolist())>20*1024*1024: raise ValueError("Oversized document")
            text="\n".join(p.text for p in Document(io.BytesIO(data)).paragraphs)
        elif filename.lower().endswith(".txt"): text=data.decode("utf-8")
        else: raise ValueError("Unsupported type")
    except Exception: raise HTTPException(400,"Upload a readable PDF, DOCX or UTF-8 text resume.")
    text=text.strip()[:100000]
    if not text: raise HTTPException(422,"No text extracted; scanned documents need OCR.")
    r=Resume(user_id=u.id,filename=filename,text=text,insights=parse_resume(text)); s.add(r); commit(s); return resume_view(r)
def resume_view(r): return {"id":r.id,"filename":r.filename,"created_at":r.created_at,**r.insights}
@app.get(api+"/resumes")
def resumes(u:U,s:D): return [resume_view(r) for r in s.scalars(select(Resume).where(Resume.user_id==u.id).order_by(Resume.created_at.desc())).all()]
@app.get(api+"/resumes/{id}/results")
def resume_results(id:str,u:U,s:D):
    r=s.get(Resume,id)
    if not r or r.user_id!=u.id: raise HTTPException(404,"Resume not found.")
    return {**resume_view(r),"text":r.text}
class ConfirmSkills(BaseModel): skills:list[str]=Field(max_length=80)
@app.post(api+"/resumes/{id}/confirm")
def confirm_resume(id:str,data:ConfirmSkills,u:U,s:D):
    r=s.get(Resume,id)
    if not r or r.user_id!=u.id: raise HTTPException(404,"Resume not found.")
    if any(sk not in r.insights["skills"] for sk in data.skills): raise HTTPException(422,"Only extracted skills can be confirmed here.")
    p=s.get(Profile,u.id); p.data={**p.data,"skills":list(dict.fromkeys(p.data.get("skills",[])+data.skills))}; commit(s); return p.data
@app.delete(api+"/resumes/{id}")
def remove_resume(id:str,u:U,s:D):
    r=s.get(Resume,id)
    if not r or r.user_id!=u.id: raise HTTPException(404,"Resume not found.")
    s.delete(r); commit(s); return {"ok":True}
@app.get(api+"/notifications")
def notifications(u:U,s:D): return [{"id":n.id,"message":n.message,"read":n.read,"created_at":n.created_at} for n in s.scalars(select(Notification).where(Notification.user_id==u.id).order_by(Notification.created_at.desc())).all()]
@app.post(api+"/notifications/read")
def read_all(u:U,s:D):
    for n in s.scalars(select(Notification).where(Notification.user_id==u.id)): n.read=True
    commit(s); return {"ok":True}
@app.get(api+"/reports/market.csv")
def report_market(s:D,city:str="",role:str="",kind:str="",mode:str="",company:str="",industry:str="",skill:str="",q:str=""):
    out=io.StringIO(); w=csv.writer(out); w.writerow(["title","company","city","industry","kind","mode","salary_min_lpa","salary_max_lpa","source","demo"])
    def safe(v): return "'"+v if isinstance(v,str) and v.startswith(("=","+","-","@","\t","\r")) else v
    for j in jobs_query(s,q,city,role,kind,mode,company,industry,skill): w.writerow([safe(getattr(j,k)) for k in ["title","company","city","industry","kind","mode","salary_min","salary_max","source","demo"]])
    return Response(out.getvalue(),media_type="text/csv",headers={"Content-Disposition":"attachment; filename=careeriq-market.csv"})
@app.get(api+"/reports/profile.json")
def export_profile(u:U,s:D):
    data={"account":user_view(u),"profile":profile(s,u),"applications":applications(u,s),"scenarios":scenarios(u,s),"roadmap":roadmap(u,s),"resumes":[{"filename":r.filename,"text":r.text,"analysis":r.insights} for r in s.scalars(select(Resume).where(Resume.user_id==u.id))]}
    return Response(json.dumps(data,indent=2),media_type="application/json",headers={"Content-Disposition":"attachment; filename=careeriq-profile.json"})
@app.get(api+"/recruiter/jobs")
def recruiter_jobs(u:U,s:D):
    allow(u,"recruiter"); return [job_view(j) for j in s.scalars(select(Job).where(Job.owner_id==u.id,Job.demo==DEMO)).all()]
@app.post(api+"/recruiter/jobs")
def publish_job(data:JobInput,u:U,s:D):
    allow(u,"recruiter",verified=True)
    if profile(s,u).get("company")!=data.company: raise HTTPException(400,"Use the verified company name from your organization profile.")
    attrs=data.model_dump(exclude={"rules"}); j=Job(**attrs,rules=data.rules.model_dump(exclude_none=True),owner_id=u.id,external_key="recruiter-"+uid(),demo=DEMO); s.add(j); record(s,u,"job.published"); commit(s); return job_view(j)
@app.patch(api+"/recruiter/jobs/{id}/close")
def close_job(id:str,u:U,s:D):
    allow(u,"recruiter",verified=True); j=s.get(Job,id)
    if not j or j.owner_id!=u.id: raise HTTPException(404,"Listing not found.")
    j.published=False; commit(s); return {"ok":True}
@app.get(api+"/recruiter/applications")
def recruiter_apps(u:U,s:D):
    allow(u,"recruiter",verified=True)
    return [{**app_view(a,j),"candidate":{"name":candidate.name,"email":candidate.email}} for a,j,candidate in s.execute(select(Application,Job,User).join(Job,Job.id==Application.job_id).join(User,User.id==Application.user_id).where(Job.owner_id==u.id,Job.demo==DEMO)).all()]
class DriveInput(BaseModel):
    title:str=Field(min_length=3,max_length=150)
    institution:str=Field(min_length=3,max_length=150)
    company:str=Field(min_length=3,max_length=150)
    deadline:str=Field(pattern=r"^\d{4}-\d{2}-\d{2}$")
    rules:Rules=Field(default_factory=Rules)
def drive_view(d): return {k:getattr(d,k) for k in ["id","title","institution","company","deadline","rules"]}
@app.post(api+"/university/drives")
def create_drive(data:DriveInput,u:U,s:D):
    allow(u,"university",verified=True)
    inst=profile(s,u).get("institution","")
    if not inst or data.institution!=inst: raise HTTPException(400,"Use your verified institution profile.")
    d=Drive(**data.model_dump(exclude={"rules"}),rules=data.rules.model_dump(exclude_none=True),owner_id=u.id); s.add(d); commit(s); return drive_view(d)
@app.get(api+"/university/drives")
def drives(u:U,s:D):
    if u.role=="university": stmt=select(Drive).where(Drive.owner_id==u.id)
    elif u.role=="student": stmt=select(Drive).where(Drive.institution==profile(s,u).get("institution",""))
    else: raise HTTPException(403,"Campus drives are for institutions and students.")
    return [drive_view(d) for d in s.scalars(stmt)]
@app.post(api+"/university/drives/{id}/register")
def register_drive(id:str,u:U,s:D):
    allow(u,"student"); d=s.get(Drive,id); p=profile(s,u)
    if not d or d.institution!=p.get("institution"): raise HTTPException(404,"Drive not found.")
    if d.deadline<datetime.now(timezone.utc).date().isoformat(): raise HTTPException(400,"Registration closed.")
    if eligibility(d.rules,p)["status"]!="Eligible": raise HTTPException(400,"Eligibility is not fully verified.")
    if not s.get(DriveRegistration,(u.id,id)): s.add(DriveRegistration(user_id=u.id,drive_id=id)); notify(s,u.id,"Campus drive registration recorded."); commit(s)
    return {"ok":True}
@app.get(api+"/admin/users")
def admin_users(u:U,s:D): allow(u,"admin"); return [user_view(x) for x in s.scalars(select(User)).all()]
@app.post(api+"/admin/users/{id}/verify")
def verify(id:str,u:U,s:D):
    allow(u,"admin"); target=s.get(User,id)
    if not target or target.role not in ("recruiter","university"): raise HTTPException(404,"Verification account not found.")
    if not profile(s,target).get("company" if target.role=="recruiter" else "institution"): raise HTTPException(400,"Organization profile must be completed before approval.")
    target.verified=True; notify(s,id,"Organization account approved."); record(s,u,"organization.verified",id); commit(s); return user_view(target)
@app.get(api+"/admin/audit")
def audit(u:U,s:D):
    allow(u,"admin"); return [{"action":x.action,"actor":x.actor,"detail":x.detail,"at":x.created_at} for x in s.scalars(select(Audit).order_by(Audit.created_at.desc()).limit(100))]
class IngestInput(BaseModel): jobs:list[JobInput]=Field(min_length=1,max_length=250)
@app.post(api+"/data/ingest")
def ingest(data:IngestInput,u:U,s:D):
    allow(u,"admin","analyst"); added=dupes=0
    for x in data.jobs:
        key=hashlib.sha256((str(DEMO)+"|"+x.source.lower()+"|"+x.title.lower()+"|"+x.company.lower()+"|"+x.city.lower()).encode()).hexdigest()
        if s.scalar(select(Job).where(Job.external_key==key)): dupes+=1; continue
        s.add(Job(**x.model_dump(exclude={"rules"}),rules=x.rules.model_dump(exclude_none=True),external_key=key,demo=DEMO)); added+=1; s.flush()
    s.add(IngestionRun(actor=u.id,inserted=added,duplicates=dupes)); record(s,u,"data.ingested",str(added)); commit(s); return {"inserted":added,"duplicates":dupes}
@app.get(api+"/data/runs")
def runs(u:U,s:D):
    allow(u,"admin","analyst"); return [{"id":x.id,"inserted":x.inserted,"duplicates":x.duplicates,"created_at":x.created_at} for x in s.scalars(select(IngestionRun).order_by(IngestionRun.created_at.desc()))]
@app.post(api+"/models/train")
def train(u:U,s:D):
    allow(u,"analyst","admin")
    from .training import evaluate_salary
    rows=jobs_query(s); result=evaluate_salary(rows); result["feature_distribution"]=adv.distributions(rows); m=ModelVersion(owner_id=u.id,data=result); s.add(m); commit(s); return {"id":m.id,"status":m.status,**result}
@app.get(api+"/models")
def models(u:U,s:D):
    allow(u,"analyst","admin"); return [{"id":m.id,"status":m.status,"created_at":m.created_at,**m.data} for m in s.scalars(select(ModelVersion).order_by(ModelVersion.created_at.desc()))]
@app.post(api+"/models/{id}/approve")
def approve_model(id:str,u:U,s:D):
    allow(u,"admin"); m=s.get(ModelVersion,id)
    if not m or not m.data.get("available"): raise HTTPException(400,"Only evaluated models can be approved.")
    m.status="approved"; record(s,u,"model.approved",id); commit(s); return {"ok":True}
class Question(BaseModel): question:str=Field(min_length=2,max_length=1000)
@app.post(api+"/ai/analytics")
def analytics_answer(data:Question,u:U,s:D):
    # Explicit deterministic structured query, not simulated LLM. No arbitrary SQL.
    q=data.question.lower(); m=market(jobs_query(s))
    if "skill" in q: answer={"label":"Most requested skills","rows":m["skills"][:10]}
    elif "city" in q or "location" in q: answer={"label":"Listings by location","rows":m["locations"]}
    elif "salary" in q: answer={"label":"Median advertised midpoint (LPA)","value":m["median"],"observations":m["salary_observations"]}
    elif "intern" in q: answer={"label":"Internship listings","value":m["internships"]}
    elif "role" in q or "job" in q: answer={"label":"Listings by role","rows":m["roles"]}
    else: raise HTTPException(422,"Try asking about skills, locations, salary, internships or job roles.")
    return {**answer,"method":"Deterministic analytics query; no generative AI was used.","demo":DEMO,"source":"CareerIQ listing dataset"}

# Advanced career intelligence, deliberately separate from admissions/hiring decisions.
from . import advanced as adv
@app.get(api+"/advanced/planner")
def planner(u:U,s:D,role:str=""):
    p=profile(s,u); role=role or p.get("goal","Data Analyst")
    if role not in ROLES: role="Data Analyst"
    rows=jobs_query(s)
    return {"goal":role,"profile_skills":p.get("skills",[]),"experience":p.get("experience",0),"hours":p.get("hours",5),"roi":adv.roi(rows,p,role,p.get("hours") or 5),"graph":adv.graph(role,p.get("skills",[])),"risk":adv.risk(rows,role),"opportunities":adv.opportunity_stats(rows,p,p.get("skills",[])),"demo":DEMO}
class TwinInput(Simulation):
    experience:float=Field(default=0,ge=0,le=60)
@app.post(api+"/advanced/simulate")
def simulate_twin(data:TwinInput,u:U,s:D):
    if data.role not in ROLES or any(x not in SKILLS for x in data.added_skills):raise HTTPException(422,"Choose catalog skills and role.")
    result=adv.twin(jobs_query(s),profile(s,u),data.role,data.added_skills,data.hours,data.experience)
    obj=Scenario(user_id=u.id,data=result);s.add(obj);commit(s);return {"id":obj.id,**result}
@app.get(api+"/advanced/alternatives")
def get_alternatives(u:U,s:D):return {**adv.alternatives(jobs_query(s),profile(s,u)),"demo":DEMO}
@app.get(api+"/advanced/risk")
def get_risk(s:D,role:str="Data Analyst"):
    if role not in ROLES:raise HTTPException(422,"Choose a catalog role.")
    return {**adv.risk(jobs_query(s),role),"demo":DEMO}
@app.get(api+"/advanced/projects")
def get_projects(u:U,s:D):
    return {"recommendations":adv.project_recommendations(jobs_query(s),profile(s,u))[:6],"saved":[{"id":p.id,**p.data,"completed":p.completed,"evidence":p.evidence} for p in s.scalars(select(ProjectPlan).where(ProjectPlan.user_id==u.id))]}
class RoleInput(BaseModel):role:str=Field(min_length=2,max_length=100)
@app.post(api+"/advanced/projects")
def save_project(data:RoleInput,u:U,s:D):
    plan=next((x for x in adv.project_recommendations(jobs_query(s),profile(s,u)) if x["role"]==data.role),None)
    if not plan:raise HTTPException(422,"Choose a supported role.")
    existing=s.scalar(select(ProjectPlan).where(ProjectPlan.user_id==u.id,ProjectPlan.role==data.role))
    if not existing:existing=ProjectPlan(user_id=u.id,role=data.role,data=plan);s.add(existing);commit(s)
    return {"id":existing.id,**existing.data}
@app.post(api+"/advanced/projects/{id}/complete")
def finish_project(id:str,data:Evidence,u:U,s:D):
    plan=s.get(ProjectPlan,id)
    if not plan or plan.user_id!=u.id:raise HTTPException(404,"Plan not found.")
    if not plan.completed:
        plan.completed=True;plan.evidence=data.evidence;p=s.get(Profile,u.id)
        if p:p.data={**p.data,"projects":list(dict.fromkeys(p.data.get("projects",[])+[plan.data["title"]]))}
        notify(s,u.id,"Portfolio project marked complete: "+plan.data["title"]);commit(s)
    return {"ok":True}
@app.delete(api+"/advanced/projects/{id}")
def delete_plan(id:str,u:U,s:D):
    plan=s.get(ProjectPlan,id)
    if not plan or plan.user_id!=u.id:raise HTTPException(404,"Plan not found.")
    if plan.completed:raise HTTPException(409,"Completed project evidence is preserved. Edit the profile to manage displayed projects.")
    s.delete(plan);commit(s);return {"ok":True}
def practice_view(x):
    data=x.data; pending=data.get("pending")
    return {"id":x.id,"role":data["role"],"question":{k:pending[k] for k in ("skill","question")} if pending else None,"answers":data["answers"],"total":len(data["skills"]),"completed":not pending,"created_at":x.created_at}
@app.get(api+"/advanced/interviews")
def interview_history(u:U,s:D):return [practice_view(x) for x in s.scalars(select(PracticeSession).where(PracticeSession.user_id==u.id).order_by(PracticeSession.created_at.desc()).limit(20))]
@app.post(api+"/advanced/interviews")
def start_interview(data:RoleInput,u:U,s:D):
    if data.role not in ROLES:raise HTTPException(422,"Choose a supported role.")
    gaps=match(ROLES[data.role],profile(s,u).get("skills",[]))["missing"]
    order=list(dict.fromkeys(gaps+ROLES[data.role]))[:4]
    obj=PracticeSession(user_id=u.id,data={"role":data.role,"skills":order,"pending":adv.question(order[0]),"answers":[]});s.add(obj);commit(s);return practice_view(obj)
class AnswerInput(BaseModel):answer:str=Field(min_length=10,max_length=5000)
@app.post(api+"/advanced/interviews/{id}/answer")
def answer_interview(id:str,data:AnswerInput,u:U,s:D):
    obj=s.get(PracticeSession,id)
    if not obj or obj.user_id!=u.id:raise HTTPException(404,"Practice session not found.")
    d=obj.data; q=d.get("pending")
    if not q:raise HTTPException(409,"This session is complete.")
    result=adv.feedback(q,data.answer);answers=d["answers"]+[{"skill":q["skill"],"question":q["question"],"answer":data.answer,**result}]
    remaining=[x for x in d["skills"] if x not in {a["skill"] for a in answers}]
    # Prioritize a foundational skill when an answer missed concepts, no fabricated assessment.
    if result["coverage"]<50 and "Python" in remaining:remaining.remove("Python");remaining.insert(0,"Python")
    obj.data={**d,"answers":answers,"pending":adv.question(remaining[0]) if remaining else None};commit(s);return practice_view(obj)
@app.get(api+"/advanced/source-status")
def source_status(s:D):
    rows=s.scalars(select(SourceSnapshot).order_by(SourceSnapshot.created_at.desc()).limit(60)).all()
    return {"demo":DEMO,"boards":adv.allowed_boards(),"snapshots":[{"source":x.source,"day":x.day,"created_at":x.created_at,**x.data} for x in rows],"note":"Configured public employer posting feeds only. No external applications, cutoff guesses or unverified salary conversions."}
class SourceInput(BaseModel):board:str=Field(pattern=r"^[A-Za-z0-9_-]{1,70}$")
@app.post(api+"/advanced/source-sync")
def sync_source(data:SourceInput,u:U,s:D):
    allow(u,"admin","analyst")
    if DEMO:raise HTTPException(409,"Live ingestion is disabled in synthetic demo mode. Use a separate database with DEMO_MODE=false.")
    board=data.board
    if board not in adv.allowed_boards():raise HTTPException(403,"Configure an authorized board slug in LEVER_BOARD_SLUGS.")
    import httpx
    raw=[]
    try:
        with httpx.Client(timeout=12,follow_redirects=False) as client:
            for skip in range(0,1100,100):
                r=client.get("https://api.lever.co/v0/postings/"+board,params={"mode":"json","skip":skip,"limit":100});r.raise_for_status()
                page=r.json()
                if not isinstance(page,list) or len(page)>100:raise ValueError("Unexpected feed")
                raw.extend(page)
                if len(page)<100:break
            else:raise ValueError("Feed exceeds safe pagination limit")
    except (httpx.HTTPError,ValueError):raise HTTPException(502,"Employer feed unavailable or incomplete; no listing changes made.")
    normalized=[adv.normalize_lever(r,board) for r in raw]
    if any(x is None for x in normalized):raise HTTPException(502,"Employer feed contained invalid records; no listing changes made.")
    seen=set();added=updated=closed=0
    for item in normalized:
        key=item["external_key"]
        if key in seen:continue
        seen.add(key);j=s.scalar(select(Job).where(Job.external_key==key))
        if not j:s.add(Job(**item));added+=1
        else:
            for k,v in item.items():
                if k!="created_at":setattr(j,k,v)
            updated+=1
    for j in s.scalars(select(Job).where(Job.demo==False,Job.company==board,Job.external_key.like("lever-%"))):
        if j.external_key not in seen and j.published:j.published=False;closed+=1
    today=datetime.now(timezone.utc).date().isoformat();source="lever:"+board
    snapshot=s.scalar(select(SourceSnapshot).where(SourceSnapshot.source==source,SourceSnapshot.day==today))
    unique={x["external_key"]:x for x in normalized}
    summary={"active":len(seen),"inserted":added,"updated":updated,"closed":closed,"skills":dict(Counter(sk for x in unique.values() for sk in x["skills"])),"roles":dict(Counter(x["title"] for x in unique.values())),"method":"Complete public job-board inventory; not national job demand."}
    if snapshot:snapshot.data=summary;snapshot.created_at=now()
    else:s.add(SourceSnapshot(source=source,day=today,data=summary))
    record(s,u,"source.synced",source);commit(s);return summary
@app.get(api+"/advanced/model-monitor")
def model_monitor(u:U,s:D):
    allow(u,"admin","analyst")
    rows=jobs_query(s); datasets=adv.distributions(rows)
    versions=s.scalars(select(ModelVersion).order_by(ModelVersion.created_at.desc()).limit(50)).all()
    ref=next((v for v in versions if v.status=="approved" and v.data.get("feature_distribution")),None)
    return {"dataset_rows":len(rows),"versions":len(versions),"approved":sum(v.status=="approved" for v in versions),"reference":ref.id if ref else None,"drift":adv.drift(ref.data["feature_distribution"],datasets) if ref else [],"method":"Total variation distance between current feature distribution and approved reference snapshot, not proof of model degradation. No reference means drift unavailable.","demo":DEMO}
