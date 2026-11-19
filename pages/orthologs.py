import re
#from turtle import color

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

dash.register_page(__name__, title="Orthologs")

homolog_symbol_table = None
homolog_id_table = None
homo_sapiens_function_table = None
homo_sapiens_go_term_table = None
go_terms_with_namespace = None

# We only want 22,207 protein coding genes
#gene_list_homologs = sorted(pd.read_csv('./assets/study_homologs/gene_symbol_homologs.csv')['nothobranchius_furzeri'].tolist(), key=str.lower)
gene_list_homologs = sorted(pd.read_csv('./assets/study_homologs_2/merged_gene_symbol.csv')['nothobranchius_furzeri'].tolist(), key=str.lower)

summary = dbc.Tab(label='Summary', children=[
    dbc.Row([
        dbc.Col([
            html.Br(),
            html.Div([
                dcc.Dropdown(
                gene_list_homologs,
                'ezh1',
                id="drop-down-genes-homologs",
                multi=False,
                placeholder="Select genes"),
            ]),            
        ], width=3),
        dbc.Col([html.Br(), html.Div([dbc.Button("View", id="button-summary-homologs", n_clicks=0 )])], width=7),
        dbc.Col([       
            html.Div([
            ], id="html-div-gene-summary-homologs"),
        ], width=9),    
    ])
])

table_1 = dbc.Tab(label='One-to-one orthologs across species', children=[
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
                    csvExportParams={"fileName": "orthologs_across_species.csv"},
                    dashGridOptions={"pagination": True, 
                        "paginationPageSizeSelector": False, 
                        "animateRows": False,
                        "rowSelection":"multiple"},
                    style={'height': '75vh', "margin-top": "10px"}
                ),
                html.Div(style={"height": "5px"}),
                dbc.Row([
                    dbc.Col(html.Button("Load Table", 
                        id="button-load-table-homologs", 
                        n_clicks=0, style={"margin-top": "10px"}), width="auto"),

                    dbc.Col(html.Button("Download as CSV", 
                        id="button-download-csv-homologs", 
                        n_clicks=0, style={"margin-top": "10px"}), width="auto"),
                    ]),                
            ], width=9),
        ])       
    ])
])

#--------------------------------------------------------------------------------
"""
table_2 = dbc.Tab(label='Ortholog details', children=[
    html.Div([
        dbc.Row([
            dbc.Col([
                html.Br(),
                "Enter no. of records per page ",
                dcc.Input(id="input-page-size-metrics", type="number", min=1, max=200, value=20, debounce=True),
                dag.AgGrid(
                    id="grid-gene-expression-metrics",
                    rowData=[],
                    columnDefs=[],
                    defaultColDef={"resizable": True, "sortable": True, "filter": True},
                    columnSize="sizeToFit",
                    csvExportParams={"fileName": "ortholog_details.csv"},
                    dashGridOptions={
                        "maintainColumnOrder": True,        
                        "pagination": True, 
                        "paginationPageSizeSelector": False, 
                        "animateRows": False
                    },
                    style={'height': '75vh', "margin-top": "10px"}
                ),
                dbc.Row([
                    dbc.Col(html.Button("Download as CSV", 
                        id="button-download-csv-metrics", 
                        n_clicks=0, style={"margin-top": "10px"}), width="auto"),
                    ]),                
            ], width=9),
            dbc.Col([
                html.Br(),
                html.Br(),
                "Select a species:",
                dcc.Dropdown(
                    [ 
                      {'label': 'Austrofundulus limnaeus', 'value': 'austrofundulus_limnaeus'}, 
                      {'label': 'Danio rerio', 'value': 'danio_rerio'}, 
                      {'label': 'Gallus gallus', 'value': 'gallus_gallus'},
                      {'label': 'Homo sapiens', 'value': 'homo_sapiens'},
                      {'label': 'Mus musculus', 'value': 'mus_musculus'},
                      {'label': 'Oryzias latipes', 'value': 'oryzias_latipes'},
                      {'label': 'Rattus norvegicus', 'value': 'rattus_norvegicus'}
                     ],
                    'danio_rerio',
                    clearable=False,
                    multi=False,
                    id="drop-down-condition-for-table-metrics"
                ),
                html.Div(style={"height": "10px"}), 
                dbc.Button("View", 
                    id="load-table-button-metrics", 
                    n_clicks=0),
                html.Br(),
                html.Div(id="div-virtual-row-data-example")
            ]),
        ])       
    ])
])
"""
#--------------------------------------------------------------------------------

