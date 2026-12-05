import numpy as np
import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots

rng=np.random.default_rng(42); n=180; dates=pd.date_range('2025-01-01',periods=n); close=100*np.exp(np.cumsum(rng.normal(.0005,.015,n)))
previous=np.r_[close[0],close[:-1]]; open_=previous*(1+rng.normal(0,.004,n)); high=np.maximum(open_,close)*(1+rng.uniform(0,.012,n)); low=np.minimum(open_,close)*(1-rng.uniform(0,.012,n)); volume=rng.integers(100000,1000000,n)
delta=pd.Series(close).diff(); gain=delta.clip(lower=0).rolling(14).mean(); loss=-delta.clip(upper=0).rolling(14).mean(); rsi=100-100/(1+gain/loss); returns=pd.Series(close).pct_change()
fig=make_subplots(rows=4,cols=1,shared_xaxes=True,subplot_titles=('OHLC candles','Volume','RSI (14)','Daily returns'),vertical_spacing=.06)
fig.add_trace(go.Candlestick(x=dates,open=open_,high=high,low=low,close=close,name='OHLC'),row=1,col=1)
fig.add_trace(go.Bar(x=dates,y=volume,name='Volume'),row=2,col=1); fig.add_trace(go.Scatter(x=dates,y=rsi,name='RSI 14'),row=3,col=1)
fig.add_hline(y=70,line_dash='dash',row=3,col=1); fig.add_hline(y=30,line_dash='dash',row=3,col=1)
fig.add_trace(go.Histogram(x=returns.dropna(),name='Returns'),row=4,col=1); fig.update_layout(height=1000,title='Interactive OHLCV dashboard',xaxis_rangeslider_visible=False); fig.show()
