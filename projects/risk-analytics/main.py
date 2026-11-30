import random, math

def risk(returns, confidence=.95):
    losses=sorted(-x for x in returns)
    tail=losses[-max(1,math.ceil((1-confidence)*len(losses)-1e-12)):]
    return tail[0],sum(tail)/len(tail)
if __name__=='__main__':
    rng=random.Random(42)
    returns=[rng.gauss(0,.02) for _ in range(1000)]
    var,es=risk(returns)
    assert es>=var
    print(f'Historical VaR: {var:.2%}; ES: {es:.2%} (synthetic data)')