table_2 = dbc.Tab(label='Ortholog details', children=[
    html.Div([
        dbc.Row([
            dbc.Col([
                html.Br(),
                "Enter no. of records per page ",
                dcc.Input(id="input-page-size-metrics", type="number", min=1, max=200, value=20, debounce=True),
                dag.AgGrid(
                    id="grid-gene-expression-metrics",
                    rowData=[],
                    columnDefs=[],
                    defaultColDef={"resizable": True, "sortable": True, "filter": True},
                    #columnSize="sizeToFit",
                    csvExportParams={"fileName": "ortholog_details.csv"},
                    dashGridOptions={
                        "maintainColumnOrder": True,        
                        "pagination": True, 
                        "paginationPageSizeSelector": False, 
                        "animateRows": False
                    },
                    style={'height': '75vh', "margin-top": "10px"}
                ),
                dbc.Row([
                    dbc.Col(html.Button("Download as CSV", 
                        id="button-download-csv-metrics", 
                        n_clicks=0, style={"margin-top": "10px"}), width="auto"),
                    ]),                
            ], width=9),
            dbc.Col([
                html.Br(),
                html.Br(),
                "Select a species:",
                dcc.Dropdown(
                    [ 
                      {'label': 'Austrofundulus limnaeus', 'value': 'austrofundulus_limnaeus'}, 
                      {'label': 'Callithrix jacchus', 'value': 'callithrix_jacchus'}, 
                      {'label': 'Canis lupus familiaris', 'value': 'canis_lupus_familiaris'},
                      {'label': 'Chrysemys picta bellii', 'value': 'chrysemys_picta_bellii'},
                      {'label': 'Danio rerio', 'value': 'danio_rerio'},
                      {'label': 'Fundulus heteroclitus', 'value': 'fundulus_heteroclitus'},
                      {'label': 'Gallus gallus', 'value': 'gallus_gallus'},
                      {'label': 'Gasterosteus aculeatus', 'value': 'gasterosteus_aculeatus'},
                      {'label': 'Heterocephalus glaber', 'value': 'heterocephalus_glaber'},
                      {'label': 'Homo sapiens', 'value': 'homo_sapiens'},
                      {'label': 'Kryptolebias marmoratus', 'value': 'kryptolebias_marmoratus'},
                      {'label': 'Lepidophthalmus oculatus', 'value': 'lepidophthalmus_oculatus'},
                      {'label': 'Macaca mulatta', 'value': 'macaca_mulatta'},
                      {'label': 'Mus musculus', 'value': 'mus_musculus'},
                      {'label': 'Oryzias latipes', 'value': 'oryzias_latipes'},
                      {'label': 'Poecilia reticulata', 'value': 'poecilia_reticulata'},
                      {'label': 'Rattus norvegicus', 'value': 'rattus_norvegicus'},
                      {'label': 'Scyliorhinus canicula', 'value': 'scyliorhinus_canicula'},
                      {'label': 'Somniosus microcephalus', 'value': 'somniosus_microcephalus'},
                      {'label': 'Xenopus tropicalis', 'value': 'xenopus_tropicalis'},
                      {'label': 'Xiphophorus maculatus', 'value': 'xiphophorus_maculatus'}
                     ],
                    'danio_rerio',
                    clearable=False,
                    multi=False,
                    id="drop-down-condition-for-table-metrics"
                ),
                html.Div(style={"height": "10px"}), 
                dbc.Button("View", 
                    id="load-table-button-metrics", 
                    n_clicks=0),
                html.Br(),
                html.Div(id="div-virtual-row-data-example")
            ]),
        ])       
    ])
])

#--------------------------------------------------------------------------------


