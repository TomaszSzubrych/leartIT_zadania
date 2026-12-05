import matplotlib.pyplot as plt

rates=[.001,.01,.1,.5,1.,1.5]
for rate in rates:
    x=5.; losses=[]
    for _ in range(30): losses.append(x*x); x-=rate*2*x
    print(f'eta={rate}: final x={x:.6g}, loss={x*x:.6g}'); plt.plot(range(30),losses,label=f'eta={rate}')
plt.yscale('symlog'); plt.xlabel('Iteration'); plt.ylabel('f(x)=x^2'); plt.title('Learning rate comparison'); plt.legend(); plt.grid(alpha=.2); plt.show()
print('For f=x^2, eta=.5 reaches the minimum in one update; eta=1 and 1.5 oscillate or diverge.')
