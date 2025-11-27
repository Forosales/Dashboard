import pandas as pd
from dash import Dash, html

df = pd.read_csv("tweets.csv")

app = Dash(__name__)
app.layout = html.Div([
    html.H2("Dashboard ejemplo"),
    html.P(f"Filas cargadas: {len(df)}")
])

server = app.server

if __name__ == "__main__":
    app.run()
