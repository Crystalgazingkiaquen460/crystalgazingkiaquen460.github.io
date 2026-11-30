from test_models import load
import numpy as np
import pytest

def test_tree():
 m=load('option-pricing'); a=(100,100,1,.05,.2); assert abs(m.binomial_call(*a,1000)-m.black_scholes(*a))<.01

def test_greeks():
 m=load('option-pricing'); a=(100,100,1,.05,.2); h=.001; assert m.greeks(*a)['delta']==pytest.approx((m.black_scholes(100+h,*a[1:])-m.black_scholes(100-h,*a[1:]))/(2*h),abs=1e-7)

def test_frontier():
 m=load('portfolio-optimisation'); f=m.efficient_frontier([.05,.12],[[.04,.01],[.01,.09]]); assert f[-1][0]==pytest.approx(.12); assert all(abs(sum(w)-1)<1e-7 for _,_,w in f)

def test_gaussian():
 m=load('risk-analytics'); assert m.gaussian_risk([-.02]*20)==pytest.approx((.02,.02)); assert m.stress_test([.5,.5],[[-.2,-.1]])==pytest.approx([.15])

def test_direct():
 m=load('pagerank'); a=[[0,1,1],[1,0,0],[0,0,0]]; assert np.allclose(m.pagerank(a)[0],m.stationary_direct(a))

def test_cn():
 m=load('pde-pricing'); a=(100,100,1,.05,.2); assert abs(m.crank_nicolson(*a,320,320)-load('option-pricing').black_scholes(*a))<.01
