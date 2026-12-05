from pathlib import Path
import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots

csv=next(Path(__file__).resolve().parents[1].glob('SQL - Zapytania i */titanic.csv'),None)
if csv is None: raise FileNotFoundError('Titanic CSV not found in the SQL lesson folder.')
df=pd.read_csv(csv).dropna(subset=['Age','Survived','Pclass'])
features=[c for c in ['Fare','SibSp','Parch','Pclass'] if c in df]; selected=features[0]
fig=make_subplots(rows=2,cols=2,subplot_titles=('Selected feature','Age by survival','Survival by class','Age distribution'))
fig.add_trace(go.Histogram(x=df[selected],name='Selected feature'),row=1,col=1)
for value in [0,1]: fig.add_trace(go.Box(x=df.loc[df.Survived==value,'Age'],name=f'Survived={value}'),row=1,col=2)
rates=df.groupby('Pclass').Survived.mean()
fig.add_trace(go.Bar(x=rates.index.astype(str),y=rates.values,name='Survival rate'),row=2,col=1)
for value in [0,1]: fig.add_trace(go.Histogram(x=df.loc[df.Survived==value,'Age'],name=f'Age; survived={value}',opacity=.6),row=2,col=2)
buttons=[dict(label=feature,method='restyle',args=[{'x':[df[feature].to_list()]},[0]]) for feature in features]
fig.update_layout(barmode='overlay',height=750,title='Titanic interactive dashboard',updatemenus=[dict(buttons=buttons,direction='down',x=0,y=1.16,showactive=True)],annotations=list(fig.layout.annotations)+[dict(text=f"Rows: {len(df)} | survival rate: {df.Survived.mean():.1%}",xref='paper',yref='paper',x=1,y=1.15,showarrow=False)])
# Slider steps show consecutive 20-year age windows starting every 10 years.
steps=[]
for lower in range(0,61,10):
    upper=lower+20; subset=df[df.Age.between(lower,upper,inclusive='left')]; class_rates=subset.groupby('Pclass').Survived.mean()
    traces=[go.Histogram(x=subset[features[0]],name='Selected feature'),go.Box(x=subset.loc[subset.Survived==0,'Age'],name='Survived=0'),go.Box(x=subset.loc[subset.Survived==1,'Age'],name='Survived=1'),go.Bar(x=class_rates.index.astype(str),y=class_rates.values,name='Survival rate'),go.Histogram(x=subset.loc[subset.Survived==0,'Age'],name='Age; survived=0',opacity=.6),go.Histogram(x=subset.loc[subset.Survived==1,'Age'],name='Age; survived=1',opacity=.6)]
    steps.append(dict(method='update',label=f'{lower}-{upper}',args=[{'x':[trace.x for trace in traces],'y':[trace.y for trace in traces],'name':[trace.name for trace in traces]}, {'title':f'Titanic dashboard; age {lower}-{upper}; n={len(subset)}'}]))
fig.update_layout(sliders=[dict(active=0,currentvalue={'prefix':'Age range: '},steps=steps)])
output=Path(__file__).with_name('titanic_dashboard.html')
fig.write_html(output,include_plotlyjs='cdn'); print('Dashboard exported to',output); print('KPIs: passengers',len(df),'survival rate',f'{df.Survived.mean():.1%}')
fig.show()
