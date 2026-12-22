import math, numpy as np, sys
sys.path[:0]=['experiments','src']
from run_experiments import _featurize
from tourist_safety.anomaly import IsolationForestDetector, LOFDetector
from tourist_safety.simulator import *
from tourist_safety.simulator import _offset_point,_interpolate_route
zones,route=default_test_geography()

def shift(t,offs):
    for o,(dx,dy) in zip(t.observations,offs):
        p=_offset_point(o.lat,o.lon,dx,dy); o.lat,o.lon=p.lat,p.lon
    return t
def make(kind,i,rng):
    t=generate_trajectory(f"s{i}",f"u{i}","normal",zones,route,rng,gps_noise_m=3.5)
    n=len(t.observations)
    if kind=="detour":   # walk 25-60 m to a shop, pause, walk back
        d=rng.uniform(25,60)
        return shift(t,[(0,-d*float(np.clip(min(k-4,20-k)/5,0,1))) for k in range(n)])
    if kind=="drift":    # time-correlated GPS error, sigma 8 m per axis
        e=rng.normal(0,8,2); out=[]
        for k in range(n):
            e=0.9*e+math.sqrt(1-0.81)*rng.normal(0,8,2); out.append(tuple(e))
        return shift(t,out)
    return t
res={}
for s in range(10):
    tr=generate_dataset(400,seed=42+s,gps_noise_m=3.5); va=generate_dataset(150,seed=108+s,gps_noise_m=3.5)
    Xn,_,_=_featurize([t for t in tr if not t.is_anomalous]); Xv,yv,_=_featurize(va)
    dets={"IF":IsolationForestDetector(n_estimators=200,contamination=0.08,random_state=42),"LOF":LOFDetector(n_neighbors=20,contamination=0.08)}
    for name,d in dets.items():
        d.fit(Xn,Xv,yv)
        for kind in ["plain walk","detour","drift"]:
            rng=np.random.default_rng(900+s)
            X,_,_=_featurize([make(kind,i,rng) for i in range(200)])
            res.setdefault((name,kind),[]).append(float(np.mean(d.predict(X))))
for k,v in res.items(): print(k, f"false-flag rate {100*np.mean(v):.1f}% +/- {196*np.std(v,ddof=1)/math.sqrt(len(v)):.1f}%", f"min {100*min(v):.1f}% max {100*max(v):.1f}%")
