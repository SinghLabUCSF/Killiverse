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
import shared
from scipy.stats import linregress
import gcsfs

pd.set_option('future.no_silent_downcasting', True) 

dash.register_page(__name__, title="Homologs")

homolog_symbol_table = None
homolog_id_table = None
homo_sapiens_summary_table = None

gene_list_homologs = shared.gene_list

summary = dbc.Tab(label='Summary', children=[
    dbc.Row([
        dbc.Col([
            html.Br(),
            "Select gene:",
            html.Div([
                dcc.Dropdown(
                gene_list_homologs,
                'ezh1',
                id="drop-down-genes-homologs",
                multi=False,
                placeholder="Select genes"),
            ]),
            dbc.Button("Load Summary", id="button-summary-homologs", n_clicks=0 , style={"margin-top": "10px"}),
       
            html.Br(),
            html.Div([
                dbc.Card(
                    dbc.CardBody([
                        html.I("Homo Sapiens"),
                        html.P(""),
                        dbc.CardLink("MTHFR", href="https://www.ncbi.nlm.nih.gov/gene/4524", target="_blank"),
                        html.P(""),
                        html.P(	
                            "The protein encoded by this gene catalyzes the conversion of 5,10-methylenetetrahydrofolate to 5-methyltetrahydrofolate, a co-substrate for homocysteine remethylation to methionine. Genetic variation in this gene influences susceptibility to occlusive vascular disease, neural tube defects, colon cancer and acute leukemia, and mutations in this gene are associated with methylenetetrahydrofolate reductase deficiency.[provided by RefSeq, Oct 2009]"
                        )
                    ]),
                ),
            ], id="html-div-gene-summary-homologs"),
        ], width=9),    
    ])
])

table = dbc.Tab(label='Table', children=[
    html.Div([
        dbc.Row([
            dbc.Col([
                html.Br(),
                "Enter no. of records per page ",
                dcc.Input(id="input-page-size-homologs", type="number", min=1, max=200, value=20, debounce=True),
                dag.AgGrid(
                    id="grid-gene-expression-homologs",
                    rowData=[],
                    columnDefs=[],
                    defaultColDef={"resizable": True, "sortable": True, "filter": True},
                    columnSize="autoSize",
                    csvExportParams={"fileName": "Killiverse_gene_expression.csv"},
                    dashGridOptions={"pagination": True, 
                        "paginationPageSizeSelector": False, 
                        "animateRows": False,
                        "rowSelection":"multiple"},
                    style={'height': '75vh'}
                ),
                dbc.Row([
                    dbc.Col(html.Button("Load Table", 
                        id="button-load-table-homologs", 
                        n_clicks=0), width="auto"),

                    dbc.Col(html.Button("Download as CSV", 
                        id="button-download-csv-homologs", 
                        n_clicks=0), width="auto"),
                    ]),                
            ], width=9),
        ])       
    ])
])

#--------------------------------------------------------------------------------

layout = html.Div(id="layout-homologs", children=[
            dcc.Store(id="store-flag-homologs", data=[{"completed": False}]),    
            html.Br(style={"margin": "0", "padding": "0"}),
            dbc.Tabs([
                summary,
                table,
            ]),
            html.Br(),
            html.Br()
        ])

#--------------------------------------------------------------------------------

