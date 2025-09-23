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
import re

#silent downcasting when Pandas changes the dtype of your data without warning after an operation
pd.set_option('future.no_silent_downcasting', True)

dash.register_page(__name__, title="Transcriptomes of aging brain, heart, muscle, and spleen from female and male African turquoise killifish")

bulk_df_02 = None
bulk_df_T_counts_02 = None
bulk_df_T_tpm_02 = None

column_names = pd.read_csv('./assets/study_02/column_names.csv')
column_names_02 = column_names['0'].to_list()

#---------------------------------------------

volcano_plot = dbc.Tab(label='Volcano plot', children=[   
    html.Div([
        dbc.Row([ 
            dbc.Col([
                dcc.Graph(
                    id="volcano-plot-02",
                    config={
                        'displaylogo': False,
                        'scrollZoom': True,
                        'displayModeBar': True,
                        'modeBarButtonsToRemove':['lasso2d','autoScale2d'],
                        'toImageButtonOptions': {'format': 'svg'}  
                    },
                    style={
                        'height': '90vh'
                    }
                ),
                html.Br(),
                dag.AgGrid(
                    id="grid-gene-expression-volcano-plot-02",
                    rowData=[],
                    columnDefs=[],
                    defaultColDef={"resizable": True, "sortable": True, "filter": True},
                    columnSize="sizeToFit",
                    csvExportParams={"fileName": "Killiverse_gene_expression.csv", },
                    dashGridOptions={"pagination": True, 
                    "paginationPageSizeSelector": False, 
                    "animateRows": False,
                    "rowSelection":"multiple"},
                    style={
                    'height': '70vh'
                    }
                ),
                html.Br()
            ], width = 9),            
            dbc.Col([
                html.Br(),
                html.Br(),
                "Select a condition",
                dcc.Dropdown(
                    [{'label': '6w Female Brain vs 16w Female Brain', 'value': '6w_Female_Brain_vs_16w_Female_Brain'}, {'label': '16w Male Brain vs 16w Female Brain', 'value': '16w_Male_Brain_vs_16w_Female_Brain'}, {'label': '6w Male Brain vs 16w Male Brain', 'value': '6w_Male_Brain_vs_16w_Male_Brain'}, {'label': '6w Male Brain vs 6w Female Brain', 'value': '6w_Male_Brain_vs_6w_Female_Brain'}, {'label': '6w Female Heart vs 16w Female Heart', 'value': '6w_Female_Heart_vs_16w_Female_Heart'}, {'label': '16w Male Heart vs 16w Female Heart', 'value': '16w_Male_Heart_vs_16w_Female_Heart'}, {'label': '6w Male Heart vs 16w Male Heart', 'value': '6w_Male_Heart_vs_16w_Male_Heart'}, {'label': '6w Male Heart vs 6w Female Heart', 'value': '6w_Male_Heart_vs_6w_Female_Heart'}, {'label': '6w Female Muscle vs 16w Female Muscle', 'value': '6w_Female_Muscle_vs_16w_Female_Muscle'}, {'label': '16w Male Muscle vs 16w Female Muscle', 'value': '16w_Male_Muscle_vs_16w_Female_Muscle'}, {'label': '6w Male Muscle vs 16w Male Muscle', 'value': '6w_Male_Muscle_vs_16w_Male_Muscle'}, {'label': '6w Male Muscle vs 6w Female Muscle', 'value': '6w_Male_Muscle_vs_6w_Female_Muscle'}, {'label': '6w Female Spleen vs 16w Female Spleen', 'value': '6w_Female_Spleen_vs_16w_Female_Spleen'}, {'label': '16w Male Spleen vs 16w Female Spleen', 'value': '16w_Male_Spleen_vs_16w_Female_Spleen'}, {'label': '6w Male Spleen vs 16w Male Spleen', 'value': '6w_Male_Spleen_vs_16w_Male_Spleen'}, {'label': '6w Male Spleen vs 6w Female Spleen', 'value': '6w_Male_Spleen_vs_6w_Female_Spleen'}],
                    '6w_Female_Heart_vs_16w_Female_Heart',
                    placeholder="Select an option...",
                    clearable=False, 
                    id="drop-down-condition-02"
                ),
                html.Br(),
                "Select genes",
                dcc.Dropdown(
                    shared.gene_list,
                    ['isyna1', 'purg'],
                    multi=True, 
                    placeholder="Select genes",
                    id="drop-down-genes-volcano-02",
                ),
                dbc.Row([
                    dbc.Col(dcc.Clipboard(
                        id="gene-list-dd-copy-volcano-02", 
                        style={"fontSize":20}), width=1),
                ]),
                html.Br(),
                "Select adjusted p-value",
                dbc.RadioItems(
                    options=[
                        {"label": "p < 0.1", "value": 0.1},
                        {"label": "p < 0.05", "value": 0.05},
                        {"label": "p < 0.01", "value": 0.01},
                        {"label": "p < 0.021", "value": 0.021}],
                    inline=True,
                    value=0.01,
                    id="radio-p-value-02"
                ),

                html.Br(),

                "Select cutoff for log2(fold change)",
                dcc.Slider(0, 6, 0.5,
                    value=2,
                    id="slider-log2fc-02"
                ),

                html.Br(),
                html.Button("Plot", 
                        id="plot-button-volcanoplot-02", 
                        n_clicks=0)

            ])           
        ])
    ])    
])

