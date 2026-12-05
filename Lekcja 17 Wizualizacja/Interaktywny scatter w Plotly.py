import plotly.express as px

try: data=px.data.gapminder()
except Exception as exc: raise SystemExit(f'Plotly Gapminder data unavailable: {exc}')
data=data[data.year==2007]
fig=px.scatter(data,x='gdpPercap',y='lifeExp',size='pop',color='continent',hover_name='country',log_x=True,size_max=55,title='Gapminder 2007: GDP and life expectancy')
fig.update_layout(xaxis_title='GDP per capita (log scale)',yaxis_title='Life expectancy'); fig.show()
