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
dash.register_page(__name__, title="RNA-seq of the aging brain in the short-lived fish N. furzeri - conserved pathways and novel genes associated with neurogenesis")

bulk_df_08 = None

column_names_08 = []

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
            Suspended animation states allow organisms to survive extreme environments. 
            The African turquoise killifish has evolved diapause as a form of suspended 
            development to survive a complete drought. However, the mechanisms underlying 
            the evolution of extreme survival states are unknown. To understand diapause 
            evolution, we performed integrative multi-omics (gene expression, chromatin 
            accessibility, and lipidomics) in the embryos of multiple killifish species. 
            We find that diapause evolved by a recent remodeling of regulatory elements 
            at very ancient gene duplicates (paralogs) present in all vertebrates. CRISPR-Cas9-based 
            perturbations identify the transcription factors REST/NRSF and FOXOs as critical 
            for the diapause gene expression program, including genes involved in lipid 
            metabolism. Indeed, diapause shows a distinct lipid profile, with an increase 
            in triglycerides with very-long-chain fatty acids. Our work suggests a mechanism 
            for the evolution of complex adaptations and offers strategies to promote 
            long-term survival by activating suspended animation programs in other species.
            '''),
        html.A("DOI: 10.1016/j.cell.2024.04.048", 
               href="https://doi.org/10.1016/j.cell.2024.04.048", 
               target="_blank"),
        html.Br(),
        html.A("GEO: GSE185817", 
               href="https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE185817", 
               target="_blank"),
    ])
])

#--------------------------------------------------------------------------------

layout = html.Div(id="layout-08", children=[
            dcc.Store(id="store-flag-08", data=[{"completed": False}]),    
            html.Br(style={"margin": "0", "padding": "0"}),
            dbc.Tabs([
                summary,
            ]),
            html.Br(),
            html.Br()
        ])

#--------------------------------------------------------------------------------