layout = html.Div(id="layout-homologs", children=[
            dcc.Store(id="store-flag-homologs", data=[{"completed": False}]),    
            dbc.Tabs([
                    summary,
                    table_1,
                    table_2,
                ]),
            ],
            style={'padding-left': '1.5em', 'padding-top': '1.5em', 'padding-right': '1.5em'}
        )

#--------------------------------------------------------------------------------

@callback(
    [Output("store-flag-homologs", "data")],
    Input("layout-homologs", "id"), 
    [State("store-flag-homologs", "data")]
)
def load_file(layout_id, flag_data):
    global homolog_symbol_table, homolog_id_table, go_terms_with_namespace
    if homolog_symbol_table is None or homolog_id_table is None or go_terms_with_namespace is None: 
        
        #homolog_symbol_table = pd.read_csv('./assets/study_homologs_2/gene_symbol_homologs.csv')
        homolog_symbol_table = pd.read_csv('./assets/study_homologs_2/merged_gene_symbol.csv')
        homolog_symbol_table = homolog_symbol_table.drop(columns=['n_species_one_to_one'])

        #homolog_id_table = pd.read_csv('./assets/study_homologs/merged_GeneID.tsv',sep='\t')
        homolog_id_table = pd.read_csv('./assets/study_homologs_2/merged_gene_id.csv')
        go_terms_with_namespace = pd.read_csv('./assets/study_homologs/go_terms_with_namespace.tsv', sep='\t')
        flag_data=[{"completed":True}]
        return flag_data
    return flag_data
   
#--------------------------------------------------------------------------------

