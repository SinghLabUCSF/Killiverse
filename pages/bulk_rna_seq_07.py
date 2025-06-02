import dash
from dash import Dash, html, dcc, Input, Output, callback, State, ctx
import dash_bootstrap_components as dbc
import pandas as pd
import plotly.express as px
import numpy as np
import plotly.io as pio
import dash_ag_grid as dag
import plotly.graph_objects as go
import json
import time
import shared

pd.set_option('future.no_silent_downcasting', True) 

# modify
dash.register_page(__name__, title="Genetic perturbation of AMP biosynthesis extends lifespan and restores metabolic health in a naturally short-lived vertebrate")

bulk_df_07 = None

column_names_07 = []

"""
with open('./assets/study_07/column_names.json', 'r') as f:
    column_names_07 = json.load(f)
"""

gene_list_07 = shared.gene_list

#--------------------------------------------------------------------------------

summary = dbc.Tab(label='Summary', children=[
    html.Div([
        html.Br(),
        dcc.Markdown(
            '''
                During aging, the loss of metabolic homeostasis drives a myriad of pathologies. A central regulator of cellular energy, 
                the AMP-activated protein kinase (AMPK), orchestrates organismal metabolism. However, direct genetic manipulations of 
                the AMPK complex in mice have, so far, produced detrimental phenotypes. Here, as an alternative approach, we alter 
                energy homeostasis by manipulating the upstream nucleotide pool. Using the turquoise killifish, we mutate APRT, a key 
                enzyme in AMP biosynthesis, and extend the lifespan of heterozygous males. Next, we apply an integrated omics approach to 
                show that metabolic functions are rejuvenated in old mutants, which also display a fasting-like metabolic profile and 
                resistance to high-fat diet. At the cellular level, heterozygous cells exhibit enhanced nutrient sensitivity, reduced 
                ATP levels, and AMPK activation. Finally, lifelong intermittent fasting abolishes the longevity benefits. Our findings 
                suggest that perturbing AMP biosynthesis may modulate vertebrate lifespan and propose APRT as a promising target for 
                promoting metabolic health.
            '''),
        html.A("DOI: 10.1016/j.devcel.2023.05.015", 
               href="https://doi.org/10.1016/j.devcel.2023.05.015", 
               target="_blank"),
        html.Br(),
        html.A("GEO: GSE190757", 
               href="https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE190757", 
               target="_blank"),
    ])
])

#--------------------------------------------------------------------------------

layout = html.Div(id="layout-07", children=[
            dcc.Store(id="store-flag-07", data=[{"completed": False}]),    
            html.Br(style={"margin": "0", "padding": "0"}),
            dbc.Tabs([
                summary,
            ]),
            html.Br(),
            html.Br()
        ])

#--------------------------------------------------------------------------------
