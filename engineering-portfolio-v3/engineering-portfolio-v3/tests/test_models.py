import importlib.util
from pathlib import Path
import numpy as np
import pytest

def load(name):
    p=Path(__file__).resolve().parents[1]/'projects'/name/'model.py'
    spec=importlib.util.spec_from_file_location(name,p); m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m

def test_pagerank():
    m=load('pagerank'); x,_=m.pagerank([[0,1],[1,0]]); assert np.allclose(x,[.5,.5])
    x,_=m.pagerank([[0,1],[0,0]]); assert np.isclose(x.sum(),1) and x[1]>x[0]
    with pytest.raises(ValueError): m.pagerank([[0,-1],[1,0]])

def test_pricing():
    m=load('option-pricing'); a=(100,100,1,.05,.2); exact=m.black_scholes(*a)
    assert exact==pytest.approx(10.45058357); p,se,_=m.monte_carlo(*a); assert abs(p-exact)<4*se
    assert m.monte_carlo(*a)==m.monte_carlo(*a)

def test_optimisation():
    m=load('portfolio-optimisation'); w,v=m.minimum_variance([[.04,0],[0,.09]])
    assert np.allclose(w,[.09/.13,.04/.13],atol=1e-6); assert v<.04
    with pytest.raises(ValueError): m.minimum_variance([[1,2],[2,1]])

def test_risk():
    m=load('risk-analytics'); v,e=m.historical_risk([-.04,-.03,-.02,-.01],.5); assert v==pytest.approx(.02); assert e==pytest.approx(.035)
    assert m.backtest([0,0,0,-.1],3)['exceedances']==1

def test_pde():
    m=load('pde-pricing'); exact=load('option-pricing').black_scholes(100,100,1,.05,.2)
    coarse=m.price_call(100,100,1,.05,.2,40,40); fine=m.price_call(100,100,1,.05,.2,200,200)
    assert abs(fine-exact)<.05 and abs(fine-exact)<abs(coarse-exact)

def test_pagerank_singleton():
    x,_=load('pagerank').pagerank([[0]]); assert np.allclose(x,[1])

def test_pricing_invalid():
    with pytest.raises(ValueError): load('option-pricing').monte_carlo(100,100,1,.05,.2,n=1)

def test_optimisation_constraints():
    w,v=load('portfolio-optimisation').minimum_variance([[.04,.01],[.01,.09]])
    assert np.isclose(w.sum(),1) and (w>=0).all() and v<=.0375

def test_risk_constant():
    assert load('risk-analytics').historical_risk([-.02]*20)==pytest.approx((.02,.02))

def test_pde_invalid():
    with pytest.raises(ValueError): load('pde-pricing').price_call(100,100,1,.05,.2,2,10)
