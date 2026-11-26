import pandas as pd
import plotly.express as px
def create_interactive_visualizations():
    df = px.data.gapminder().query("year == 2007")
    fig = px.scatter(
        df, 
        x="gdpPercap", 
        y="lifeExp", 
        size="pop", 
        color="continent",
        hover_name="country", 
        log_x=True, 
        size_max=60,
        title="GDP vs Life Expectancy (2007 Interactive Chart)"
    )
    fig.show()
if __name__ == "__main__":
    create_interactive_visualizations()