#---------------------------------------------

heatmap = dbc.Tab(label='Heatmap', children=[
            html.Div([
                dbc.Row([
                    dbc.Col([
                        dcc.Graph(id="heatmap-normalized-gene-expression-02",
                            config={
                                'displaylogo': False,
                                'displayModeBar': True,
                                'modeBarButtonsToRemove':['autoScale2d'],
                                'toImageButtonOptions': {'format': 'svg'}  
                            },
                            style={ 
                                'height': '90vh'
                            }
                        )
                    ], width=9),
                    dbc.Col([
                        html.Br(),
                        html.Br(),
                        "Select conditions",
                        dcc.Dropdown(
                            [{'label': '16w Female Brain 8225', 'value': '16w_Female_Brain_8225'}, {'label': '16w Female Brain 8232', 'value': '16w_Female_Brain_8232'}, {'label': '16w Female Brain 8241', 'value': '16w_Female_Brain_8241'}, {'label': '16w Female Brain 8249', 'value': '16w_Female_Brain_8249'}, {'label': '16w Female Brain 8273', 'value': '16w_Female_Brain_8273'}, {'label': '16w Female Heart 8225', 'value': '16w_Female_Heart_8225'}, {'label': '16w Female Heart 8232', 'value': '16w_Female_Heart_8232'}, {'label': '16w Female Heart 8241', 'value': '16w_Female_Heart_8241'}, {'label': '16w Female Heart 8249', 'value': '16w_Female_Heart_8249'}, {'label': '16w Female Heart 8273', 'value': '16w_Female_Heart_8273'}, {'label': '16w Female Muscle 8225', 'value': '16w_Female_Muscle_8225'}, {'label': '16w Female Muscle 8232', 'value': '16w_Female_Muscle_8232'}, {'label': '16w Female Muscle 8241', 'value': '16w_Female_Muscle_8241'}, {'label': '16w Female Muscle 8249', 'value': '16w_Female_Muscle_8249'}, {'label': '16w Female Muscle 8273', 'value': '16w_Female_Muscle_8273'}, {'label': '16w Female Spleen 8225', 'value': '16w_Female_Spleen_8225'}, {'label': '16w Female Spleen 8232', 'value': '16w_Female_Spleen_8232'}, {'label': '16w Female Spleen 8241', 'value': '16w_Female_Spleen_8241'}, {'label': '16w Female Spleen 8249', 'value': '16w_Female_Spleen_8249'}, {'label': '16w Female Spleen 8273', 'value': '16w_Female_Spleen_8273'}, {'label': '16w Male Brain 8222', 'value': '16w_Male_Brain_8222'}, {'label': '16w Male Brain 8226', 'value': '16w_Male_Brain_8226'}, {'label': '16w Male Brain 8229', 'value': '16w_Male_Brain_8229'}, {'label': '16w Male Brain 8244', 'value': '16w_Male_Brain_8244'}, {'label': '16w Male Brain 8245', 'value': '16w_Male_Brain_8245'}, {'label': '16w Male Heart 8222', 'value': '16w_Male_Heart_8222'}, {'label': '16w Male Heart 8226', 'value': '16w_Male_Heart_8226'}, {'label': '16w Male Heart 8229', 'value': '16w_Male_Heart_8229'}, {'label': '16w Male Heart 8244', 'value': '16w_Male_Heart_8244'}, {'label': '16w Male Heart 8245', 'value': '16w_Male_Heart_8245'}, {'label': '16w Male Muscle 8222', 'value': '16w_Male_Muscle_8222'}, {'label': '16w Male Muscle 8226', 'value': '16w_Male_Muscle_8226'}, {'label': '16w Male Muscle 8229', 'value': '16w_Male_Muscle_8229'}, {'label': '16w Male Muscle 8244', 'value': '16w_Male_Muscle_8244'}, {'label': '16w Male Muscle 8245', 'value': '16w_Male_Muscle_8245'}, {'label': '16w Male Spleen 8222', 'value': '16w_Male_Spleen_8222'}, {'label': '16w Male Spleen 8226', 'value': '16w_Male_Spleen_8226'}, {'label': '16w Male Spleen 8229', 'value': '16w_Male_Spleen_8229'}, {'label': '16w Male Spleen 8244', 'value': '16w_Male_Spleen_8244'}, {'label': '16w Male Spleen 8245', 'value': '16w_Male_Spleen_8245'}, {'label': '6w Female Brain 8233', 'value': '6w_Female_Brain_8233'}, {'label': '6w Female Brain 8235', 'value': '6w_Female_Brain_8235'}, {'label': '6w Female Brain 8236', 'value': '6w_Female_Brain_8236'}, {'label': '6w Female Brain 8239', 'value': '6w_Female_Brain_8239'}, {'label': '6w Female Brain 8240', 'value': '6w_Female_Brain_8240'}, {'label': '6w Female Heart 8233', 'value': '6w_Female_Heart_8233'}, {'label': '6w Female Heart 8235', 'value': '6w_Female_Heart_8235'}, {'label': '6w Female Heart 8236', 'value': '6w_Female_Heart_8236'}, {'label': '6w Female Heart 8239', 'value': '6w_Female_Heart_8239'}, {'label': '6w Female Heart 8240', 'value': '6w_Female_Heart_8240'}, {'label': '6w Female Muscle 8235', 'value': '6w_Female_Muscle_8235'}, {'label': '6w Female Muscle 8236', 'value': '6w_Female_Muscle_8236'}, {'label': '6w Female Muscle 8239', 'value': '6w_Female_Muscle_8239'}, {'label': '6w Female Muscle 8240', 'value': '6w_Female_Muscle_8240'}, {'label': '6w Female Spleen 8233', 'value': '6w_Female_Spleen_8233'}, {'label': '6w Female Spleen 8235', 'value': '6w_Female_Spleen_8235'}, {'label': '6w Female Spleen 8239', 'value': '6w_Female_Spleen_8239'}, {'label': '6w Female Spleen 8240', 'value': '6w_Female_Spleen_8240'}, {'label': '6w Male Brain 8218', 'value': '6w_Male_Brain_8218'}, {'label': '6w Male Brain 8221', 'value': '6w_Male_Brain_8221'}, {'label': '6w Male Brain 8227', 'value': '6w_Male_Brain_8227'}, {'label': '6w Male Brain 8248', 'value': '6w_Male_Brain_8248'}, {'label': '6w Male Brain 8250', 'value': '6w_Male_Brain_8250'}, {'label': '6w Male Heart 8218', 'value': '6w_Male_Heart_8218'}, {'label': '6w Male Heart 8221', 'value': '6w_Male_Heart_8221'}, {'label': '6w Male Heart 8227', 'value': '6w_Male_Heart_8227'}, {'label': '6w Male Heart 8248', 'value': '6w_Male_Heart_8248'}, {'label': '6w Male Heart 8250', 'value': '6w_Male_Heart_8250'}, {'label': '6w Male Muscle 8218', 'value': '6w_Male_Muscle_8218'}, {'label': '6w Male Muscle 8221', 'value': '6w_Male_Muscle_8221'}, {'label': '6w Male Muscle 8227', 'value': '6w_Male_Muscle_8227'}, {'label': '6w Male Muscle 8248', 'value': '6w_Male_Muscle_8248'}, {'label': '6w Male Muscle 8250', 'value': '6w_Male_Muscle_8250'}, {'label': '6w Male Spleen 8218', 'value': '6w_Male_Spleen_8218'}, {'label': '6w Male Spleen 8221', 'value': '6w_Male_Spleen_8221'}, {'label': '6w Male Spleen 8227', 'value': '6w_Male_Spleen_8227'}, {'label': '6w Male Spleen 8248', 'value': '6w_Male_Spleen_8248'}, {'label': '6w Male Spleen 8250', 'value': '6w_Male_Spleen_8250'}],
                            ['6w_Male_Brain_8218', '6w_Male_Brain_8221', '6w_Male_Brain_8227', '6w_Male_Brain_8248', '6w_Male_Brain_8250', '16w_Male_Brain_8222', '16w_Male_Brain_8226', '16w_Male_Brain_8229', '16w_Male_Brain_8244', '16w_Male_Brain_8245'],
                            id="drop-down-conditions-02",
                            multi=True,  
                            placeholder="Select conditions"),
                        html.Br(),
                        "Select genes",
                        dcc.Dropdown(
                            shared.gene_list,
                            ['isyna1', 'purg'],
                            id="drop-down-genes-02",
                            multi=True,
                            placeholder="Select genes"),
                        html.Div(style={"height": "10px"}),
                        dbc.Row([
                            dbc.Col(dcc.Clipboard(
                                id="gene-list-dd-copy-02", 
                                style={"fontSize":20}), width=1),
                            dbc.Col(html.Button("Plot", 
                                id="plot-genes-drop-down-button-02", 
                                n_clicks=0)),
                        ]),

                        html.H3(html.Center("or")),

                        "Paste genes as CSV",
                        dcc.Textarea(
                            id="textarea-genes-02",
                            value='',
                            style={'width': '102%', 'height': 202}),
                        dbc.Row([
                            dbc.Col(dcc.Clipboard(
                                id="gene-list-text-copy-02", 
                                style={"fontSize":20}), width=1),
                            dbc.Col(html.Button("Plot", 
                                   id="plot-genes-text-area-button-02", 
                                   n_clicks=0)),
                        ])
                    ])
                ])
            ])
        ])
