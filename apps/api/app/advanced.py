"""Explainable career intelligence; never converts skill gaps into hiring probability."""
from collections import Counter
from hashlib import sha256
from statistics import mean
import math,re,os
from urllib.parse import urlsplit
from datetime import datetime,timezone
from .intelligence import ROLES, SKILLS, match, eligibility, salary_estimate, counts
from .db import now, Job, SourceSnapshot

HOURS={"Python":40,"SQL":30,"Excel":15,"Power BI":25,"Statistics":40,"Machine Learning":60,"Linux":30,"Networking":35,"Docker":20,"React":45,"Java":60,"Kubernetes":45,"AWS":45,"Git":12,"HTML":15,"CSS":20,"Communication":20}
def hours_for(skill): return HOURS.get(skill,30)
def eligible_jobs(rows,p): return [j for j in rows if eligibility(j.rules,p)["status"]!="Ineligible"]
def opportunity_stats(rows,p,skills):
    usable=eligible_jobs(rows,p)
    matching=[j for j in usable if j.skills and (match(j.skills,skills)["score"] or 0)>=50]
    return {"matching":len(matching),"verified":sum(eligibility(j.rules,p)["status"]=="Eligible" for j in matching),"unknown":sum(eligibility(j.rules,p)["status"]!="Eligible" for j in matching)}
def roi(rows,p,role,weekly):
    owned=p.get("skills",[]); baseline=opportunity_stats(rows,p,owned)
    result=[]
    for s in ROLES[role]:
        if s.casefold() in {x.casefold() for x in owned}: continue
        updated=opportunity_stats(rows,p,owned+[s]); delta=max(0,updated["matching"]-baseline["matching"])
        h=hours_for(s); before=match(ROLES[role],owned)["score"] or 0; after=match(ROLES[role],owned+[s])["score"] or 0
        result.append({"skill":s,"hours":h,"weeks":round(h/weekly,1),"extra_matches":delta,"extra_verified":updated["verified"]-baseline["verified"],"skill_match_gain":after-before,"per_10_hours":round(delta/h*10,2),"demand":sum(s in j.skills for j in rows)})
    return {"baseline":baseline,"items":sorted(result,key=lambda v:(v["per_10_hours"],v["demand"]),reverse=True),"method":"Extra listings crossing 50% known-skill overlap per 10 estimated learning hours. Academic failures excluded. Unknown requirements are not verified eligibility. No causal salary or employment claim."}
def twin(rows,p,role,skills,weekly,experience):
    owned=p.get("skills",[]); future=list(dict.fromkeys(owned+skills)); required=ROLES[role]
    before=match(required,owned); after=match(required,future); before_o=opportunity_stats(rows,p,owned); after_o=opportunity_stats(rows,p,future)
    return {"role":role,"added_skills":skills,"before":before,"after":after,"change":(after["score"] or 0)-(before["score"] or 0),
    "before_opportunities":before_o,"after_opportunities":after_o,"experience_before":p.get("experience") or 0,"experience_after":experience,
    "estimated_weeks":round(sum(hours_for(s) for s in after["missing"])/weekly,1),"weekly_hours":weekly,"salary":salary_estimate(rows,role),
    "method":"Rule-based career digital twin: same listing snapshot and requirements, scenario skill changes only. Experience is recorded as a hypothetical, not used to invent matches. Salary is a descriptive market range, not the effect of learning or a guarantee."}
def graph(role,owned):
    core=ROLES[role]
    neighbors=sorted([{"role":r,"shared":sorted(set(core)&set(sk)),"transfer":len(set(core)&set(sk))} for r,sk in ROLES.items() if r!=role],key=lambda x:x["transfer"],reverse=True)
    return {"role":role,"skills":[{"name":x,"owned":x.casefold() in {s.casefold() for s in owned},"linked_roles":[r for r,sk in ROLES.items() if x in sk]} for x in core],"related_roles":neighbors[:5],"method":"Curated role-skill catalog and exact shared-skill edges; not a credential equivalence guarantee."}
