import dash
from dash import html, dcc
import dash_bootstrap_components as dbc

dash.register_page(__name__, path="/")

# Landing page

carousel = dbc.Carousel(
    items=[
        {
            "key": "1",
            "src": "/assets/other/open-clipart.svg",
            "header": "With header ",
            "caption": "and caption",
            "img_style":{"height": "27vh"}, 
        },
        {
            "key": "2",
            "src": "/assets/other/penrose-tiling.svg",
            "header": "With header only",
            "caption": "",
            "img_style":{"height": "27vh"}, 
        },
        {
            "key": "3",
            "src": "/assets/other/utensils.svg",
            "header": "",
            "caption": "This slide has a caption only",
            "img_style":{"height": "27vh"}, 
        },
    ],
    #className="carousel-fade",
    variant="dark",
)

jumbotron = html.Div(
    dbc.Container(
        [
            html.H1("Welcome to Killiverse!", className="display-3"),
            html.P(
                "Use Containers to create a jumbotron to call attention to "
                "featured content or information.",
                className="lead",
            ),
            html.Hr(className="my-2"),
            html.P(
                "Use utility classes for typography and spacing to suit the "
                "larger container."
            ),
            html.P(dbc.Button("Learn more", color="primary"), className="lead"),
        ],
        fluid=True,
        className="py-3",
    ),
    className="p-3 text-white bg-dark border-primary rounded-3 shadow-sm",
)

layout = html.Div(
    children=[
        html.Div(
            html.Br()
        ),
        #html.Div(
        #    carousel,
        #    className="shadow-sm p-3 mb-5 bg-white rounded"
        #),
        jumbotron
    ]
)