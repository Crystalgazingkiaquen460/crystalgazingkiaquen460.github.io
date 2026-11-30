import numpy as np
from scipy.linalg import solve_banded

def price_call(s,k,t,r,sigma,space_steps=200,time_steps=200,s_max=None):
    s_max=4*k if s_max is None else s_max
    if min(s,k,t,sigma)<=0 or not 0<s<s_max or s_max<=k or space_steps<3 or time_steps<1: raise ValueError('Invalid grid or contract')
    grid=np.linspace(0,s_max,space_steps+1); dt=t/time_steps
    j=np.arange(1,space_steps,dtype=float)
    a=.5*(sigma**2*j*j-r*j); b=-sigma**2*j*j-r; c=.5*(sigma**2*j*j+r*j)
    ab=np.zeros((3,len(j))); ab[0,1:]=-dt*c[:-1]; ab[1]=1-dt*b; ab[2,:-1]=-dt*a[1:]
    v=np.maximum(grid-k,0)
    for step in range(1,time_steps+1):
        upper=s_max-k*np.exp(-r*step*dt)
        rhs=v[1:-1].copy(); rhs[-1]+=dt*c[-1]*upper
        v[1:-1]=solve_banded((1,1),ab,rhs); v[-1]=upper
    return float(np.interp(s,grid,v))

if __name__=='__main__':
    for n in (50,100,200,400): print(n,price_call(100,100,1,.05,.2,n,n))