#---------------------------------------------

box_plot = dbc.Tab(label='Box plot', children=[
    html.Div([
        dbc.Row([
            dbc.Col([
                dcc.Graph(id="bargraph-normalized-gene-expression-02",
                    config={
                        'displaylogo': False,
                        'displayModeBar': True,
                        'modeBarButtonsToRemove':['lasso2d','select2d','autoscale2d'],
                        'toImageButtonOptions': {'format': 'svg'}  
                    },
                    style={
                        'height': '90vh'}),
            ], width=9),
            dbc.Col([
                html.Br(),
                html.Br(),
                "Select conditions",
                dcc.Dropdown(
                    [{'label': '6w Male Heart', 'value': '6w_Male_Heart'}, {'label': '6w Male Brain', 'value': '6w_Male_Brain'}, {'label': '6w Male Spleen', 'value': '6w_Male_Spleen'}, {'label': '6w Male Muscle', 'value': '6w_Male_Muscle'}, {'label': '6w Female Heart', 'value': '6w_Female_Heart'}, {'label': '6w Female Brain', 'value': '6w_Female_Brain'}, {'label': '6w Female Spleen', 'value': '6w_Female_Spleen'}, {'label': '6w Female Muscle', 'value': '6w_Female_Muscle'}, {'label': '16w Male Heart', 'value': '16w_Male_Heart'}, {'label': '16w Male Brain', 'value': '16w_Male_Brain'}, {'label': '16w Male Spleen', 'value': '16w_Male_Spleen'}, {'label': '16w Male Muscle', 'value': '16w_Male_Muscle'}, {'label': '16w Female Heart', 'value': '16w_Female_Heart'}, {'label': '16w Female Brain', 'value': '16w_Female_Brain'}, {'label': '16w Female Spleen', 'value': '16w_Female_Spleen'}, {'label': '16w Female Muscle', 'value': '16w_Female_Muscle'}],
                    ['6w_Male_Brain', '16w_Male_Brain'],
                    clearable=False, 
                    multi=True,
                    id="drop-down-conditions-for-bargraph-02",
                ),
                html.Br(),
                "Select genes",
                dcc.Dropdown(
                    shared.gene_list,
                    ['isyna1', 'purg'],
                    multi=True,
                    id="drop-down-genes-for-bargraph-02",
                ),
                dcc.Clipboard(
                    id="gene-list-dd-copy-boxplot-02", 
                    style={"fontSize":20}
                ),
                html.Br(),
                "Scale",
                dcc.RadioItems(
                    ['Linear', 'Log'], 
                    'Linear', 
                    id="radio-item-yaxis-scale-02",
                ),
                html.Br(),
                "Gene expression metric",
                dcc.RadioItems(
                    ['Normalized counts', 'TPM (transcripts per million)'], 
                    'Normalized counts', 
                    id="radio-item-yaxis-metric-02",
                ),
                html.Br(),
                html.Button("Plot", 
                        id="plot-button-boxplot-02", 
                        n_clicks=0)
            ])
        ])
    ])
]) 
#---------------------------------------------

