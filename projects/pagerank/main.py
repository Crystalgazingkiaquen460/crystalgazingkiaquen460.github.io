def rank(edges, n, damping=.85, tol=1e-10):
    out=[[] for _ in range(n)]
    for a,b in edges: out[a].append(b)
    r=[1/n]*n
    for k in range(10000):
        s=[(1-damping)/n+damping*sum(r[i] for i in range(n) if not out[i])/n]*n
        for i in range(n):
            for j in out[i]: s[j]+=damping*r[i]/len(out[i])
        if sum(abs(a-b) for a,b in zip(r,s))<tol: return s
        r=s
    raise RuntimeError('No convergence')
if __name__=='__main__':
    r=rank([(0,1),(1,2),(2,0),(2,1)],4)
    assert abs(sum(r)-1)<1e-8
    print(r)