@callback(  
    Output("html-div-gene-summary-homologs", "children"),
    Input("button-summary-homologs", "n_clicks"),
    State("drop-down-genes-homologs", "value")
)
def update_gene_summary(nclicks, selected_gene):
    global homolog_symbol_table, homolog_id_table, homo_sapiens_function_table, homo_sapiens_go_term_table, go_terms_with_namespace
    
    if homolog_id_table is None or homolog_symbol_table is None: 
        return []

    # can be moved to google cloud or loaded with layout
    homo_sapiens_function_table = pd.read_csv('./assets/study_homologs/function_homo_sapiens.tsv', sep='\t')

    homo_sapiens_go_term_table = pd.read_csv('./assets/study_homologs/go_term_homo_sapiens.tsv', sep='\t')

    if homo_sapiens_function_table is None:
        return [html.Br(), html.I("Loading...")]

    # row number of the gene selected from dropdown in symbol table
    row_number = homolog_symbol_table.index[homolog_symbol_table['nothobranchius_furzeri']==selected_gene].tolist()[0]

    # retrieving description of the gene from function_table using row number
    homo_sapiens_gene_info = homo_sapiens_function_table[homo_sapiens_function_table['GeneID'] == homolog_id_table.at[row_number, 'homo_sapiens']]

    # retrieving go terms for the human gene from go_term_table using row number
    homo_sapiens_go_terms = homo_sapiens_go_term_table[homo_sapiens_go_term_table['GeneID'] == homolog_id_table.at[row_number, 'homo_sapiens']]
    
    if(homo_sapiens_go_terms.empty):
        # go_terms = "No annotations available"
        go_annotation_card = dbc.Card(
            dbc.CardBody([
            html.B("GO annotations (from PAN-GO Human Functionome)"),
                html.Div("No annotations available"),
            ]),
        )
    else:
        go_terms = homo_sapiens_go_terms['term'].iloc[0]

        #print(go_terms)

        go_terms_list = go_terms.split(",")
        go_terms_list = [x.strip() for x in go_terms_list]
        # ['chromatin binding (GO:0003682)', 'histone H3K27 methyltransferase activity (GO:0046976)']
        #print(go_terms_list)

        go_terms_codes = re.findall(r"\(GO:\d+\)", go_terms)
        go_terms_codes = [term.replace("(", "").replace(")", "") for term in go_terms_codes]
        # ['GO:0003682', 'GO:0046976', 'GO:0031507', 'GO:0005634', 'GO:0035098']
        # print(go_terms_codes)

        go_dict = dict(zip(go_terms_codes, go_terms_list))
        # {'GO:0003682': 'chromatin binding (GO:0003682)', 'GO:0046976': 'histone H3K27 methyltransferase activity (GO:0046976)'}
        # print(go_dict)

        go_terms_cc = []
        go_terms_bp = []
        go_terms_mf = []
        
        #print(go_terms_with_namespace)

        for key,value in go_dict.items():
            if go_terms_with_namespace.loc[
                go_terms_with_namespace['go_term'] == key, 'namespace'].eq('cellular_component').any():
                    go_terms_cc.append(value)
            elif go_terms_with_namespace.loc[
                go_terms_with_namespace['go_term'] == key, 'namespace'].eq('biological_process').any():
                    go_terms_bp.append(value)
            elif go_terms_with_namespace.loc[
                go_terms_with_namespace['go_term'] == key, 'namespace'].eq('molecular_function').any():
                    go_terms_mf.append(value)
        
        #print(go_terms_cc)
        #print(go_terms_bp)
        #print(go_terms_mf)

        go_annotation_card = dbc.Card(dbc.CardBody([
                            html.B("GO annotations (from PAN-GO Human Functionome)"),
                            html.Br(),
                            html.Br(),
                            html.B(html.Div("cellular component")),
                            html.Div(', '.join(go_terms_cc) if go_terms_cc else ''),
                            html.Br(),
                            html.B(html.Div("biological process")),
                            html.Div(', '.join(go_terms_bp) if go_terms_bp else ''),
                            html.Br(),
                            html.B(html.Div("molecular function")),
                            html.Div(', '.join(go_terms_mf) if go_terms_mf else ''),
                        ]))
        
    # retriving gene ids of homologs from other species from homolog_id_table
    other_species_homologs_ids = homolog_id_table.loc[row_number].tolist()

    # retriving gene symbols/names of homologs from other species from homolog_symbol_table
    other_species_homologs_symbols = homolog_symbol_table.loc[row_number].tolist()
   
    # print(other_species_homologs_symbols)
    # print(len(other_species_homologs_symbols))
   
    links_div = []
    
    for i in range(0, 22):
        if not pd.isna(other_species_homologs_ids[i]):
            symbol = other_species_homologs_symbols[i]
            species = homolog_id_table.columns[i].replace("_"," ").capitalize() 
            link = "https://www.ncbi.nlm.nih.gov/gene/" + str(int(other_species_homologs_ids[i])) 
            links_div.append(dbc.CardLink(symbol + " (" + species + ")", href=link, target="_blank"))
    

    # Human gene description available and homolog in human not NaN           
    if (not homo_sapiens_gene_info.empty) and (not np.isnan(other_species_homologs_ids[3])):
        div_gene_info = html.Div([
                    html.Br(),
                    dbc.Card(
                        dbc.CardBody([
                            html.B("Description (from UniProtKB "), html.B(html.I("Homo sapiens)")),
                            dcc.Markdown(	
                                homo_sapiens_gene_info['function']
                            )
                        ]),
                    ),
                    html.Br(),
                    go_annotation_card,
                    html.Br(),
                    
                    dbc.Card(
                        dbc.CardBody([
                            html.B("Links to NCBI Gene"),
                            html.Div(links_div)
                        ]),
                    ),
                    
                ], id="html-div-gene-summary-homologs")
    # Human gene description NOT available and homolog in human not NaN           
    elif (homo_sapiens_gene_info.empty) and (not np.isnan(other_species_homologs_ids[3])):
        div_gene_info = html.Div([
                    html.Br(),
                    dbc.Card(
                        dbc.CardBody([
                            html.B("Description (from UniProtKB "), html.B(html.I("Homo sapiens)")),
                            dcc.Markdown("No information available")
                        ]),
                    ),
                    html.Br(),
                    go_annotation_card,                 
                    html.Br(),
                                        
                    dbc.Card(
                        dbc.CardBody([
                            html.B("Links to NCBI Gene"),
                            html.Div(links_div)
                        ]),
                    ),

                ], id="html-div-gene-summary-homologs")
    # Human gene description NOT available and homolog in human NaN
    else:
        div_gene_info = html.Div([
                    html.Br(),
                    dbc.Card(
                        dbc.CardBody([
                            html.B("Description (from UniProtKB "), html.B(html.I("Homo sapiens)")),
                            dcc.Markdown("No information available")
                        ]),
                    ),
                    html.Br(),
                    go_annotation_card,
                    html.Br(),
                                        
                    dbc.Card(
                        dbc.CardBody([
                            html.B("Links to NCBI Gene"),
                            html.Div(links_div)
                        ]),
                    ),
                ], id="html-div-gene-summary-homologs")
        
    return div_gene_info
    
