from collections import Counter
from statistics import median
from datetime import datetime, timezone, timedelta
import random, re, hashlib
import numpy as np
from .db import Job, now

ROLES = {
 "Data Analyst": ["Python","SQL","Excel","Power BI","Statistics","Pandas"],
 "Data Scientist": ["Python","SQL","Statistics","Machine Learning","Pandas","Scikit-learn"],
 "Software Engineer": ["Java","JavaScript","React","SQL","Git","REST APIs"],
 "Cybersecurity Analyst": ["Linux","Networking","Python","SIEM","OWASP","Incident Response"],
 "Cloud Engineer": ["Linux","AWS","Docker","Kubernetes","Terraform","Networking"],
 "ML Engineer": ["Python","Machine Learning","PyTorch","Docker","SQL","MLOps"],
 "Business Analyst": ["SQL","Excel","Power BI","Communication","Statistics"],
 "Frontend Developer": ["JavaScript","TypeScript","React","HTML","CSS","Git"],
 "Data Engineer": ["Python","SQL","Spark","Airflow","Docker","ETL"],
}
SKILLS = sorted(set(sum(ROLES.values(),[])))
RULE_NAMES = {"min_10th":"10th percentage","min_12th":"12th percentage","min_cgpa":"CGPA (10 scale)","max_backlogs":"Active backlogs","graduation_year":"Graduation year","degree":"Degree","branch":"Branch"}
def eligibility(rules, profile):
    tests=[]
    for key,required in rules.items():
        if key not in RULE_NAMES or required is None: continue
        field={"min_10th":"marks10","min_12th":"marks12","min_cgpa":"cgpa","max_backlogs":"backlogs"}.get(key,key)
        value=profile.get(field)
        if value is None or value=="": result="unknown"
        elif key.startswith("min_"): result="met" if float(value)>=float(required) else "not met"
        elif key.startswith("max_"): result="met" if float(value)<=float(required) else "not met"
        elif key=="graduation_year": result="met" if int(value)==int(required) else "not met"
        else: result="met" if str(value).strip().lower()==str(required).strip().lower() else "not met"
        tests.append({"requirement":RULE_NAMES[key],"required":required,"candidate":value,"result":result})
    status="Requirements unavailable" if not tests else "Ineligible" if any(t["result"]=="not met" for t in tests) else "Partially verified" if any(t["result"]=="unknown" for t in tests) else "Eligible"
    return {"status":status,"checks":tests,"note":"Only published listing-specific requirements are evaluated. Unlisted conditions are unknown."}
def match(required, skills):
    owned={s.casefold().strip() for s in skills}
    met=[s for s in required if s.casefold() in owned]
    return {"score":round(100*len(met)/len(required)) if required else None,"met":met,"missing":[s for s in required if s not in met],"method":"Exact normalized skill overlap; not hiring probability"}
def parse_resume(text):
    skills=[s for s in SKILLS if re.search(r"(?<![\w])"+re.escape(s)+r"(?![\w])",text,re.I)]
    sections=[s for s in ["education","skills","experience","projects","certifications"] if re.search(r"\b"+s+r"\b",text,re.I)]
    quantified=bool(re.search(r"\b\d+(?:\.\d+)?\s*(?:%|percent|users|projects|months)",text,re.I))
    score=min(100, len(sections)*10+min(len(skills)*5,35)+(15 if quantified else 0))
    return {"skills":skills,"sections":sections,"score":score,"quantified":quantified,"method":"CareerIQ rule-based compatibility estimate, not an employer ATS score.","suggestions":[*(["Add clear education, skills and project headings."] if len(sections)<3 else []),*(["Add truthful quantified outcomes where available."] if not quantified else []),"Confirm extracted skills before saving to your profile."]}
