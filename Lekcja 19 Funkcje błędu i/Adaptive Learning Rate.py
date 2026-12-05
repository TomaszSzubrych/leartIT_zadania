import matplotlib.pyplot as plt

def objective(x): return (x-3)**2
def run(adaptive):
    x=10.; rate=.1; losses=[]
    for step in range(1000):
        x-=rate*2*(x-3)
        if adaptive and (step+1)%100==0: rate*=.9
        losses.append(objective(x))
    return x,losses
for adaptive,name in [(False,'fixed'),(True,'adaptive')]:
    x,losses=run(adaptive); print(name,'final x',x,'loss',losses[-1]); plt.plot(losses,label=name)
plt.yscale('log'); plt.xlabel('Iteration'); plt.ylabel('Loss'); plt.legend(); plt.title('Fixed vs decaying learning rate'); plt.show()
