import numpy as np

y=np.array([1,0,1,1,0]); probability_a=np.array([.9,.2,.8,.7,.3]); probability_b=np.array([.6,.4,.55,.65,.45])
def log_loss(y,p):
    p=np.clip(p,1e-15,1-1e-15); return -np.mean(y*np.log(p)+(1-y)*np.log(1-p))
loss_a,loss_b=log_loss(y,probability_a),log_loss(y,probability_b)
print(f'Model A Log Loss={loss_a:.4f}; Model B={loss_b:.4f}')
print('Better model:', 'A' if loss_a<loss_b else 'B','(lower loss is preferable).')
