import numpy as np

def pagerank(adjacency, damping=0.85, tol=1e-12, max_iter=10000):
    """Rows represent outgoing edges; return scores and iteration count."""
    a = np.asarray(adjacency, dtype=float)
    if a.ndim != 2 or a.shape[0] != a.shape[1] or not len(a) or not np.isfinite(a).all() or (a < 0).any() or not 0 < damping < 1:
        raise ValueError('Invalid graph or damping')
    n = len(a); sums = a.sum(axis=1)
    p = np.divide(a, sums[:,None], out=np.full_like(a, 1/n), where=sums[:,None]!=0)
    x = np.full(n, 1/n)
    for i in range(1,max_iter+1):
        y = damping * (p.T @ x) + (1-damping)/n
        if np.linalg.norm(y-x,1) < tol: return y,i
        x = y
    raise RuntimeError('No convergence')

if __name__ == '__main__':
    print(pagerank([[0,1,1],[1,0,0],[0,0,0]]))

def stationary_direct(adjacency,damping=.85):
    """Independent dense linear-system reference for small graphs."""
    pagerank(adjacency,damping)
    a=np.asarray(adjacency,float); n=len(a); sums=a.sum(axis=1)
    p=np.divide(a,sums[:,None],out=np.full_like(a,1/n),where=sums[:,None]!=0)
    return np.linalg.solve(np.eye(n)-damping*p.T,np.full(n,(1-damping)/n))
