import dash
from dash import html, dcc
from django_plotly_dash import DjangoDash

# Create DjangoDash app
app = DjangoDash('MyDashApp')  # unique name

app.layout = html.Div([
    html.H1("Hello Dash in Django!"),
    dcc.Graph(
        figure={
            'data': [{'x': [1, 2, 3], 'y': [4, 1, 2], 'type': 'bar', 'name': 'SF'}],
            'layout': {'title': 'Demo Graph'}
        }
    )
])