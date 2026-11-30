import numpy as np
from scipy.optimize import minimize

def minimum_variance(cov):
    c=np.asarray(cov,dtype=float)
    if c.ndim!=2 or not len(c) or c.shape[0]!=c.shape[1] or not np.isfinite(c).all() or not np.allclose(c,c.T) or np.linalg.eigvalsh(c).min() < -1e-10: raise ValueError('Covariance must be symmetric positive semidefinite')
    n=len(c)
    result=minimize(lambda w: w@c@w,np.ones(n)/n,jac=lambda w:2*c@w,bounds=[(0,1)]*n,constraints=[{'type':'eq','fun':lambda w:w.sum()-1,'jac':lambda w:np.ones(n)}],method='SLSQP',options={'ftol':1e-12})
    if not result.success: raise RuntimeError(result.message)
    return result.x,float(result.fun)

if __name__=='__main__': print(minimum_variance([[.04,.01],[.01,.09]]))