def alternatives(rows,p,limit=12):
    owned=p.get("skills",[]); known=[]; unknown=[]; failed=0
    reason_counts=Counter()
    for j in rows:
        e=eligibility(j.rules,p); m=match(j.skills,owned)
        if e["status"]=="Ineligible":
            failed+=1
            for t in e["checks"]:
                if t["result"]=="not met": reason_counts[t["requirement"]]+=1
            continue
        record={"id":j.id,"title":j.title,"company":j.company,"city":j.city,"status":e["status"],"checks":e["checks"],"skill_match":m["score"],"source":j.source,"record_date":j.created_at}
        (known if e["status"]=="Eligible" else unknown).append(record)
    for group in (known,unknown): group.sort(key=lambda v:(v["skill_match"] is not None,v["skill_match"] or 0),reverse=True)
    return {"failed":failed,"verified_count":len(known),"unknown_count":len(unknown),"reasons":counts(reason_counts.elements()),"verified":known[:limit],"unknown":unknown[:limit],"note":"Alternatives are listing-level. Requirements not published or not fully verified are explicitly separated."}
def risk(rows,role):
    selected=[j for j in rows if j.title==role or any(sk in ROLES[role] for sk in j.skills) and len(set(j.skills)&set(ROLES[role]))>=3]
    if not rows or len(selected)<5:return {"available":False,"n":len(selected),"method":"At least five role-related listing observations required."}
    counts_company=Counter(j.company for j in selected); n=len(selected)
    concentration=sum((v/n)**2 for v in counts_company.values())
    share=n/len(rows); lack=1-min(1,share/.2)
    score=round(100*(.55*concentration+.45*lack))
    return {"available":True,"n":n,"score":score,"level":"Higher observed concentration / scarcity" if score>=65 else "Moderate observed concentration / scarcity" if score>=35 else "Lower observed concentration / scarcity","company_count":len(counts_company),"share":round(100*share,1),"concentration":round(concentration,3),"method":"Index = 55% company concentration (Herfindahl) + 45% relative listing scarcity. Coverage-limited descriptive index, not an individual employment probability or measured applicant competition."}
PROJECTS={
 "Data Analyst":("Hiring Pulse Dashboard","Build a filtered BI dashboard from source-tagged listing data.",["Collect and validate an authorized dataset","Create SQL aggregation queries","Build a dashboard with salary coverage and location filters","Publish methodology and limitations"]),
 "Data Scientist":("Career Demand Forecast Lab","Compare a naive baseline with a trained time-series model.",["Prepare chronological data splits","Build and evaluate baselines","Train a candidate model and compare error","Document uncertainty and failure cases"]),
 "Software Engineer":("Opportunity Tracker API","Build an authenticated application tracker with ownership checks.",["Design relational schema","Build REST endpoints","Implement role guards","Write integration tests"]),
 "Cybersecurity Analyst":("Security Event Analytics Lab","Analyse fictional or authorized local logs and explain anomalies.",["Generate safe sample events","Normalize logs","Build evidence-led alerts","Write incident triage report"]),
 "Cloud Engineer":("Resilient Career API Lab","Containerize a small analytics service and monitor health.",["Define Docker architecture","Implement health checks","Add logging and tests","Document cost and resilience"]),
 "ML Engineer":("Model Quality Monitor","Track dataset versions and compare baseline/candidate models.",["Prepare versioned data","Train and evaluate candidate","Measure distribution differences","Create reproducible monitoring report"]),
 "Business Analyst":("Opportunity Decision Brief","Translate job market observations into business recommendations.",["Define business question","Measure data coverage","Create comparison visuals","Deliver evidence-based briefing"]),
 "Frontend Developer":("Accessible Analytics Workspace","Build a mobile-first data application with clear interaction states.",["Design component system","Connect data APIs","Implement filters and accessibility","Verify mobile workflow"]),
 "Data Engineer":("Incremental Job Data Pipeline","Implement reliable, source-tagged ingestion and deduplication.",["Design source schema","Validate and normalize records","Implement idempotent sync","Record pipeline metrics"])
}
def project_recommendations(rows,p):
    candidates=[]
    for role,(title,description,steps) in PROJECTS.items():
        gaps=match(ROLES[role],p.get("skills",[]))["missing"]; demand=sum(j.title==role for j in rows)
        candidates.append({"role":role,"title":title,"description":description,"steps":steps,"skills":gaps[:4],"observed_role_listings":demand,"estimated_hours":sum(hours_for(s) for s in gaps[:4]) or 12,"method":"Curated evidence-producing project linked to skill gaps and role listing count; no fabricated experience."})
    return sorted(candidates,key=lambda x:(x["role"]==p.get("goal"),x["observed_role_listings"],-x["estimated_hours"]),reverse=True)
