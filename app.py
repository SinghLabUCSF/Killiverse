
import dash
from dash import Dash, html, dcc, Input, Output, callback, State
import dash_bootstrap_components as dbc
import plotly.express as px
from flask_compress import Compress
import shared

app = Dash(__name__, use_pages=True, external_stylesheets=[dbc.themes.BOOTSTRAP])

server = app.server  # Get the underlying Flask server
Compress(server)  # Enable Gzip compression

navbar = dbc.Nav(
    [
      #  html.A(
      #  dbc.Row(
      #      [
      #          dbc.Col(html.Img(src="assets/other/verse5.svg", height="40px")),
      #      ],
      #      align="center",
      #      className="g-0",
      #  ),
      #  href="/"),
        # First argument provides tab title. Eg. "Datasets" for "/datasets"
        dbc.NavItem(dbc.NavLink("About", href="/")),
        dbc.NavItem(dbc.NavLink("Datasets", href="/datasets")),
        dbc.NavItem(dbc.NavLink("Contact", href="/contact")),
        dbc.NavItem(dbc.NavLink("Help", href="/help")),
    ],
    pills=True,  # Adds active tab styling
    className="bg-light text-dark p-2"
)

footer = html.Footer(
            "© Param Singh Lab @ University of California, San Francisco",
            className="bg-secondary text-white text-center py-3",
            style={
         #       "backgroundColor": "#ed1c24",
                'position': 'fixed',
                'left': '0',
                'bottom': '0',
                'width': '100%',
                'height': '50px',  # Adjust height if needed
                'zIndex': '1000',  # Ensure it stays on top
            }
        )

app.layout = html.Div([ 
    html.Div([navbar]),
    dcc.Loading(
        id="loading-landing",
        type="circle",
        style={"position": "fixed", "top": "50%", "left": "50%", "transform": "translate(-50%, -50%)"},
        children=[  
            html.Div(id="page-content", children=dash.page_container, style={'padding-left': '1.5em', 'padding-right': '1.5em'})
        ]
    ),
  #  html.Div([footer])
])

if __name__ == '__main__':
    app.run(debug=True)
    # For deployment on Google Cloud Run
    # app.run(debug=False, host="0.0.0.0", port=8080)