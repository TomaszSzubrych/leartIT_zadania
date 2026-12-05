import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

rng=np.random.default_rng(42); dates=pd.date_range('2025-01-01',periods=100); prices=100+np.cumsum(rng.normal(size=100))
df=pd.DataFrame({'date':dates,'price':prices}); df['MA7']=df.price.rolling(7).mean(); df['MA21']=df.price.rolling(21).mean()
fig,ax=plt.subplots(figsize=(10,5)); ax.plot(df.date,df.price,label='Price'); ax.plot(df.date,df.MA7,label='MA7'); ax.plot(df.date,df.MA21,label='MA21')
ax.fill_between(df.date,df.MA7,df.MA21,alpha=.2,label='MA spread'); ax.set(title='Simulated stock price with moving averages',xlabel='Date',ylabel='Price'); ax.legend(); ax.grid(alpha=.2)
fig.autofmt_xdate(); plt.tight_layout(); plt.show()
