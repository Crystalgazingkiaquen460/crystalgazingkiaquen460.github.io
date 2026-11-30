# Synthetic annual covariance; exhaustive two-asset grid.
def optimise(cov, steps=1000):
    def variance(w):
        return w*w*cov[0][0]+2*w*(1-w)*cov[0][1]+(1-w)**2*cov[1][1]
    w=min((i/steps for i in range(steps+1)),key=variance)
    return w,1-w,variance(w)
if __name__=='__main__':
    result=optimise([[.04,.01],[.01,.09]])
    assert abs(sum(result[:2])-1)<1e-9
    print('Weights and variance:',result)