@callback(  
    Output("html-div-gene-summary-homologs", "children"),
    Input("button-summary-homologs", "n_clicks"),
    State("drop-down-genes-homologs", "value")
)
def update_gene_summary(nclicks, selected_gene):
    global homolog_symbol_table, homolog_id_table, homo_sapiens_summary_table
    
    if homolog_id_table is None or homolog_symbol_table is None: 
        return []

    homo_sapiens_summary_table = pd.read_csv('./assets/study_homologs/summary_homo_sapiens.tsv', sep='\t')

    if homo_sapiens_summary_table is None:
        return [html.Br(), html.I("Loading...")]

    row_number = homolog_symbol_table.index[homolog_symbol_table['nothobranchius_furzeri']==selected_gene].tolist()[0]

    homo_sapiens_gene_info = homo_sapiens_summary_table[homo_sapiens_summary_table['GeneID'] == homolog_id_table.at[row_number, 'homo_sapiens']]

    other_species_homologs_ids = homolog_id_table.loc[row_number].tolist()
    other_species_homologs_symbols = homolog_symbol_table.loc[row_number].tolist()

    links_div = []
    # exluding 1 [N furzeri] and 3 [Homo sapiens]
    for i in [1,2,4,5,6]:
        if not pd.isna(other_species_homologs_ids[i]):
            symbol = other_species_homologs_symbols[i]
            species = homolog_id_table.columns[i].replace("_"," ").capitalize() 
            link = "https://www.ncbi.nlm.nih.gov/gene/" + str(int(other_species_homologs_ids[i])) 
            links_div.append(dbc.CardLink(symbol + " (" + species + ")", href=link, target="_blank"))
            
        
    #print(other_species_homologs_symbols)

    if not homo_sapiens_gene_info.empty:
        div_gene_info = html.Div([
                    html.Br(),
                    dbc.Card(
                        dbc.CardBody([
                            html.I("Homo Sapiens"),
                            html.P(""),
                            dbc.CardLink(homo_sapiens_gene_info['gene'], href="https://www.ncbi.nlm.nih.gov/gene/"+ str(homo_sapiens_gene_info['GeneID'].values[0]), target="_blank"),
                            html.P(""),
                            html.P(	
                                homo_sapiens_gene_info['summary']
                            )
                        ]),
                    ),
                    html.Br(),
                    dbc.Card(
                        dbc.CardBody([
                            "Other species",
                            html.P(""),
                            html.Div(links_div)
                        ]),
                    ),
                ], id="html-div-gene-summary-homologs")
    else:
        div_gene_info = html.Div([
                    html.Br(),
                    dbc.Card(
                        dbc.CardBody([
                            html.I("Homo Sapiens"),
                            html.P(""),
                            html.P("No homolog found")
                        ]),
                    ),
                ], id="html-div-gene-summary-homologs")
    return div_gene_info
        

#--------------------------------------------------------------------------------

@callback(
    [Output("store-flag-homologs", "data")],
    Input("layout-homologs", "id"), 
    [State("store-flag-homologs", "data")]
)
def load_file(layout_id, flag_data):
    global homolog_symbol_table, homolog_id_table
    if homolog_symbol_table is None or homolog_id_table is None:
        homolog_symbol_table = pd.read_csv('./assets/study_homologs/gene_symbol_homologs.csv')
        homolog_id_table = pd.read_csv('./assets/study_homologs/merged_GeneID.tsv',sep='\t')
        flag_data=[{"completed":True}]
        return flag_data
    return flag_data
    
#--------------------------------------------------------------------------------

@callback(
    Output("grid-gene-expression-homologs", "columnDefs"),
    Output("grid-gene-expression-homologs", "rowData"),
    Input("button-load-table-homologs", "n_clicks"),
)
def update_grid(clicks):
    # column headers are gene_id, rho_, pval_*, pval_adj_*. This was generated by performing 
    # spearmans correlation followed by FDR coorection on normalized counts.
    # This is used in table
    global homolog_symbol_table
    if homolog_symbol_table is None:
        return [],[]
    else:
        return [{'field': f} for f in homolog_symbol_table.columns], homolog_symbol_table.to_dict("records")

@callback(
    Output("grid-gene-expression-homologs", "exportDataAsCsv"),
    Input("button-download-csv-homologs", "n_clicks"),
)
def export_data_as_csv(n_clicks):
    if n_clicks:
        return True
    return False

@callback(
    Output("grid-gene-expression-homologs", "dashGridOptions"),
    Input("input-page-size-homologs", "value"),
    State("grid-gene-expression-homologs", "dashGridOptions"),
)
def update_page_size(page_size, grid_options):
    page_size = 1 if page_size is None else page_size
    grid_options["paginationPageSize"] = page_size
    return grid_options

#--------------------------------------------------------------------------------
