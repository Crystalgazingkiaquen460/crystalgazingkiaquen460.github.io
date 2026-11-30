import numpy as np
from scipy.special import ndtr

def validate(s,k,t,sigma):
    if min(s,k,t,sigma)<=0 or not np.isfinite([s,k,t,sigma]).all(): raise ValueError('Positive finite inputs required')

def black_scholes(s,k,t,r,sigma):
    validate(s,k,t,sigma)
    d1=(np.log(s/k)+(r+sigma**2/2)*t)/(sigma*np.sqrt(t)); d2=d1-sigma*np.sqrt(t)
    return float(s*ndtr(d1)-k*np.exp(-r*t)*ndtr(d2))

def monte_carlo(s,k,t,r,sigma,n=100000,seed=42):
    validate(s,k,t,sigma)
    if n<2: raise ValueError('At least two paths required')
    z=np.random.default_rng(seed).standard_normal(n)
    terminal=s*np.exp((r-sigma**2/2)*t+sigma*np.sqrt(t)*z)
    payoff=np.exp(-r*t)*np.maximum(terminal-k,0)
    price=float(payoff.mean()); se=float(payoff.std(ddof=1)/np.sqrt(n))
    return price,se,(price-1.96*se,price+1.96*se)

if __name__=='__main__':
    args=(100,100,1,.05,.2)
    print('Analytic:',black_scholes(*args),'Monte Carlo:',monte_carlo(*args))

def binomial_call(s,k,t,r,sigma,steps=500):
    """Cox–Ross–Rubinstein recombining tree, O(steps²) time."""
    validate(s,k,t,sigma)
    if steps<1 or not np.isfinite(r): raise ValueError('Invalid tree')
    dt=t/steps; u=np.exp(sigma*np.sqrt(dt)); d=1/u
    p=(np.exp(r*dt)-d)/(u-d)
    if not 0<=p<=1: raise ValueError('No-arbitrage condition violated')
    j=np.arange(steps+1); v=np.maximum(s*u**j*d**(steps-j)-k,0)
    for _ in range(steps): v=np.exp(-r*dt)*((1-p)*v[:-1]+p*v[1:])
    return float(v[0])

def greeks(s,k,t,r,sigma):
    validate(s,k,t,sigma)
    d1=(np.log(s/k)+(r+sigma*sigma/2)*t)/(sigma*np.sqrt(t)); d2=d1-sigma*np.sqrt(t)
    pdf=np.exp(-d1*d1/2)/np.sqrt(2*np.pi)
    return {'delta':float(ndtr(d1)), 'gamma':float(pdf/(s*sigma*np.sqrt(t))), 'vega':float(s*pdf*np.sqrt(t)), 'theta':float(-s*pdf*sigma/(2*np.sqrt(t))-r*k*np.exp(-r*t)*ndtr(d2)), 'rho':float(k*t*np.exp(-r*t)*ndtr(d2))}