#--------------------------------------------------------------------------------

@callback(
    Output("grid-gene-expression-homologs", "columnDefs"),
    Output("grid-gene-expression-homologs", "rowData"),
    Input("button-load-table-homologs", "n_clicks"),
)
def update_grid(clicks):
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
# For table 2 (metrics)
@callback(
    Output("grid-gene-expression-metrics", "columnDefs"),
    Output("grid-gene-expression-metrics", "rowData"),
    State("drop-down-condition-for-table-metrics", "value"),
    Input("load-table-button-metrics", "n_clicks"),
)
def update_grid(species, clicks):
    #df = pd.read_csv("./assets/study_homologs/nothobranchius_furzeri_vs_" + species + "_hits_gene_names_2.tsv", sep='\t')
    df = pd.read_csv("./assets/study_homologs_2/nfur_orthologs_" + species + ".csv")
    
    #df['pident'] = df['pident'].round(1)
    #df['pident_r'] = df['pident_r'].round(1)
    #df["evalue"] = df["evalue"].apply(lambda x: float(f"{x:.1e}"))
    #df["evalue_r"] = df["evalue_r"].apply(lambda x: float(f"{x:.1e}"))
    
    #columnDefs = [
    #    {"field": df.columns[0], "pinned": "left"},
    #    {"field": df.columns[1], "pinned": "left"},    
    #    {'field': "qcov", 'headerName': 'query coverage(%)'},
    #    {'field': "pident", 'headerName': 'identity(%)'},
    #    {'field': "evalue", 'headerName': 'e-value'},
    #    {'field': "reciprocal_best_hit", 'headerName': 'reciprocal best hit'}
    #]
    # ['Orthogroup', 'nothobranchius_furzeri protein id','nothobranchius_furzeri gene id', 'canis_lupus_familiaris gene id','canis_lupus_familiaris protein id', 'Ortholog Type']
   
    columnDefs = [
     {'field': 'Orthogroup', 'headerName': 'Orthogroup', 'pinned': 'left'},
     {'field': 'nothobranchius_furzeri gene id', 'headerName': 'N. furzeri gene', 'pinned': 'left'},
     {'field': species + ' gene id', 'headerName': species + ' gene', 'pinned': 'left'},
     {'field': 'nothobranchius_furzeri protein id', 'headerName': 'N. furzeri protein'},
     {'field': species + ' protein id', 'headerName': species + ' protein'},
     {'field': 'Ortholog Type', 'headerName': 'type', 'pinned': 'right'},
     ]
    #return [{'field': f} for f in df.columns], df.to_dict("records")
    #print(columnDefs)
    return columnDefs, df.to_dict("records")

@callback(
    Output("grid-gene-expression-metrics", "exportDataAsCsv"),
    Input("button-download-csv-metrics", "n_clicks"),
)
def export_data_as_csv(n_clicks):
    if n_clicks:
        return True
    return False

@callback(
    Output("grid-gene-expression-metrics", "dashGridOptions"),
    Input("input-page-size-metrics", "value"),
    State("grid-gene-expression-metrics", "dashGridOptions"),
)
def update_page_size(page_size, grid_options):
    page_size = 1 if page_size is None else page_size
    grid_options["paginationPageSize"] = page_size
    return grid_options

def sci_round(x, sig=3):
    if x == 0 or np.isnan(x):
        return 0
    exp = np.floor(np.log10(abs(x)))
    mant = x / 10**exp
    mant_r = np.round(mant, sig)
    return mant_r * 10**exp