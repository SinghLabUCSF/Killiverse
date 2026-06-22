import dash
from dash import html, dcc
import dash_bootstrap_components as dbc

dash.register_page(__name__, path="/")

carousel_furzeri = html.Div([
    dbc.Carousel(
        items=[     
                    {   
                        "key": "1", 
                        "src": "./assets/about/two_nfurzeri.jpg", 
                        "img_style": {"height": "30vh", "width": "90%", "objectFit": "contain"},
                    },
                    {   "key": "2", 
                        "src": "./assets/about/guentheri_furzeri.jpg", 
                        "img_style": {"height": "30vh", "width": "90%", "objectFit": "contain"},
                    },

                    {   "key": "3", 
                        "src": "./assets/about/GZukt.jpg", 
                        "img_style": {"height": "30vh", "width": "90%", "objectFit": "contain"},
                    },

                    {   "key": "4", 
                        "src": "./assets/about/dq6XA.jpg", 
                        "img_style": {"height": "30vh", "width": "90%", "objectFit": "contain"},
                    },
                    
                    {   "key": "5", 
                        "src": "./assets/about/IMG_0078.jpg", 
                        "img_style": {"height": "30vh", "width": "90%", "objectFit": "contain"},  
                    }
                ],
        controls=False,
        indicators=True,
        interval=4000,
        ride="carousel-fade",
        variant="light"
    )], 
style = {'textAlign':'center'})

datasets_icons = html.Div([html.Img(src='./assets/about/linear_icons_2.svg', style={'height': '18vh', 'width': '90%', 'objectFit': 'contain'})], style = {'textAlign':'center'})

vis = html.Div([
                dbc.Row([
                        dbc.Col(html.Img(src="./assets/about/umap.svg", style={"height": "30vh", "width": "90%", "objectFit": "contain"})), 
                        dbc.Col(html.Img(src="./assets/about/diapause_volcano_plot.svg", style={"height": "30vh", "width": "90%", "objectFit": "contain"}))
                ]), 
                dbc.Row([
                        dbc.Col(html.Img(src='./assets/about/ezh1_brain_male_linegraph.svg', style={"height": "30vh", "width": "90%", "objectFit": "contain"})), 
                        dbc.Col(html.Img(src='./assets/about/heatmap.svg', style={"height": "30vh", "width": "100%", "objectFit": "contain"}))
                ])
        ], style = {'textAlign':'center'})

# Not using 
logo = html.Div(
    style={"display": "flex", "alignItems": "center"},
    children=[
        html.Img(src="./assets/other/verse3.svg",
                 style={"height": "6vh", "marginLeft":"5px", 'marginTop':'5px', 'marginBottom':'5px'}),

        html.Div(style={
            "borderLeft": "0.5px dotted #0F63FD",
            "height": "4vh",
            "marginRight": "10px",
            "marginLeft": "10px",
            "color":"#0F63FD"
            }),

        html.Span("Version 1.0 (April 5, 2026)", style={"color":"#0F63FD", 'marginTop': '7px', 'fontSize':'0.9em'}),
    ]
)

about = html.Div([   
        html.H4(
            "Multiome Atlas for Killifish"
        , style={'color':'#0F63FD'}),
        html.P(
            "Killiverse is an interactive discovery platform that that brings together multi-omics datasets for diverse killifish species. Killifish, comprising over 1,200 species, are remarkably resilient animals and can thrive in a variety of extreme environments. Some killifish species have extremely short lifespans, and their embryos can enter a state of suspended animation known as diapause. Despite their compressed lifespan, they mirror several hallmarks of human aging. These traits make killifish a valuable model for biological research.", style={"textAlign": "justify"}
        ),
    ],
)

datasets = html.Div([   
        html.H4("Datasets", style={'color':'#0F63FD'}),
        html.Hr(style={"height": "2px", "border-width": "0", "background-color": "#0F63FD"}),
        html.P(
            "Killiverse hosts a growing collection of multi-modal omics datasets including single-cell and single-nucleus RNA-sequencing, bulk RNA-sequencing, proteomics, and lipidomics. New datasets and species are continuously integrated to expand the breadth and depth of the resource."
            , style={"textAlign": "justify"}
        ),
    ])

