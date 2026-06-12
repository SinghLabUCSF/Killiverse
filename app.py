import dash
from dash import Dash, html, dcc, Input, Output, callback, State, page_registry
import dash_bootstrap_components as dbc
import plotly.express as px
from flask_compress import Compress
from flask import Response, send_from_directory
import datetime
import shared

app = Dash(__name__, use_pages=True, external_stylesheets=[dbc.themes.BOOTSTRAP])
server = app.server  # Get the underlying Flask server

# Generates sitemap.xml
@server.route("/sitemap.xml")
def generate_sitemap():

    base_url = "https://killiverse.org"

    xml = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
    ]

    for page in page_registry.values():
        path = page["path"]

        xml.append(f"""
        <url>
            <loc>{base_url}{path}</loc>
            <lastmod>{datetime.date.today()}</lastmod>
        </url>
        """)

    xml.append("</urlset>")

    return Response("\n".join(xml),
                    mimetype="application/xml")

@server.route("/robots.txt")
def robots():
    return send_from_directory("assets", "robots.txt")

Compress(server)  # Enable Gzip compression

navx = html.Div(
    style={"display": "flex", "alignItems": "left"},
    children=[
        html.A(
            html.Img(src="./assets/other/verse5.svg",
                    style={"height": "7vh", 'padding': '0.3vh'},             
                    ),
            href="/",
            ),
    ]
)
    
navbar = dbc.Nav(
    [   
        navx,
        dbc.NavItem(dbc.NavLink("About", href="/")),
        dbc.NavItem(dbc.NavLink("Datasets (killifish)", href="/datasets")),
        dbc.NavItem(dbc.NavLink("Datasets (human and mouse)", href="/datasets_others")),
        dbc.NavItem(dbc.NavLink("Gene Information", href="/orthologs")),
        dbc.NavItem(dbc.NavLink("Contact", href="/contact")),
        dbc.NavItem(dbc.NavLink("Help", href="/help"))
    ],
    pills=True,
    className="bg-lighter text-dark",
    style={'alignItems': 'center'},
)

app.layout = html.Div([             
    #html.Div(navbar),
    dbc.Row([dbc.Col(md=12)], style={'height': '0.12vh'}, className="bg-light"),  
    navbar,
    dbc.Row([dbc.Col(md=12)], style={'height': '0.12vh'}, className="bg-light"),  
    dcc.Loading(
        id="loading-landing",
        type="circle",
        style={"position": "fixed", "top": "50%", "left": "50%", "transform": "translate(-50%, -50%)"},
        children=[  
            html.Div(id="page-content", 
                     children=dash.page_container, 
                    )
        ]
    ),
])

if __name__ == '__main__':
    app.run(debug=True)
    # For deployment on Google Cloud Run
    # app.run(debug=False, host="0.0.0.0", port=8080)