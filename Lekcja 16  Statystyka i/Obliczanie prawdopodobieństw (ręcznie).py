import math

def normal_cdf(x,mu,sigma):
    if sigma<=0: raise ValueError('sigma must be positive')
    return .5*(1+math.erf((x-mu)/(sigma*math.sqrt(2))))

p_low=normal_cdf(85,100,15); p_high=1-normal_cdf(120,100,15)
p_middle=normal_cdf(110,100,15)-normal_cdf(90,100,15)
print(f'P(X<=85)={p_low:.4f}; P(X>=120)={p_high:.4f}; P(90<=X<=110)={p_middle:.4f}')
print('The first and second are one-tail probabilities; the last is a central interval.')