visualizations = html.Div(
   [   
        html.H4("Visualizations", style={'color':'#0F63FD'}),
        html.Hr(style={"height": "2px", "border-width": "0", "background-color": "#0F63FD"}),
        html.P(
            "Killiverse provides tailored study specific and interactive visualizations including volcano plots, bubble plots, UMAPs, and heatmaps etc. All the processed data can be explored and downloaded through interactive tables"
        ,style={"textAlign": "justify"}),
    ],
)

publication = html.Div(
   [   
        html.H4("Publication", style={'color':'#0F63FD'}),
        html.Hr(style={"height": "2px", "border-width": "0", "background-color": "#0F63FD"}),
        html.P([
            "If you use killiverse for your research, please cite:" , html.Br(),
            html.B("Killiverse: an interactive multi-omics web resource for killifish"), html.Br(),
            "Abhinav Mittal, Param Priya Singh", html.Br(),
            "bioRxiv 2026.06.16.731504; ",
            html.A("https://doi.org/10.64898/2026.06.16.731504", href='https://doi.org/10.64898/2026.06.16.731504' ,target='_blank')
            ]
        ,style={"textAlign": "justify"}),
    ],
)

layout =  html.Div([
                    #dbc.Row([dbc.Col(md=12)], style={'height': '1vh', 'background': 'linear-gradient(to right, #0847BF, #062049)'}),  
                    dbc.Row(
                        [   
                            dbc.Col([], md=2),
                            dbc.Col([
                                dbc.Row(style={},className="mt-0 mt-md-5"),
                                dbc.Row(
                                    html.Div(
                                     [html.A('Killiverse', style={'color': 'white', 'fontSize': '5vh','fontWeight': 'bold'})], 
                                     style={
                                         'marginTop':'5vh',
                                         }
                                     ), 
                                     )
                                    ], md=3, 
                                    className="changing-align"
                                    ),
                            dbc.Col(
                                    [
                                    dbc.Row(
                                    html.Div([html.Img(src='./assets/about/Untitled_Artwork.png', style={'height': '30vh', 'width': '100%', 'objectFit': 'contain'})], 
                                     ))], md=5, 
                                     className="changing-align"
                                     ),
                            dbc.Col([], md=1)                     
                        ], 
                        style={
                            'background': 'linear-gradient(to right, #0847BF, #062049)', 
                            'className':'responsive-height',
                            }
                    ),
                    #dbc.Row([dbc.Col(md=12)], style={'height': '1vh', 'background': 'linear-gradient(to right, #0847BF, #062049)'}),
          
                    dbc.Row([
                        dbc.Col([], md=2),
                        dbc.Col([
                            html.Br(),
                            about,
                            carousel_furzeri, 
            
                            #html.Br(),
                            datasets,
                            datasets_icons, 
                        
                            html.Br(),
                            visualizations,
                            vis, 

                            publication
                        ], 
                        md=8, style={'textAlign':'justify'}),
                    ], 
                    ),
                    
                    dbc.Row([
                        dbc.Col([
                                html.P([
                                    html.A("Killiverse.org", href="https://Killiverse.org", style={'color': 'white'}), 
                                    " © 2026 by ", 
                                    html.A("Param Priya Singh", href="https://profiles.ucsf.edu/param.singh", style={'color': 'white'}),                                                                                                                                                                                                                          
                                    " is licensed under Creative Commons Attribution 4.0 International." ,
                                ], style={'backgroundColor': '#0847BF','marginTop': '1vh', 'marginBottom': '1vh'})
                        ], md=12, style={'color': 'white','textAlign': 'center'}),   
                    ], style={'backgroundColor': '#0847BF'}),  
        ],                  
            #style={'flex-wrap':'wrap'}
        ) 
    