table = dbc.Tab(label='Table', children=[
    html.Div([
        dbc.Row([
            dbc.Col([
                html.Br(),
                "Enter no. of records per page ",
                dcc.Input(id="input-page-size-02", type="number", min=1, max=200, value=20, debounce=True),
                dag.AgGrid(
                    id="grid-gene-expression-02",
                    rowData=[],
                    columnDefs=[],
                    defaultColDef={"resizable": True, "sortable": True, "filter": True},
                    columnSize="sizeToFit",
                    csvExportParams={"fileName": "Killiverse_gene_expression.csv", },
                    dashGridOptions={"pagination": True, 
                        "paginationPageSizeSelector": False, 
                        "animateRows": False,
                        "rowSelection":"multiple"},
                    style={'height': '75vh'}
                ),
                dbc.Row([
                    dbc.Col(html.Button("Download as CSV", 
                        id="button-download-csv-02", 
                        n_clicks=0), width=1),
                    "Copy genes",
                    dbc.Col( 
                        dcc.Clipboard(
                        id="button-copy-genes-02", 
                        style={"fontSize":20}), 
                        ),
                ]),
            ], width=9),
            dbc.Col([
                html.Br(),
                html.Br(),
                "Select a condition",
                dcc.Dropdown(
                    [{'label': '6w Female Brain vs 16w Female Brain', 'value': '6w_Female_Brain_vs_16w_Female_Brain'}, {'label': '16w Male Brain vs 16w Female Brain', 'value': '16w_Male_Brain_vs_16w_Female_Brain'}, {'label': '6w Male Brain vs 16w Male Brain', 'value': '6w_Male_Brain_vs_16w_Male_Brain'}, {'label': '6w Male Brain vs 6w Female Brain', 'value': '6w_Male_Brain_vs_6w_Female_Brain'}, {'label': '6w Female Heart vs 16w Female Heart', 'value': '6w_Female_Heart_vs_16w_Female_Heart'}, {'label': '16w Male Heart vs 16w Female Heart', 'value': '16w_Male_Heart_vs_16w_Female_Heart'}, {'label': '6w Male Heart vs 16w Male Heart', 'value': '6w_Male_Heart_vs_16w_Male_Heart'}, {'label': '6w Male Heart vs 6w Female Heart', 'value': '6w_Male_Heart_vs_6w_Female_Heart'}, {'label': '6w Female Muscle vs 16w Female Muscle', 'value': '6w_Female_Muscle_vs_16w_Female_Muscle'}, {'label': '16w Male Muscle vs 16w Female Muscle', 'value': '16w_Male_Muscle_vs_16w_Female_Muscle'}, {'label': '6w Male Muscle vs 16w Male Muscle', 'value': '6w_Male_Muscle_vs_16w_Male_Muscle'}, {'label': '6w Male Muscle vs 6w Female Muscle', 'value': '6w_Male_Muscle_vs_6w_Female_Muscle'}, {'label': '6w Female Spleen vs 16w Female Spleen', 'value': '6w_Female_Spleen_vs_16w_Female_Spleen'}, {'label': '16w Male Spleen vs 16w Female Spleen', 'value': '16w_Male_Spleen_vs_16w_Female_Spleen'}, {'label': '6w Male Spleen vs 16w Male Spleen', 'value': '6w_Male_Spleen_vs_16w_Male_Spleen'}, {'label': '6w Male Spleen vs 6w Female Spleen', 'value': '6w_Male_Spleen_vs_6w_Female_Spleen'}],
                    '6w_Female_Spleen_vs_16w_Female_Spleen',
                    clearable=False,
                    id="drop-down-condition-for-table-02"
                ),
                html.Br(),
                "Select columns",
                dcc.Dropdown(
                    [],
                    [],
                    clearable=False,
                    multi=True,
                    id="drop-down-columns-for-table-02"
                ),
                html.Br(),
                html.Button("View", 
                    id="plot-button-table-02", 
                    n_clicks=0)
            ]),
        ])
    ])       
])

