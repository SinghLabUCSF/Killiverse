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

gene_list_08 = shared.gene_list

#--------------------------------------------------------------------------------


summary = dbc.Tab(label='Summary', children=[
    html.Div([
        html.Br(),
        dcc.Markdown(
            '''
                The brains of teleost fish show extensive adult neurogenesis and neuronal regeneration. 
                The patterns of gene regulation during fish brain aging are unknown. The short-lived 
                teleost fish _Nothobranchius_ _furzeri_ shows markers of brain aging including reduced 
                learning performances, gliosis, and reduced adult neurogenesis. We used RNA-seq to 
                quantify genome-wide transcript regulation and sampled five different time points to 
                characterize whole-genome transcript regulation during brain aging of N. furzeri. 
                Comparison with human datasets revealed conserved up-regulation of ribosome, lysosome, 
                and complement activation and conserved down-regulation of synapse, mitochondrion, 
                proteasome, and spliceosome. Down-regulated genes differ in their temporal profiles: 
                neurogenesis and extracellular matrix genes showed rapid decay, synaptic and axonal 
                genes a progressive decay. A substantial proportion of differentially expressed genes 
                (~40%) showed inversion of their temporal profiles in the last time point: spliceosome 
                and proteasome showed initial down-regulation and stress-response genes initial 
                up-regulation. Extensive regulation was detected for chromatin remodelers of the DNMT 
                and CBX families as well as members of the polycomb complex and was mirrored by an 
                up-regulation of the H3K27me3 epigenetic mark. Network analysis showed extensive 
                coregulation of cell cycle/DNA synthesis genes with the uncharacterized zinc-finger 
                protein _ZNF367_ as central hub. In situ hybridization showed that _ZNF367_ is expressed 
                in neuronal stem cell niches of both embryonic zebrafish and adult N. furzeri. Other 
                genes down-regulated with age, not previously associated with adult neurogenesis and 
                with similar patterns of expression are _AGR2_, _DNMT3A_, _KRCP_, _MEX3A_, _SCML4_, and _CBX1_. _CBX7_, 
                on the other hand, was up-regulated with age.
            '''),
        html.A("DOI: 10.1111/acel.12257", 
               href="https://doi.org/10.1111/acel.12257", 
               target="_blank"),
        html.Br(),
        html.A("GEO: GSE52462", 
               href="https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE52462", 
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
