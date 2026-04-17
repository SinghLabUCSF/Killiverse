import dash
from dash import Dash, html, dcc, Input, Output, callback, State
import dash_bootstrap_components as dbc
import plotly.express as px
from flask_compress import Compress
import shared

app = Dash(__name__, use_pages=True, external_stylesheets=[dbc.themes.BOOTSTRAP])

server = app.server  # Get the underlying Flask server
Compress(server)  # Enable Gzip compression

navx = html.Div(
    style={"display": "flex", "alignItems": "center"},
    children=[
        html.Img(src="./assets/other/verse3.svg",
                 style={"height": "6vh", "marginLeft":"5px", 'marginTop':'5px', 'marginBottom':'5px'}),

        html.Div(style={
            "borderLeft": "0.5px dotted #0F63FD",
            "height": "4vh",
            "marginRight": "10px",
            "marginLeft": "10px",
            "color":"#0F63FD",
        }),

        html.Span("Version 1.0 (April 5, 2026)", style={"color":"#0F63FD", 'marginTop': '7px', 'fontSize':'0.9em'}),
    ]
)

navbar = dbc.Nav(
    [   
       # dbc.NavItem([html.Img(src='./assets/other/verse3.svg', style={'height': '4vh'})], style = {'textAlign':'center'}),
        dbc.NavItem(dbc.NavLink("About", href="/")),
        dbc.NavItem(dbc.NavLink("Datasets (killifish)", href="/datasets")),
        dbc.NavItem(dbc.NavLink("Datasets (human and mouse)", href="/datasets_others")),
        dbc.NavItem(dbc.NavLink("Gene information", href="/orthologs")),
        dbc.NavItem(dbc.NavLink("Contact", href="/contact")),
        dbc.NavItem(dbc.NavLink("Help", href="/help")),
    ],
    pills=True,  # Adds active tab styling
    className="bg-light text-dark"
)

footer = html.Footer(
            "© Param Singh Lab @ University of California, San Francisco",
            className="bg-secondary text-white text-center py-3",
            style={
                'position': 'fixed',
                'left': '0',
                'bottom': '0',
                'width': '100%',
                'height': '50px',  # Adjust height if needed
                'zIndex': '1000',  # Ensure it stays on top
            }
        )

app.layout = html.Div([
    html.Div([navx]),             
    html.Div([navbar]),
    dcc.Loading(
        id="loading-landing",
        type="circle",
        style={"position": "fixed", "top": "50%", "left": "50%", "transform": "translate(-50%, -50%)"},
        children=[  
            html.Div(id="page-content", children=dash.page_container, style={'padding-left': '1.5em', 'padding-right': '1.5em'})
        ]
    ),
])

if __name__ == '__main__':
    app.run(debug=True)
    # For deployment on Google Cloud Run
    # app.run(debug=False, host="0.0.0.0", port=8080)