#---------------------------------------------

summary = dbc.Tab(label='Summary', children=[
    html.Div([
        html.Br(),
        dcc.Markdown(
                '''
                The African turquoise killifish is an emerging vertebrate model organism with great potential for aging research due to its
                naturally short lifespan. Thus far, turquoise killifish aging 'omic' studies have examined a single organ, single sex and/or
                evaluated samples from non-reference strains. Here, we describe a resource dataset of ribosomal RNA-depleted RNA-seq libraries
                generated from the brain, heart, muscle, and spleen from both sexes, as well as young and old animals, in the reference GRZ
                turquoise killifish strain. We provide basic quality control steps and demonstrate the utility of our dataset by performing
                differential gene expression and gene ontology analyses by age and sex. Importantly, we show that age has a greater impact than
                sex on transcriptional landscapes across probed tissues. Finally, we confirm transcription of transposable elements (TEs), which
                are highly abundant and increase in expression with age in brain tissue. This dataset will be a useful resource for exploring
                gene and TE expression as a function of both age and sex in a powerful naturally short-lived vertebrate model.
                '''
                ),
        html.A("DOI: 10.1038/s41597-023-02609-x", 
               href="https://doi.org/10.1038/s41597-023-02609-x", 
               target="_blank"),
        html.Br(),
        html.A("BioProject: SRP430823", 
               href="https://trace.ncbi.nlm.nih.gov/Traces/?view=study&acc=SRP430823", 
               target="_blank"),
    ])
])

#---------------------------------------------

layout = html.Div(id="layout-02", children=[
            dcc.Store(id="store-flag-02", data=[{"completed": False}]),    
            html.Br(style={"margin": "0", "padding": "0"}),
            dbc.Tabs([
                summary,
                volcano_plot,
                heatmap,
                table,
                box_plot
            ]),
            html.Br(),
            html.Br()
        ])

#---------------------------------------------

@callback(
    Output("store-flag-02", "data"),
    Input("layout-02", "id"), 
    State("store-flag-02", "data")
)
def load_file(layout_id, flag_data):

    global bulk_df_02, bulk_df_T_counts_02, bulk_df_T_tpm_02

    if bulk_df_02 is None or bulk_df_T_counts_02 is None or bulk_df_T_tpm_02 is None:

        bulk_df_T_counts_02 = pd.read_csv('./assets/study_02/df_T_counts.csv')

        bulk_df_T_tpm_02 = pd.read_csv('./assets/study_02/df_T_tpm.csv')

        bulk_df_02 = pd.read_csv('./assets/study_02/df_T_counts.csv')

        bulk_df_02 = bulk_df_02.drop('condition', axis=1)
        bulk_df_02 = bulk_df_02.T
        bulk_df_02.columns = bulk_df_02.iloc[0]
        bulk_df_02 = bulk_df_02[1:]
        bulk_df_02.index.name = 'gene_id'
        bulk_df_02 = bulk_df_02.reset_index()
        bulk_df_02 = bulk_df_02.sort_values(by="gene_id", key=lambda col: col.str.lower())

        # convert columns type to numeric wherever possible
        bulk_df_02 = bulk_df_02.apply(pd.to_numeric, errors='ignore')

        columns_to_round = [
            col for col in bulk_df_02.select_dtypes(include=['number']).columns 
            if not col.endswith('_padj')
        ]

        # Apply rounding to selected numeric columns
        bulk_df_02[columns_to_round] = bulk_df_02[columns_to_round].map(
            lambda x: np.ceil(x * 10) / 10
        )

        flag_data=[{"completed":True}]

        return flag_data

    return flag_data

#---------------------------------------------

