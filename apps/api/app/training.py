import numpy as np
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import make_pipeline
from sklearn.linear_model import Ridge
from sklearn.dummy import DummyRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

def evaluate_salary(jobs):
    rows=sorted([j for j in jobs if j.salary_min is not None and j.salary_max is not None],key=lambda j:j.created_at)
    if len(rows)<40: return {"available":False,"method":"Insufficient labeled records for regression; use empirical salary statistics.","n":len(rows)}
    x=np.array([[j.title,j.city,j.industry,j.mode] for j in rows]); y=np.array([(j.salary_min+j.salary_max)/2 for j in rows])
    split=int(len(rows)*.75)
    encoder=ColumnTransformer([("categorical",OneHotEncoder(handle_unknown="ignore"),[0,1,2,3])])
    model=make_pipeline(encoder,Ridge(alpha=10)); model.fit(x[:split],y[:split]); pred=model.predict(x[split:])
    baseline=DummyRegressor(strategy="median").fit(x[:split],y[:split]).predict(x[split:])
    return {"available":True,"name":"Salary ridge candidate","dataset":"synthetic demo" if all(j.demo for j in rows) else "listing records","n":len(rows),"train_n":split,"test_n":len(rows)-split,"mae":round(float(mean_absolute_error(y[split:],pred)),3),"rmse":round(float(mean_squared_error(y[split:],pred)**.5),3),"r2":round(float(r2_score(y[split:],pred)),3),"baseline_mae":round(float(mean_absolute_error(y[split:],baseline)),3),"method":"Chronological 75/25 evaluation; model approval is recorded, empirical quantiles remain serving baseline.","features":["role","location","industry","work mode"],"limitations":"Synthetic evaluation is not evidence of real market accuracy. Advertised salary midpoints are not actual offers."}