QUESTION_BANK={
 "Python":("How would you process a large CSV safely and handle missing or invalid values in Python?",["validation","missing","chunks","memory","test"]),
 "SQL":("Explain how you would find duplicate customers and aggregate monthly metrics using SQL.",["group by","having","join","count","date"]),
 "Machine Learning":("How would you evaluate a predictive model without data leakage?",["train","test","validation","baseline","metric"]),
 "Statistics":("How would you explain uncertainty and selection bias in an observed dataset?",["sample","bias","confidence","distribution","assumption"]),
 "React":("How would you handle asynchronous API requests and error states in a React dashboard?",["loading","error","state","effect","cancel"]),
 "Java":("How would you design a REST service in Java to prevent invalid data and unauthorized access?",["validation","exception","authorization","test","service"]),
 "Linux":("How would you diagnose a service failing to start on a Linux server?",["logs","systemctl","permissions","configuration","process"]),
 "Networking":("Explain the steps involved when a browser connects securely to an HTTPS API.",["dns","tcp","tls","certificate","http"]),
 "Docker":("Explain how you would package and deploy a service with reproducible container dependencies.",["image","dockerfile","environment","health","volume"]),
 "Excel":("How would you clean spreadsheet data and create a reliable summary?",["duplicate","missing","pivot","formula","validation"]),
 "Power BI":("How would you design a dashboard that represents data coverage and filters accurately?",["model","measure","filter","relationship","source"]),
 "SIEM":("How would you investigate an alert using authorized sample security logs?",["logs","correlation","evidence","severity","false positive"]),
 "AWS":("How would you deploy a cloud service securely while controlling cost?",["iam","monitor","network","budget","health"]),
 "ETL":("How would you ensure an incremental data pipeline does not duplicate records?",["key","deduplicate","validation","idempotent","checkpoint"]),
}
def question(skill):
    q,terms=QUESTION_BANK.get(skill,(f"Describe a real or practice project using {skill}. Explain the problem, approach, validation and trade-offs.",["problem","approach","test","result","trade"]))
    return {"skill":skill,"question":q,"terms":terms}
def feedback(q,answer):
    text=answer.casefold(); found=[t for t in q["terms"] if t.casefold() in text]
    return {"covered":found,"missing":[t for t in q["terms"] if t not in found],"coverage":round(100*len(found)/len(q["terms"])),"feedback":"Explain how your approach works, support it with truthful evidence and discuss missing concepts. Keyword presence alone is not correctness.","method":"Transparent keyword rubric for practice, not hiring assessment or LLM judgment."}
def distributions(rows):
    total=max(len(rows),1); return {k: {str(n):v/total for n,v in Counter(getattr(j,k) for j in rows).items()} for k in ["title","city","industry","mode"]}
def drift(reference,current):
    result=[]
    for feature,before in reference.items():
        after=current.get(feature,{})
        if not before or not after: continue
        # total variation distance, bounded 0..1, descriptive only
        tv=.5*sum(abs(before.get(k,0)-after.get(k,0)) for k in set(before)|set(after))
        result.append({"feature":feature,"distance":round(tv,3),"note":"Review" if tv>=.2 else "Low observed difference"})
    return result