# callback to plot volcano plot
@callback(
    Output("volcano-plot-02", "figure"),    
    Input("plot-button-volcanoplot-02", "n_clicks"),
    Input("drop-down-genes-volcano-02", "value"),
    State("drop-down-condition-02", "value"),
    State("radio-p-value-02", "value"),
    State("slider-log2fc-02", "value")
)
def update_volcano_plot(clicks, value_genes, value_drop_down, value_p, value_log2fc):
    global bulk_df_02

    if bulk_df_02 is None:
        return go.Figure()

    tmp_df = bulk_df_02.copy()

    dd_padj = value_drop_down + "_padj"
    dd_log2FC = value_drop_down + "_log2FC"

    # Only consider dd_padj column when checking for NaNs. 
    # If that column has a NaN, drop the entire row.
    tmp_df.dropna(subset=[dd_padj], inplace=True)

    # Find the smallest non-zero value
    min_nonzero = tmp_df[dd_padj][tmp_df[dd_padj] != 0].min()

    # Replace zeros with the smallest non-zero value
    tmp_df[dd_padj] = tmp_df[dd_padj].replace(0, min_nonzero)
    tmp_df['p_padj'] = -np.log10(tmp_df[dd_padj])

    tmp_df.loc[(tmp_df[dd_log2FC] > 0) & (tmp_df[dd_padj] < float(value_p)), 'color'] = 'upregulated'
    tmp_df.loc[(tmp_df[dd_log2FC ] < 0) & (tmp_df[dd_padj] < float(value_p)), 'color'] = 'downregulated'
    tmp_df.loc[(tmp_df[dd_padj] > float(value_p)), 'color'] = 'not significant'
    tmp_df.loc[(abs(tmp_df[dd_log2FC]) < float(value_log2fc)), 'color'] = 'not significant'

    figure=px.scatter(
                    tmp_df,
                    x=dd_log2FC, 
                    y="p_padj",
                    labels={dd_log2FC:"log2(foldchange)","p_padj":"-log10(p)"}, 
                    opacity=0.35,
                    color="color",
                    color_discrete_map={'upregulated': '#E45756', 'downregulated': '#17BECF', 'not significant': 'gray'},
                    hover_name='gene_id',
                    hover_data={
                        'color':False,
                        dd_log2FC:False,
                        'p_padj':False
                    }
            )
    figure.update_layout(
        uirevision=True,
        legend_title_text='',
        legend={
            'x': 0.37,  # Horizontal position (0 to 1)
            'y': 1,  # Vertical position (0 to 1)
            'xanchor': 'left',  # Horizontal anchor ('left', 'center', 'right')
            'yanchor': 'bottom',    # Vertical anchor ('top', 'middle', 'bottom')
            'orientation': 'h' 
        },
        autosize=True,
        plot_bgcolor='#FAF9F6',  # White background
        xaxis=dict(
            linecolor='black',  # Black x-axis
            gridcolor='lightgray'  # Light gray grid lines
        ),
        yaxis=dict(
            linecolor='black',  # Black y-axis
            gridcolor='lightgray'  # Light gray grid lines
    ))

    if(len(value_genes)>0):
        df_select = tmp_df.loc[tmp_df['gene_id'].isin(value_genes)]
        figure.add_trace(go.Scatter(
            x=df_select[dd_log2FC],
            y=df_select['p_padj'],
            mode="markers+text",
            text=df_select['gene_id'],
            textposition="top center",
            showlegend=False,
            hoverinfo='skip',
            marker=dict(
                color='rgba(255, 0, 0, 0.01)',
                size=7,
                line=dict(
                    color='Gray',
                    width=1.2
                )
            ),
        ))
    return figure

#---------------------------------------------

# Add genes to drop down list when they are clicked on volcano plot   

@callback(
    Output("drop-down-genes-volcano-02","value"),
    Input("volcano-plot-02","clickData"),
    State("drop-down-genes-volcano-02","value")
)
def add_genes_to_drop_down_volcano(value_clicks, value_drop_down):
    trigger_id = ctx.triggered[0]["prop_id"].split(".")[0]
    if trigger_id == "volcano-plot-02":
        if value_clicks != None:
            item_to_add = value_clicks['points'][0]['hovertext']
            if item_to_add not in value_drop_down:
                value_drop_down.append(item_to_add)
    return value_drop_down

#---------------------------------------------

# Update table(grid) based on the selection 

@callback(
    Output("grid-gene-expression-volcano-plot-02", "columnDefs"),
    Output("grid-gene-expression-volcano-plot-02", "rowData"),
    Input("volcano-plot-02", "selectedData"),
    Input("plot-button-volcanoplot-02", "n_clicks"),
    State("drop-down-condition-02","value")
)
def update_volcano_plot_grid(selected_data, clicks, condition):
    global bulk_df_02
    if bulk_df_02 is None:
        return [],[]
    else:
        first = condition.split("_vs_")[0]
        first_columns = [col for col in bulk_df_02.columns if col.startswith(first) and col.endswith(('1','2','3','4'))]

        second = condition.split("_vs_")[1]
        second_columns = [col for col in bulk_df_02.columns if col.startswith(second) and col.endswith(('1','2','3','4'))]

        all_columns = ['gene_id'] + first_columns + second_columns + [condition+"_log2FC"] + [condition+"_padj"]

        columns = [{"field": i} for i in all_columns]

        if(selected_data!=None and len(selected_data['points']) != 0):
            gene_list = [item["hovertext"] for item in selected_data['points'] if item.get("hovertext") is not None]
            filtered_df = bulk_df_02[bulk_df_02['gene_id'].isin(gene_list)]
            rows = filtered_df.to_dict("records")
        elif(selected_data!=None and len(selected_data['points']) == 0):
            rows = []
        elif((selected_data==None)):    
            rows = bulk_df_02.to_dict("records")  # Show all rows if nothing is selected 

        return columns, rows   