def demo_jobs():
    r=random.Random(2028)
    cities=["Bengaluru","Hyderabad","Pune","Delhi NCR","Mumbai","Chennai"]
    industries=["Technology","Financial Services","Healthcare","Manufacturing","Education"]
    companies=["Sample Nova Labs","Sample Meridian Systems","Sample Prism Analytics","Sample Orbit Cloud","Sample Vertex Digital","Sample Cedar Works"]
    start=datetime.now(timezone.utc)
    for i in range(216):
        role=list(ROLES)[i%len(ROLES)]; company=companies[(i//3)%len(companies)]
        salary=round(r.uniform(3.2,16.0),1)
        kind="Internship" if i%5==0 else "Full-time"
        rules={} if i%4==0 else {"graduation_year":2028} if i%5==0 else {"min_cgpa":6.5,"max_backlogs":0} if i%4==1 else {"min_10th":60,"min_12th":60,"min_cgpa":7,"max_backlogs":0}
        yield dict(title=role,company=company,city=cities[(i//2)%len(cities)],industry=industries[i%len(industries)],kind=kind,mode=["Hybrid","Remote","On-site"][i%3],description="Fictional practice listing to explore the CareerIQ workflow. Not a real vacancy.",skills=ROLES[role],rules=rules,salary_min=salary if kind=="Full-time" else None,salary_max=round(salary*1.4,1) if kind=="Full-time" else None,source="Synthetic CareerIQ dataset v1",external_key=f"demo-v1-{i}",demo=True,created_at=(start-timedelta(days=i%180)).isoformat())
def counts(items):
    return [{"name":k,"value":v} for k,v in Counter(items).most_common()]
def market(jobs):
    salaried=[(j.salary_min+j.salary_max)/2 for j in jobs if j.salary_min is not None and j.salary_max is not None]
    trends=Counter(j.created_at[:7] for j in jobs)
    return {"total":len(jobs),"companies":len({j.company for j in jobs}),"internships":sum(j.kind=="Internship" for j in jobs),"remote":round(100*sum(j.mode=="Remote" for j in jobs)/max(1,len(jobs))),"median":round(median(salaried),1) if salaried else None,"salary_observations":len(salaried),"skills":counts([s for j in jobs for s in j.skills]),"roles":counts(j.title for j in jobs),"locations":counts(j.city for j in jobs),"industries":counts(j.industry for j in jobs),"company_counts":counts(j.company for j in jobs),"modes":counts(j.mode for j in jobs),"trends":[{"name":k,"value":v} for k,v in sorted(trends.items())],"salary_unit":"INR lakh/year (full-time advertised ranges only)"}
def salary_estimate(jobs,role,city=None):
    vals=[(j.salary_min+j.salary_max)/2 for j in jobs if j.title==role and (not city or j.city==city) and j.salary_min is not None and j.salary_max is not None]
    if len(vals)<5: return {"available":False,"n":len(vals),"method":"At least 5 advertised salary observations required; no prediction generated."}
    return {"available":True,"n":len(vals),"low":round(float(np.quantile(vals,.25)),1),"median":round(float(np.median(vals)),1),"high":round(float(np.quantile(vals,.75)),1),"unit":"INR lakh/year","method":"Empirical 25th–75th percentiles of advertised salary midpoints, not a guaranteed offer."}
def forecast(jobs,skill=None,role=None):
    data=Counter(j.created_at[:7] for j in jobs if (not skill or skill in j.skills) and (not role or role==j.title))
    months=sorted(set(j.created_at[:7] for j in jobs))
    values=[data[m] for m in months]
    if len(months)<4: return {"available":False,"method":"Insufficient monthly observations"}
    # Exclude latest potentially incomplete month, evaluate naive on preceding complete months.
    months,values=months[:-1],values[:-1]
    errors=[abs(values[i]-values[i-1]) for i in range(1,len(values))]
    err=float(np.mean(errors))
    return {"available":True,"history":[{"name":m,"value":v} for m,v in zip(months,values)],"forecast":[{"name":f"+{i} month","value":values[-1],"low":max(0,round(values[-1]-err)),"high":round(values[-1]+err)} for i in range(1,7)],"mae":round(err,2),"method":"Last complete month (naive baseline); historical one-step MAE, illustrative error band, not calibrated confidence."}
