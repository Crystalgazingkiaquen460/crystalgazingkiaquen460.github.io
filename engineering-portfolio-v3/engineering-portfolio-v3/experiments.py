"""Reproducible numerical experiments using synthetic inputs."""
from pathlib import Path
import importlib.util
import numpy as np
ROOT=Path(__file__).resolve().parent

def load(name):
    spec=importlib.util.spec_from_file_location(name,ROOT/'projects'/name/'model.py')
    module=importlib.util.module_from_spec(spec); spec.loader.exec_module(module); return module

def main():
    p=load('pagerank'); o=load('option-pricing'); q=load('portfolio-optimisation'); r=load('risk-analytics'); d=load('pde-pricing')
    a=(100,100,1,.05,.2); exact=o.black_scholes(*a)
    results=['# Reproducible experiment results','Synthetic inputs; no live market data.','## PageRank','| Damping | Scores | Iterations |','|---|---|---|']
    for damping in (.5,.85,.95):
        x,n=p.pagerank([[0,1,1],[1,0,0],[0,0,0]],damping); results.append(f'| {damping} | {np.round(x,6).tolist()} | {n} |')
    results += ['## Monte Carlo',f'Analytical benchmark: {exact:.6f}.','| Paths | Price | Standard error | 95% interval |','|---|---|---|---|']
    for n in (1000,10000,100000):
        v,se,ci=o.monte_carlo(*a,n=n); results.append(f'| {n} | {v:.6f} | {se:.6f} | [{ci[0]:.6f}, {ci[1]:.6f}] |')
    results += ['## Portfolio optimisation','| Correlation | Weights | Volatility |','|---|---|---|']
    for corr in (-.5,0,.5):
        w,v=q.minimum_variance([[.04,.06*corr],[.06*corr,.09]]); results.append(f'| {corr} | {np.round(w,6).tolist()} | {np.sqrt(v):.6f} |')
    x=np.random.default_rng(42).normal(0,.01,1000); results += ['## Risk analytics','| Confidence | VaR | ES | Backtest exceedances |','|---|---|---|---|']
    for c in (.95,.99):
        v,e=r.historical_risk(x,c); b=r.backtest(x,250,c); results.append(f'| {c} | {v:.6f} | {e:.6f} | {b["exceedances"]}/{b["observations"]} |')
    results += ['## PDE convergence','| Grid steps (space and time) | Price | Absolute error |','|---|---|---|']
    for n in (40,80,160,320):
        v=d.price_call(*a,n,n); results.append(f'| {n} | {v:.6f} | {abs(v-exact):.6f} |')
    (ROOT/'RESULTS.md').write_text('\n\n'.join(results[:2])+'\n\n'+'\n'.join(results[2:])+'\n',encoding='utf-8')
if __name__=='__main__': main()
