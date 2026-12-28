from coolroof import assess, monte_carlo, rank
import math
def test_example():
 a=assess(); assert abs(a['delta_albedo']-.5)<1e-9; assert a['elec_saved_kwh']>0; assert a['payback_years']>0
def test_no_gain():
 a=assess(albedo_new=.2); assert a['elec_saved_kwh']==0 and math.isinf(a['payback_years'])
def test_area_scales():
 assert abs(assess(area=240)['elec_saved_kwh']-2*assess()['elec_saved_kwh'])<1e-6
def test_mc():
 m=monte_carlo(500); assert m['p10']<=m['p50']<=m['p90']; assert 0<=m['prob_payback_5']<=1
def test_rank():
 r=rank([dict(name='a'),dict(name='b',albedo_new=.9)]); assert r[0][0]=='b'
def test_peak_cap(): assert assess(albedo_old=0,albedo_new=1,u=10)['peak_dt_c']<=8
