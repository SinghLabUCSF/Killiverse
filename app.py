
import dash
from dash import Dash, html, dcc, Input, Output, callback, State
import dash_bootstrap_components as dbc
import plotly.express as px

app = Dash(__name__, use_pages=True, external_stylesheets=[dbc.themes.BOOTSTRAP])

# Define the navigation bar using dbc.Nav
navbar = dbc.Nav(
    [
        dbc.Row(
            [
                dbc.Col(html.Img(src="assets/killifish_stowers.png", height="40px")),
                dbc.Col(dbc.NavbarBrand("Killiverse", className="ms-2")),
            ],
            align="center",
            className="g-0",
        ),
        dbc.NavItem(dbc.NavLink("Bulk RNAseq", href="/bulk-rna-seq")),
        dbc.NavItem(dbc.NavLink("About", href="/about")),
        dbc.NavItem(dbc.NavLink("Contact", href="/contact")),
    ],
    pills=True,  # Adds active tab styling
 #   style={'width':'100%'},
    className="bg-light text-dark p-2",
)

app.layout = html.Div([
    navbar,
   dash.page_container
])

if __name__ == '__main__':
    app.run(debug=True)