#---------------------------------------------        

# callback to copy genes from the drop down list

@callback(
    Output("gene-list-dd-copy-volcano-02", "content"),
    Input("gene-list-dd-copy-volcano-02", "n_clicks"),
    State("drop-down-genes-volcano-02", "value"),
)
def custom_copy_list(n_clicks, value):
    str_to_return = ""    
    for i in value:
        str_to_return = str_to_return + i + ","
    str_to_return = str_to_return[:-1]
    return str_to_return

#---------------------------------------------

# plot heatmap on clicking 'plot'

@callback(
    Output("heatmap-normalized-gene-expression-02", "figure"), 
    Input("plot-genes-drop-down-button-02", "n_clicks"), 
    Input("plot-genes-text-area-button-02", "n_clicks"),
    State("drop-down-conditions-02", "value"), 
    State("drop-down-genes-02", "value"), 
    State("textarea-genes-02", "value")
)
def update_heatmap(clicks_dd, clicks_ta, list_of_conditions, list_of_genes_dd, list_of_genes_ta):

    global bulk_df_02
    if bulk_df_02 is None:
        return px.imshow(np.array([[]]))
    else:
        trigger_id = ctx.triggered_id

        # gene from drop down
        list_of_genes = [gene for gene in list_of_genes_dd if gene in set(bulk_df_02['gene_id'])]

        gene_df = pd.DataFrame({'gene_id': list_of_genes})
        df_data = gene_df.merge(bulk_df_02, on='gene_id', how='left')
        df_data = df_data[list_of_conditions]

        zscores_df = df_data.sub(df_data.mean(axis=1), axis=0).div(df_data.std(axis=1), axis=0)

        fig_1 = px.imshow(zscores_df, 
                        y=list_of_genes,
                        labels=dict(x="Conditions", y="Genes", color="z-score"),
                        aspect='auto')

        fig_1.update_layout(
            yaxis=dict(
                tickfont=dict(
                    style="italic",  # Italicizes text
                )
            )
        )

        # genes from text area
        list_of_genes_ta = list_of_genes_ta.replace(" ","")
        list_of_genes_ta = list_of_genes_ta.replace("\n","")
        list_of_genes_ta = list_of_genes_ta.replace("\t","")
        list_of_genes_ta = list_of_genes_ta.split(",")
        list_of_genes_ta = list(dict.fromkeys(list_of_genes_ta))

        elements_to_remove = []
        for i in range(len(list_of_genes_ta)):
            if list_of_genes_ta[i] not in shared.gene_list:
                elements_to_remove.append(list_of_genes_ta[i])
        for i in elements_to_remove:
            list_of_genes_ta.remove(i)

        list_of_genes = [gene for gene in list_of_genes_ta if gene in set(bulk_df_02['gene_id'])]

        gene_df = pd.DataFrame({'gene_id': list_of_genes})
        df_data = gene_df.merge(bulk_df_02, on='gene_id', how='left')
        df_data = df_data[list_of_conditions]

        zscores_df = df_data.sub(df_data.mean(axis=1), axis=0).div(df_data.std(axis=1), axis=0)

        fig_2 = px.imshow(zscores_df, 
                    y=list_of_genes,
                    labels=dict(x="Conditions", y="Genes", color="z-score"),
                    aspect='auto')
        fig_2.update_layout(
            yaxis=dict(
                tickfont=dict(
                    style="italic",  # Italicizes text
                )
            )
        )

        if(trigger_id == "plot-genes-drop-down-button-02"): 
            fig = fig_1 
        else:
            fig = fig_2

        return fig

#---------------------------------------------        

# copy genes from drop down menu

@callback(
    Output("gene-list-dd-copy-02", "content"),
    Input("gene-list-dd-copy-02", "n_clicks"),
    State("drop-down-genes-02", "value"),
)
def custom_copy(n_clicks, value):
    str_to_return = ""    
    for i in value:
        str_to_return = str_to_return + i + ","
    str_to_return = str_to_return[:-1]
    return str_to_return

#---------------------------------------------

# copy genes from text area

@callback(
    Output("gene-list-text-copy-02", "content"),
    Input("gene-list-text-copy-02", "n_clicks"),
    State("textarea-genes-02", "value"),
)
def custom_copy(n_clicks, value):
    return value

#---------------------------------------------

# export table data as csv

@callback(
    Output("grid-gene-expression-02", "exportDataAsCsv"),
    Input("button-download-csv-02", "n_clicks"),
)
def export_data_as_csv(n_clicks):
    if n_clicks:
        return True
    return False

#---------------------------------------------
# copy genes from table

@callback(
    Output("button-copy-genes-02", "content"),
    Input("button-copy-genes-02", "n_clicks"),
    State("grid-gene-expression-02", "virtualRowData"),
)
def get_virtual_data(nclicks, virtual):
    if virtual is None:
        return ""
    result = [d['gene_id'] for d in virtual]
    return str(result).replace("[","").replace("]","").replace("'","")

#---------------------------------------------

# change page size, no. of rows which are displayed

@callback(
    Output("grid-gene-expression-02", "dashGridOptions"),
    Input("input-page-size-02", "value"),
    State("grid-gene-expression-02", "dashGridOptions"),
)
def update_page_size(page_size, grid_options):
    page_size = 1 if page_size is None else page_size
    grid_options["paginationPageSize"] = page_size
    return grid_options

