import dash
from dash import html, dcc
import dash_bootstrap_components as dbc

dash.register_page(__name__, path="/")

# In contrast, closely related species living in large rivers and lakes tend to have longer lifespans and lack the ability to undergo diapause. 
# ##### Mittal, A. & Singh, P. P. (2025). **Killiverse: A Transcriptomic Browser for Killifish**. _Journal of Killifish Biology_.

# Landing page
carousel_visualizations = dbc.Carousel(
    items=[     
                    {
                        "key": "1", 
                        "src": "./assets/about/umap.svg", 
                        "img_style": {"height": "35vh", "width": "100%", "objectFit": "contain"},
                       # "caption": "UMAP plot",
                    },
                    
                    {
                        "key": "2", 
                        "src": "./assets/about/volcano.svg", 
                        "img_style": {"height": "35vh", "width": "100%", "objectFit": "contain"},
                      #  "caption": "volcano plot",
                    },

                    {   "key": "3", 
                        "src": "./assets/about/boxplot.svg", 
                        "img_style": {"height": "35vh", "width": "100%", "objectFit": "contain"},
                       # "caption": "box plot",
                    },

                    {   "key": "4", 
                        "src": "./assets/about/heatmap.svg", 
                        "img_style": {"height": "35vh", "width": "100%", "objectFit": "contain"},
                       # "caption": "box plot",
                    },
                ],
        controls=True,
        indicators=True,
        interval=4000,
        #ride="carousel",
        style={"height": "35vh" },
        variant="dark"
)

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

carousel_killifsh = dbc.Carousel(
    items=[     
                    {
                        "key": "1", 
                        "src": "./assets/about/pps_variety.png", 
                        "img_style": {"height": "30vh", "width": "100%", "objectFit": "contain"},
                    },

                    {   "key": "4", 
                        "src": "./assets/about/pps_1.png", 
                        "img_style": {"height": "30vh", "width": "100%", "objectFit": "contain"},
                        #"caption": "Young and old male turquoise killifish | https://elifesciences.org/articles/41548 ",
                        # https://davidson.weizmann.ac.il/en/online/sciencenews/genetic-shortcut-longevity 
                        
                    }
                ],
        controls=True,
        indicators=True,
        interval=4000,
        #ride="carousel",
        style={"height": "35vh" },
        variant="dark"
)

about = html.Div([
                dcc.Markdown(
                    ''' 
                     ## About 
           
                    ###### Killiverse is a transcriptomic browser designed for exploring gene expression data in killifish. It includes both single-cell and bulk RNA-seq datasets and provides interactive visualizations such as volcano plots, UMAPs, box plots, bar graphs, and heatmaps to aid in data interpretation. Currently, it hosts one single-cell RNA-seq dataset and six bulk RNA-seq datasets with plans to add another 20 datasets in the near future.

                    '''),
                    dbc.Button("Explore", color="primary", size="md", className="me-2", href="datasets"),
            ], style = {'textAlign':'left'})

killifish_desc = html.Div([
                dcc.Markdown(
                    '''
                    ## Why study killifish?

                    ###### Killifish, comprising over 1,200 species, are small teleost fish (bony fish) in the Order Cyprinodontiformes. They are remarkably resilient and thrive in a variety of environments. Some of the species that inhabit ephemeral ponds have evolved short lifespans, with embryos capable of surviving dry seasons by entering a state of suspended animation known as diapause. Killifish also exhibit impressive regenerative capabilities, such as fin repair. These traits make them a valuable model for diverse areas of biological research.

                    ''')
            ], style = {'textAlign':'left'})

furzeri_desc =  html.Div([
                dcc.Markdown(
                    '''
                    ## What makes _Nothobranchius furzeri_ special? 

                    ###### The African turquoise killifish (_Nothobranchius furzeri_) stands out for having the shortest known lifespan of any vertebrate in captivity—around six months. Despite its rapid aging, it mirrors many hallmarks of human aging, including neurodegeneration and cognitive decline. Remarkably, its embryos can remain in diapause for extended periods, even years, without compromising their future development—offering a unique window into aging, regeneration, and developmental biology.

                    ''')
            ], style = {'textAlign':'left'})  

carousel_vis = html.Div([
                html.Br(),
                html.Br(),
                carousel_visualizations
            ], style = {'textAlign':'center'})

carousel_kill = html.Div([
                html.Br(),
                html.Br(),
                carousel_killifsh
            ], style = {'textAlign':'center'})

carousel_fur = html.Div([
                html.Br(),
                html.Br(),
                carousel_furzeri
            ], style = {'textAlign':'center'})



layout = html.Div(

    children=[
        html.Br(),

        html.Div([html.Img(src='./assets/other/verse6.svg', style={'height': '15vh'})], style = {'textAlign':'center'}),
        
        dbc.Col([
            dbc.Row([dbc.Col(about, md=5), dbc.Col(carousel_vis, md=7)]), 
            
            html.Hr(), 

            dbc.Row([dbc.Col(killifish_desc, md=5), dbc.Col(carousel_kill, md=7)]), 

            html.Hr(),
            
            dbc.Row([dbc.Col(furzeri_desc, md=5), dbc.Col(carousel_fur, md=7)]),
            
            html.Hr(),

            html.Div([
                dcc.Markdown(
                    '''
                    ## **Reference**  

                    ##### Research benefiting from this website should please cite: 

                    
                    '''
                )], style = {'textAlign':'justify'}),
                
            html.Hr(),

            html.Div([
                dcc.Markdown(
                    '''
                    ###### © [Param Singh Lab](https://www.singhlabucsf.org/) @ University of California, San Francisco 
                    
                    ###### Version 1.0
                    
                    ###### _Last_ _updated_ _on_ _June_ _3,_ _2025_       
                    ''')
            ], style = {'textAlign':'center'})

        ],md=8, className="mx-auto" )
    ],
   )