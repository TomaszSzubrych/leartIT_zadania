import plotly.express as px

data=px.data.gapminder().query('year == 2007')
fig=px.sunburst(data,path=['continent','country'],values='pop',color='lifeExp',color_continuous_scale='Viridis',hover_data={'gdpPercap':':,.0f','lifeExp':':.1f'},title='Gapminder 2007 population by continent and country')
fig.update_traces(hovertemplate='Continent/country: %{label}<br>Population: %{value:,}<br>Life expectancy: %{color:.1f}<br>GDP per capita: %{customdata[0]:,.0f}<extra></extra>'); fig.show()