#---------------------------------------------    

# update column dropdown based on condition selected

@callback(
    Output("drop-down-columns-for-table-02", "options"),
    Output("drop-down-columns-for-table-02", "value"),
    Input("drop-down-condition-for-table-02", "value")
)
def update_item_dropdown(condition):

    first = condition.split("_vs_")[0] 
    first_columns = [col for col in column_names_02 if col.startswith(first)]  

    second = condition.split("_vs_")[1]
    second_columns = [col for col in column_names_02 if col.startswith(second)]
    
    m = []
    for i in first_columns:
        if ('padj' in i.split("_")) or ('log2FC' in i.split("_")):
            m.append(i)
    for i in m:
        first_columns.remove(i)
    
    m = []
    for i in second_columns:
        if ('padj' in i.split("_")) or ('log2FC' in i.split("_")):
            m.append(i)
    for i in m:
        second_columns.remove(i)
    
    all_columns = ['gene_id'] + first_columns + second_columns + [condition+"_log2FC"] + [condition+"_padj"]

    return all_columns, all_columns

#---------------------------------------------    

# callback to update contents of the table on clicking view

@callback(
    Output("grid-gene-expression-02", "columnDefs"),
    Output("grid-gene-expression-02", "rowData"),
    Input("plot-button-table-02", "n_clicks"),
    State("drop-down-columns-for-table-02", "value"),
    State("grid-gene-expression-02", "rowData")
)
def update_grid(clicks, conditions, rowdata):
    global bulk_df_02, column_names_02

    if bulk_df_02 is None:
        return [],[]

    # Take a copy to round of
    table = bulk_df_02.copy()

    # Select columns that do NOT end with '_padj'
    cols_to_round = [col for col in table.columns if not col.endswith(('_padj','gene_id'))]

    # Round only those columns
    table[cols_to_round] = table[cols_to_round].round(2)

    return [{'field': f} for f in conditions], table.to_dict("records")

#---------------------------------------------

@callback(
    Output("bargraph-normalized-gene-expression-02", "figure"),
    Input("plot-button-boxplot-02", "n_clicks"),
    State("drop-down-conditions-for-bargraph-02","value"),
    State("drop-down-genes-for-bargraph-02", "value"),
    State("radio-item-yaxis-scale-02", "value"),
    State("radio-item-yaxis-metric-02", "value"),
)
def update_box_plot(clicks, conditions, genes, radio_value, metric):
    global bulk_df_T_counts_02, bulk_df_T_tpm_02

    if bulk_df_T_tpm_02 is None or bulk_df_T_counts_02 is None:
        return {}

    if metric=="Normalized counts":
        df_transposed = bulk_df_T_counts_02
    elif metric=="TPM (transcripts per million)":
        df_transposed = bulk_df_T_tpm_02

    if type(genes)==str:
        cols = [genes] + ['condition']
    else:
        cols = genes + ['condition']
    df_tmp = df_transposed[cols].copy()

    # This is done to resolve the issue of log(0) = infinity
    df_tmp.replace(0.0, 0.01, inplace=True)

    df_tmp = df_tmp[df_tmp['condition'].isin(conditions)]

    # Create a mapping dictionary
    order_map = {key: i for i, key in enumerate(conditions)}

    # Sort using the mapping
    df_tmp = df_tmp.sort_values(by='condition', key=lambda x: x.map(order_map))

    figure = px.box(df_tmp,color='condition', labels=dict(variable="genes", value="expression"))
    figure.update_traces(boxpoints='all', 
                         jitter=0.3, 
                         pointpos=0.0,
                         marker=dict(opacity=1, size=10),
                         hoverinfo='skip', 
                         hovertemplate=None)
    figure.update_layout(
        #modebar_remove=['select', 'lasso'],
        legend={
            'x': 0.3,  # Horizontal position (0 to 1)
            'y': 1,  # Vertical position (0 to 1)
            'xanchor': 'left',  # Horizontal anchor ('left', 'center', 'right')
            'yanchor': 'bottom',    # Vertical anchor ('top', 'middle', 'bottom')
            'orientation': 'h' 
        },
        #autosize=True,
        plot_bgcolor='#FAF9F6',  # White background
        xaxis=dict(
            linecolor='black',  # Black x-axis
            gridcolor='lightgray',  # Light gray grid lines
            tickfont=dict(
                style='italic',  # Italicizes text
            )
        ),
        yaxis=dict(
            linecolor='black',  # Black y-axis
            gridcolor='lightgray',  # Light gray grid lines
        )

    )
    if(radio_value=='Log'):
        figure.update_yaxes(type='log')
    return figure

#---------------------------------------------

# copy list of genes in drop down

@callback(
    Output("gene-list-dd-copy-boxplot-02", "content"),
    Input("gene-list-dd-copy-boxplot-02", "n_clicks"),
    State("drop-down-genes-for-bargraph-02", "value"),
)
def custom_copy_list(n_clicks, value):
    str_to_return = ""    
    for i in value:
        str_to_return = str_to_return + i + ","
    str_to_return = str_to_return[:-1]
    return str_to_return

#---------------------------------------------