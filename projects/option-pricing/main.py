import math, random, statistics

def price(s=100,k=100,r=.05,sigma=.2,t=1,n=50000):
    rng=random.Random(42)
    values=[math.exp(-r*t)*max(s*math.exp((r-sigma**2/2)*t+sigma*math.sqrt(t)*rng.gauss(0,1))-k,0) for _ in range(n)]
    d1=(math.log(s/k)+(r+sigma**2/2)*t)/(sigma*math.sqrt(t))
    d2=d1-sigma*math.sqrt(t)
    cdf=lambda x: (1+math.erf(x/math.sqrt(2)))/2
    exact=s*cdf(d1)-k*math.exp(-r*t)*cdf(d2)
    return statistics.mean(values),statistics.stdev(values)/math.sqrt(n),exact
if __name__=='__main__':
    mc,se,exact=price()
    print(f'MC={mc:.4f}; SE={se:.4f}; Black-Scholes={exact:.4f}')
    assert abs(mc-exact)<5*se
