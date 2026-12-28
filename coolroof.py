"""Cool-roof heat & payback screening for Bangladesh buildings (illustrative)."""
import math, random
def assess(area=120, albedo_old=0.25, albedo_new=0.75, solar=4.8, days=300, u=2.0, cop=3.0, tariff=10, cost_m2=450, transfer=0.08):
    if area<=0 or solar<0 or cop<=0: raise ValueError("invalid")
    d=max(0.0, albedo_new-albedo_old)
    # absorbed solar reduction kWh/yr thermal reaching roof
    absorbed=area*solar*days*d
    # fraction transmitted indoors (screening transfer, scaled by U/2)
    indoor_heat=absorbed*transfer*(u/2.0)
    elec_saved=indoor_heat/cop
    money=elec_saved*tariff
    cost=area*cost_m2
    payback=cost/money if money>0 else float('inf')
    peak_dt=9*d*(u/2.0)  # indicative indoor peak temp reduction C, capped
    peak_dt=min(peak_dt,8.0)
    co2=elec_saved*0.67
    return dict(delta_albedo=d, absorbed_kwh=absorbed, indoor_heat_kwh=indoor_heat, elec_saved_kwh=elec_saved, money_saved_bdt=money, cost_bdt=cost, payback_years=payback, peak_dt_c=peak_dt, co2_kg=co2)
def monte_carlo(n=4000, seed=42, **kw):
    rng=random.Random(seed); vals=[]
    for _ in range(n):
        k=dict(kw); k['solar']=max(0,rng.gauss(kw.get('solar',4.8),0.6)); k['albedo_new']=min(0.95,max(0,rng.gauss(kw.get('albedo_new',0.75),0.07))); k['tariff']=max(0,rng.gauss(kw.get('tariff',10),1.5))
        vals.append(assess(**k)['payback_years'])
    vals.sort(); return dict(p10=vals[int(.1*n)], p50=vals[int(.5*n)], p90=vals[int(.9*n)], prob_payback_5=sum(v<5 for v in vals)/n)
def rank(rows):
    out=[]
    for r in rows:
        a=assess(**{k:v for k,v in r.items() if k!='name'}); out.append((r['name'],a['payback_years'],a['elec_saved_kwh']))
    return sorted(out,key=lambda x:x[1])
if __name__=='__main__':
    print(assess()); print(monte_carlo())