def allowed_boards(): return list(dict.fromkeys(s.strip() for s in os.getenv("LEVER_BOARD_SLUGS","").split(",") if re.fullmatch(r"[A-Za-z0-9_-]{1,70}",s.strip())))
def normalize_lever(raw,slug):
    if not isinstance(raw,dict): return None
    id=raw.get("id"); title=raw.get("text"); source=raw.get("hostedUrl")
    if not all(isinstance(v,str) and v.strip() for v in (id,title,source)):return None
    u=urlsplit(source)
    if u.scheme!="https" or u.hostname not in ("jobs.lever.co","jobs.eu.lever.co") or not u.path.startswith("/"+slug+"/"):return None
    cat=raw.get("categories") if isinstance(raw.get("categories"),dict) else {}
    desc=raw.get("descriptionPlain") if isinstance(raw.get("descriptionPlain"),str) else ""
    # Store only a short factual summary and extracted explicit skills, not employer text or inferred cutoff.
    skills=[s for s in SKILLS if re.search(r"(?<![\w])"+re.escape(s)+r"(?![\w])",title+" "+desc,re.I)]
    kind=cat.get("commitment",""); kind="Internship" if "intern" in str(kind).lower() or "intern" in title.lower() else "Full-time" if "full time" in str(kind).lower().replace("-"," ") else "Other"
    mode={"remote":"Remote","hybrid":"Hybrid","onsite":"On-site"}.get(raw.get("workplaceType"),"Unknown")
    salary=raw.get("salaryRange") or {}; low=high=None
    if isinstance(salary,dict) and str(salary.get("currency","")).upper()=="INR" and salary.get("interval")=="per-year-salary" and kind=="Full-time":
        lo,hi=salary.get("min"),salary.get("max")
        if isinstance(lo,(int,float)) and isinstance(hi,(int,float)) and 0<=lo<=hi and math.isfinite(hi):low,high=lo/100000,hi/100000
    created=now()
    ts=raw.get("createdAt")
    if isinstance(ts,(int,float)) and 0<ts<4102444800000:created=datetime.fromtimestamp(ts/1000,timezone.utc).isoformat()
    return dict(title=title[:150],company=slug[:150],city=str(cat.get("location") or "Not published")[:100],industry=str(cat.get("team") or cat.get("department") or "Not published")[:100],kind=kind,mode=mode,description="Published employer listing. Open the official posting for full details and requirements.",skills=skills,rules={},salary_min=low,salary_max=high,source=source[:500],external_key="lever-"+sha256((slug+"|"+id).encode()).hexdigest(),demo=False,published=True,created_at=created)

def source_forecast(records,boards,skill="",role=""):
    """Forecast active inventory; no claims about aggregate labor-market demand."""
    from datetime import date,timedelta
    selected={"lever:"+b for b in boards}; daily={}
    for record in records:
        if record.source in selected:daily.setdefault(record.day,{})[record.source]=record.data
    usable={d:row for d,row in daily.items() if set(row)==selected and selected}
    if not usable:return {"available":False,"method":"No complete daily employer-board snapshots. Refresh configured feeds over time first."}
    last=date.fromisoformat(max(usable))
    dates=[]
    for i in range(90):
        d=(last-timedelta(days=i)).isoformat()
        if d not in usable:break
        dates.append(d)
    dates.reverse()
    if len(dates)<7:return {"available":False,"method":f"Need at least seven consecutive complete daily board snapshots; currently {len(dates)}."}
    def value(row):
        if skill:return row.get("skills",{}).get(skill,0)
        if role:return row.get("roles",{}).get(role,0)
        return row["active"]
    if role and skill:return {"available":False,"method":"Select one role or one skill for connected daily inventory forecasts."}
    values=[sum(value(r) for r in usable[d].values()) for d in dates]
    error=mean(abs(a-b) for a,b in zip(values,values[1:]))
    return {"available":True,"history":[{"name":d,"value":v} for d,v in zip(dates,values)],"forecast":[{"name":(last+timedelta(days=i)).isoformat(),"value":values[-1],"low":max(0,round(values[-1]-error)),"high":round(values[-1]+error)} for i in range(1,8)],"mae":round(error,2),"method":"Naive last-day active employer-board inventory forecast, seven-day horizon. Historical one-step MAE; illustrative error band only. Not nationwide hiring demand.","horizon":"Seven-day active listing inventory"}
