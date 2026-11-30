import numpy as np

def historical_risk(returns, confidence=.95):
    losses=-np.asarray(returns,dtype=float)
    if losses.ndim!=1 or len(losses)<2 or not np.isfinite(losses).all() or not 0<confidence<1: raise ValueError('Invalid returns or confidence')
    ordered=np.sort(losses)[::-1]; mass=(1-confidence)*len(losses)
    whole=int(np.floor(mass)); fraction=mass-whole
    es=(ordered[:whole].sum()+fraction*ordered[whole])/mass
    var=np.quantile(losses,confidence,method='inverted_cdf')
    return float(var),float(es)

def backtest(returns,window=250,confidence=.95):
    x=np.asarray(returns,dtype=float)
    if window<2 or len(x)<=window: raise ValueError('Insufficient history')
    forecasts=np.array([historical_risk(x[i-window:i],confidence)[0] for i in range(window,len(x))])
    hits=-x[window:]>forecasts
    return {'observations':len(hits),'exceedances':int(hits.sum()),'rate':float(hits.mean())}

if __name__=='__main__':
    x=np.random.default_rng(42).normal(0,.01,1000)
    print(historical_risk(x),backtest(x))

def gaussian_risk(returns,confidence=.95):
    from scipy.stats import norm
    historical_risk(returns,confidence)
    x=-np.asarray(returns,float); z=norm.ppf(confidence); sd=x.std(ddof=1)
    return float(x.mean()+sd*z),float(x.mean()+sd*norm.pdf(z)/(1-confidence))

def stress_test(weights,shocks):
    w=np.asarray(weights,float); s=np.asarray(shocks,float)
    if w.ndim!=1 or s.ndim!=2 or s.shape[1]!=len(w) or not np.isfinite(w).all() or not np.isfinite(s).all() or not np.isclose(w.sum(),1): raise ValueError('Invalid scenarios')
    return -(s@w)
