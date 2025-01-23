import dash
from dash import html
import dash_bootstrap_components as dbc

dash.register_page(__name__, path='/')

card_content = [
    dbc.CardHeader("Bulk RNA-seq"),
    dbc.CardBody(
        [
            html.H5("Bulk RNA seq from Hu et al.", className="card-title"),
            html.P(
                "Diapause, Non-Diapause etc",
                className="card-text",
            ),
            dbc.Button("View plots", color="primary",href='bulk-rna-seq'),
        ]
    ),
]

row_1 = dbc.Row(
    [
        dbc.Col(dbc.Card(card_content, color="primary", outline=True)),
    ],
    className="mb-4",
)

layout = html.Div([
    html.H2(["List of studies in form of cards"]),
    row_1
])