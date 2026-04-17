import dash
from dash import html, dcc
import dash_bootstrap_components as dbc

dash.register_page(__name__, path="/")

carousel_visualizations = dbc.Carousel(
    items=[     
                    {
                        "key": "1", 
                        "src": "./assets/about/umap.svg", 
                        "img_style": {"height": "35vh", "width": "100%", "objectFit": "contain"},
                       # "caption": "UMAP plot",
                    },
                    
                    #{
                    #    "key": "2", 
                    #    "src": "./assets/about/volcano.svg", 
                    #    "img_style": {"height": "35vh", "width": "100%", "objectFit": "contain"},
                    #  #  "caption": "volcano plot",
                    #},

                    #{   "key": "3", 
                    #    "src": "./assets/about/boxplot.svg", 
                    #    "img_style": {"height": "35vh", "width": "100%", "objectFit": "contain"},
                    #    "caption": "box plot",
                    #},

                    {   "key": "4", 
                        "src": "./assets/about/heatmap.svg", 
                        "img_style": {"height": "35vh", "width": "100%", "objectFit": "contain"},
                        #"caption": "box plot",
                    },
                ],
        #controls=True,
        #indicators=True,
        interval=4000,
        #ride="carousel",
        style={"height": "35vh" },
        variant="dark"
)

carousel_visualizations_2 = html.Div([html.Img(src='./assets/about/umap.svg', style={'height': '30vh'})], style = {'textAlign':'center'})

carousel_furzeri = dbc.Carousel(
    items=[     
                    {
                        "key": "1", 
                        "src": "./assets/about/young_male.png", 
                        "img_style": {"height": "40vh", "width": "100%", "objectFit": "contain"},
                        # "caption": "Male and female of turquoise killifish [Sci Rep 8, 4774 (2018)]",
                        # https://www.nature.com/articles/s41598-018-22878-6
                    },
                    {   "key": "2", 
                        "src": "./assets/about/young_female.png", 
                        "img_style": {"height": "40vh", "width": "100%", "objectFit": "contain"},
                        # "caption": "Young and old male turquoise killifish",
                        # https://davidson.weizmann.ac.il/en/online/sciencenews/genetic-shortcut-longevity 
                    },

                    {   "key": "3", 
                        "src": "./assets/about/old_male.png", 
                        "img_style": {"height": "40vh", "width": "100%", "objectFit": "contain"},
                        #"caption": "ephemeral pond",
                        # https://elifesciences.org/articles/41548 
                        
                    },

                    {   "key": "3", 
                        "src": "./assets/about/old_female.png", 
                        "img_style": {"height": "40vh", "width": "100%", "objectFit": "contain"},
                        
                    },
                    
                    {   "key": "4", 
                        "src": "./assets/about/diapause.png", 
                        "img_style": {"height": "40vh", "width": "100%", "objectFit": "contain"},
                        
                    }
                ],
        controls=True,
        indicators=True,
        interval=4000,
        #ride="carousel",
        style={"height": "40vh" },
        variant="dark"
)

carousel_kill = html.Div([html.Img(src='./assets/about/pps_variety.png', style={'height': '30vh'})], style = {'textAlign':'center'})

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
            "color":"#0F63FD",
        }),

        html.Span("Version 1.0 (April 5, 2026)", style={"color":"#0F63FD", 'marginTop': '7px', 'fontSize':'0.9em'}),
    ]
)

about = html.Div(
    [   html.Br(),
        html.H4(
            "Welcome"
        , style={'color':'#0F63FD'}),
        html.P(
            "Killiverse is an interactive multiome browser for killifish. Currently, it hosts 7 single-cell/nucleus RNA-seq datasets, 31 bulk RNA-seq datasets, and 3 proteomics datasets with plans to add more in the near future. It provides interactive visualizations such as volcano plots, UMAPs, box plots, bar graphs, and heatmaps to aid data exploration."
        ,style={"textAlign": "justify"}),
        dbc.Button("Explore", color="primary", size="md", className="me-2", href="datasets"),
    ],
)

killifish_desc = html.Div([            
        html.H4("Why study killifish?", style={'color':'#0F63FD'}),            
        html.P(["Killifish, comprising ", html.Strong("over 1,200 species"), ", are small teleost fish (bony fish) in the Order Cyprinodontiformes. They are remarkably resilient and thrive in a variety of environments. Some of the species that inhabit ephemeral ponds have evolved ", html.Strong("short lifespans"), ", with embryos capable of surviving dry seasons by entering a state of suspended animation known as ", html.Strong("diapause"), ". Killifish also exhibit impressive regenerative capabilities, such as ", html.Strong("fin repair"), ". These traits make them a valuable model for diverse areas of biological research."])         
    ],
)
                      
furzeri_desc =  html.Div([
                    html.H4("What makes African turquoise killifish so special?", style={'color':'#0F63FD'}),
                    html.P(["The African turquoise killifish ", html.I("Nothobranchius furzeri"), " stands out for having the ", html.Strong("shortest known lifespan"), " of any vertebrate in captivity—around six months. Despite its rapid aging, it mirrors many hallmarks of human aging, including neurodegeneration and cognitive decline. Remarkably, its embryos can remain in diapause for extended periods, even years, without compromising their future development—offering a unique window into aging, regeneration, and developmental biology."])
                ],               
)  

carousel_vis = html.Div([
                carousel_visualizations
            ], style = {'textAlign':'center'})

carousel_kill = html.Div([
                carousel_kill
            ], style = {'textAlign':'center'})

carousel_fur = html.Div([
                carousel_furzeri
            ], style = {'textAlign':'center'})



layout = html.Div(

    children=[    
        html.Div([

         dbc.Col([
            dbc.Row([dbc.Col(about), dbc.Col(carousel_vis)]),
            html.Hr(style={"height": "1px", "border-width": "0", "background-color": "#0F63FD"}),
            dbc.Row([dbc.Col(killifish_desc), dbc.Col(carousel_kill)]), 
            html.Hr(style={"height": "1px", "border-width": "0", "background-color": "#0F63FD"}),
            dbc.Row([dbc.Col(furzeri_desc), dbc.Col(carousel_fur)]),
            html.Hr(style={"height": "1px", "border-width": "0", "background-color": "#0F63FD"}),
            html.Div([
                html.H4(
                  "Reference"
                , style={'color':'#0F63FD'}),
                html.P([
                  "Research benefiting from this website should please cite:" 
                ])
            ]),   
            html.Hr(style={"height": "1px", "border-width": "0", "background-color": "#0F63FD"}),
            html.Div([
                dcc.Markdown(
                    '''
                    ###### © [Param Singh Lab](https://www.singhlabucsf.org/) @ University of California, San Francisco 
                    '''       
                )
            ], style = {'textAlign':'center'})

            ],md=8, className="mx-auto", style={ 
                        #"border": "1px solid #ddd",
                        #"borderRadius": "8px",
                        "padding": "12px",
                        #"borderLeft": "0.5px solid #0F63FD",
                        #"borderRight": "0.5px solid #0F63FD",
                        #"boxShadow": "0 2px 6px rgba(0,0,0,0.1)"
                        #"boxShadow": "0 1px 3px #0F63FD"
                        
                    })
        ], style = {'textAlign':'justify'})
    ],
   )