import plotly.express as px

data=px.data.gapminder(); countries=['China','India','United States','Indonesia','Brazil','Pakistan','Nigeria','Bangladesh','Russia','Japan']
subset=data[data.country.isin(countries)].copy()
fig=px.scatter(subset,x='gdpPercap',y='lifeExp',animation_frame='year',animation_group='country',size='pop',color='continent',hover_name='country',log_x=True,size_max=45,range_y=[20,90],range_x=[100,100000],title='GDP and life expectancy over time')
for country in countries:
    path=subset[subset.country==country].sort_values('year')
    fig.add_scatter(x=path.gdpPercap,y=path.lifeExp,mode='lines+text',text=path.country,textposition='top center',name=country,showlegend=False)
fig.show()
