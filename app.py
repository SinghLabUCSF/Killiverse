
import dash
from dash import Dash, html, dcc, Input, Output, callback, State
import dash_bootstrap_components as dbc
import plotly.express as px

app = Dash(__name__, use_pages=True, external_stylesheets=[dbc.themes.BOOTSTRAP])

navbar = dbc.Nav(
    [
        html.A(
        dbc.Row(
            [
                dbc.Col(html.Img(src="assets/killifish_stowers.png", height="40px")),
         #       dbc.Col(dbc.NavbarBrand("Killiverse"), className="bg-light text-dark p-2")
            ],
            align="center",
            className="g-0",
        ),
        href="/"),
     #  dbc.NavItem(dbc.Col(html.Img(src="assets/killifish_stowers.png", height="40px"))),
        dbc.NavItem(dbc.NavLink("Datasets", href="/")),
        dbc.NavItem(dbc.NavLink("Contact", href="/contact")),
        dbc.NavItem(dbc.NavLink("Help", href="/help")),
    ],
    pills=True,  # Adds active tab styling
    className="bg-light text-dark p-2"
)

footer = html.Footer(
            "© Param Singh Lab @ UCSF",
            className="bg-dark text-white text-center py-3",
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
    html.Div([navbar]),
    html.Div([dash.page_container], style ={'padding-left':'1.5em','padding-right':'1.5em'}),
    html.Div([footer])
])

if __name__ == '__main__':
      app.run(debug=True)
    # For deployment on Google Cloud Run
    #  app.run(debug=False, host="0.0.0.0", port=8080)