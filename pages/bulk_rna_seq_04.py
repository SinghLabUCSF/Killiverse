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

dash.register_page(__name__, title="Regulation of life span by the gut microbiota in the short-lived African turquoise killifish")

bulk_df_04 = None

column_names_04 = []

with open('./assets/study_04/column_names.json', 'r') as f:
    column_names_04 = json.load(f)

gene_list_04 = shared.gene_list

#--------------------------------------------------------------------------------

summary = dbc.Tab(label='Summary', children=[
    html.Div([
        html.Br(),
        dcc.Markdown('''
                Gut bacteria occupy the interface between the organism and the external
                environment, contributing to homeostasis and disease. Yet, the causal role of the gut microbiota
                during host aging is largely unexplored. Here, using the African turquoise killifish (_Nothobranchius_ _furzeri_
                ), a naturally short-lived vertebrate, we show that the gut microbiota plays a key role in
                modulating vertebrate life span. Recolonizing the gut of middle-age individuals with bacteria from
                young donors resulted in life span extension and delayed behavioral decline. This intervention
                prevented the decrease in microbial diversity associated with host aging and maintained a younglike
                gut bacterial community, characterized by overrepresentation of the key genera _Exiguobacterium_, _Planococcus_,
                _Propionigenium_ and _Psychrobacter_. Our findings demonstrate that the natural microbial gut community of young individuals can
                causally induce long-lasting beneficial systemic effects that lead to life span extension in a vertebrate model.
            '''),
        html.A("DOI: 10.7554/eLife.27014.001", 
               href="https://elifesciences.org/articles/27014", 
               target="_blank"),
        html.Br(),
        html.A("BioProject: PRJNA379208", 
               href="https://www.ncbi.nlm.nih.gov/bioproject/PRJNA379208", 
               target="_blank"),
    ])
])

volcano_plot = dbc.Tab(label='Volcano plot', children=[   
    html.Div([
        dbc.Row([ 
            dbc.Col([
                dcc.Graph(
                    id="volcano-plot-04",
                    config={
                        'displaylogo': False,
                        'scrollZoom': True,
                        'displayModeBar': True,
                        'modeBarButtonsToRemove':['lasso2d','autoscale2d'],
                        'toImageButtonOptions': {'format': 'svg'}  
                    },
                    style={
                        'height': '90vh'
                    }
                ),
                html.Br(),
                dag.AgGrid(
                    id="grid-gene-expression-volcano-plot-04",
                    rowData=[],
                    columnDefs=[],
                    #columnDefs=[{"field": i} for i in column_names_04],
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
                    [col.replace('_log2FC', '') for col in column_names_04 if col.endswith('_log2FC')],
                    # modify
                    'old_WT_16wk_vs_young_WT_6wk',
                    placeholder="Select an option...",
                    clearable=False, 
                    id="drop-down-condition-04"
                ),
                html.Br(),
                "Select genes",
                dcc.Dropdown(
                    gene_list_04,
                    ["mme","cfap65"],
                    multi=True, 
                    placeholder="Select genes",
                    id="drop-down-genes-volcano-04",
                ),
                dbc.Row([
                    dbc.Col(dcc.Clipboard(
                        id="gene-list-dd-copy-volcano-04", 
                        style={"fontSize":20}), width=1),
                ]),
                html.Br(),
                "Select adjusted p-value",
                dbc.RadioItems(
                    options=[
                        {"label": "p < 0.1", "value": 0.1},
                        {"label": "p < 0.05", "value": 0.05},
                        {"label": "p < 0.01", "value": 0.01},
                        {"label": "p < 0.001", "value": 0.001}],
                    inline=True,
                    value=0.01,
                    id="radio-p-value-04"
                ),

                html.Br(),

                "Select cutoff for log2(fold change)",

                dcc.Slider(0, 6, 0.5,
                    value=2,
                    id="slider-log2fc-04"
                ),

                html.Br(),
                html.Button("Plot", 
                        id="plot-button-volcanoplot-04", 
                        n_clicks=0)

            ])           
        ])
    ])    
])

heatmap = dbc.Tab(label='Heatmap', children=[
            html.Div([
                dbc.Row([
                    dbc.Col([
                        dcc.Graph(id="heatmap-normalized-gene-expression-04",
                            config={
                                'displaylogo': False,
                                'displayModeBar': True,
                                'modeBarButtonsToRemove':['autoscale2d'],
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
                            [col for col in column_names_04 if col.endswith(("_1","_2","_3","_4"))],
                            ["old_WT_16wk_1", "old_WT_16wk_2", "old_WT_16wk_3", "old_WT_16wk_4","young_WT_6wk_1", "young_WT_6wk_2", "young_WT_6wk_3", "young_WT_6wk_4"],
                            id="drop-down-conditions-04",
                            multi=True,  
                            placeholder="Select conditions"),
                        html.Br(),
                        "Select genes",
                        dcc.Dropdown(
                            gene_list_04,
                            ["mme","cfap65"],
                            id="drop-down-genes-04",
                            multi=True,
                            placeholder="Select genes"),
                        html.Div(style={"height": "10px"}),
                        dbc.Row([
                            dbc.Col(dcc.Clipboard(
                                id="gene-list-dd-copy-04", 
                                style={"fontSize":20}), width=1),
                            dbc.Col(html.Button("Plot", 
                                id="plot-genes-drop-down-button-04", 
                                n_clicks=0)),
                        ]),
                 
                        html.H3(html.Center("or")),
                
                        "Paste genes as CSV",
                        dcc.Textarea(
                            id="textarea-genes-04",
                            value='',
                            style={'width': '100%', 'height': 200}),
                        dbc.Row([
                            dbc.Col(dcc.Clipboard(
                                id="gene-list-text-copy-04", 
                                style={"fontSize":20}), width=1),
                            dbc.Col(html.Button("Plot", 
                                   id="plot-genes-text-area-button-04", 
                                   n_clicks=0)),
                        ])
                    ])
                ])
            ])
        ])

table = dbc.Tab(label='Table', children=[
    html.Div([
        dbc.Row([
            dbc.Col([
                html.Br(),
                "Enter no. of records per page ",
                dcc.Input(id="input-page-size-04", type="number", min=1, max=200, value=20, debounce=True),
                dag.AgGrid(
                    id="grid-gene-expression-04",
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
                html.Button("Download CSV", id="button-download-csv-04", n_clicks=0),
            ], width=9),
            dbc.Col([
                html.Br(),
                html.Br(),
                "Select a condition",
                dcc.Dropdown(
                    # modify
                    [col.replace('_log2FC', '') for col in column_names_04 if col.endswith('_log2FC')],
                    "old_WT_16wk_vs_young_WT_6wk",
                    clearable=False,
                    id="drop-down-condition-for-table-04"
                ),
                html.Br(),
                "Select columns",
                dcc.Dropdown(
                    [],
                    [],
                    clearable=False,
                    multi=True,
                    id="drop-down-columns-for-table-04"
                ),
                html.Br(),
                html.Button("View", 
                    id="plot-button-table-04", 
                    n_clicks=0)
            ]),
        ])
    ])       
])

box_plot = dbc.Tab(label='Box plot', children=[
    html.Div([
        dbc.Row([
            dbc.Col([
                dcc.Graph(id="bargraph-normalized-gene-expression-04",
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
                    # modify 
                    ["young_WT_6wk", "old_WT_16wk", "young_microbiota_transfer_16wk", "old_microbiota_transfer_16wk"],
                    ["young_microbiota_transfer_16wk", "old_microbiota_transfer_16wk"],
                    clearable=False, 
                    multi=True,
                    id="drop-down-conditions-for-bargraph-04",
                ),
                html.Br(),
                "Select genes",
                dcc.Dropdown(
                    gene_list_04,
                    ["lyz"],
                    multi=True,
                    id="drop-down-genes-for-bargraph-04",
                ),
                dcc.Clipboard(
                    id="gene-list-dd-copy-boxplot-04", 
                    style={"fontSize":20}
                ),
                html.Br(),
                "Scale",
                dcc.RadioItems(
                    ['Linear', 'Log'], 
                    'Linear', 
                    id="radio-item-yaxis-scale-04",
                ),
                html.Br(),
                "Gene expression metric",
                dcc.RadioItems(
                    ['Raw counts', 'TPM (transcripts per million)'], 
                    'Raw counts', 
                    id="radio-item-yaxis-metric-04",
                ),
                html.Br(),
                html.Button("Plot", 
                        id="plot-button-boxplot-04", 
                        n_clicks=0)
            ])
        ])
    ])
]) 

#--------------------------------------------------------------------------------

layout = html.Div(id="layout-04", children=[
            dcc.Store(id="store-flag-04", data=[{"completed": False}]),    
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

#--------------------------------------------------------------------------------

@callback(
    [Output("store-flag-04", "data")],
    Input("layout-04", "id"), 
    [State("store-flag-04", "data")]
)
def load_file(layout_id, flag_data):
    global bulk_df_04

#    if not flag["running"] and bulk_df_04 is None:
    if bulk_df_04 is None:
            
            bulk_df_04 = pd.read_csv('./assets/study_04/results_modified_PRJNA379208.csv')

            # Identify numeric columns that do NOT end with _padj
            columns_to_round = [
                col for col in bulk_df_04.select_dtypes(include=['number']).columns 
                if not col.endswith('_padj')
            ]

            # Apply rounding to selected numeric columns
            bulk_df_04[columns_to_round] = bulk_df_04[columns_to_round].map(
                lambda x: np.ceil(x * 10) / 10
            )

            """
            # use this to generate column names json
            column_names = bulk_df_04.columns.tolist()
            with open('column_names.json', 'w') as f:
                json.dump(column_names, f)
            """

            flag_data=[{"completed":True}]
            return flag_data
    return flag_data

#--------------------------------------------------------------------------------

@callback(
        Output("volcano-plot-04","figure"), 
    [   
        Input("plot-button-volcanoplot-04", "n_clicks"),
        Input("drop-down-genes-volcano-04","value")
    ],
    [
        State("drop-down-condition-04","value"),
        State("radio-p-value-04","value"),
    #    State("radio-log2fc-04","value")
        State("slider-log2fc-04","value")
    ]
)
def update_volcano_plot(clicks, value_genes, value_drop_down, value_p, value_log2fc):
    global bulk_df_04
    if bulk_df_04 is None:
        return go.Figure()
       # copy bulk_df_02
    
    tmp_df = bulk_df_04.copy()

    #m = value_drop_down.replace("log2FC","padj")
    dd_padj = value_drop_down+"_padj"
    dd_log2FC = value_drop_down+"_log2FC"
    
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
        #modebar_remove=['lasso'],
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
    
@callback(
        Output("drop-down-genes-volcano-04","value"),
        Input("volcano-plot-04","clickData"),
        State("drop-down-genes-volcano-04","value")
)
def add_genes_to_drop_down_volcano(value_clicks, value_drop_down):
    trigger_id = ctx.triggered[0]["prop_id"].split(".")[0]
    if trigger_id == "volcano-plot-04":
        if value_clicks != None:
            item_to_add = value_clicks['points'][0]['hovertext']
            if item_to_add not in value_drop_down:
                value_drop_down.append(item_to_add)
    return value_drop_down

@callback(
        [
         Output("grid-gene-expression-volcano-plot-04", "columnDefs"),
         Output("grid-gene-expression-volcano-plot-04", "rowData")
        ],
        [
         Input("volcano-plot-04", "selectedData"),
         Input("plot-button-volcanoplot-04", "n_clicks"),
        ],
        State("drop-down-condition-04","value")
)
def update_volcano_plot_grid(selected_data, clicks, condition):
    global bulk_df_04
    if bulk_df_04 is None:
        return [],[]
    else:
        first = condition.split("_vs_")[0]
        first_columns = [col for col in bulk_df_04.columns if col.startswith(first) and col.endswith(("_1","_2","_3","_4"))]
      
        second = condition.split("_vs_")[1]
        second_columns = [col for col in bulk_df_04.columns if col.startswith(second) and col.endswith(("_1","_2","_3","_4"))]
   
        all_columns = ['gene_id'] + first_columns + second_columns + [condition+"_log2FC"] + [condition+"_padj"]

        columns = [{"field": i} for i in all_columns]
        
        if(selected_data!=None and len(selected_data['points']) != 0):
            gene_list = [item["hovertext"] for item in selected_data['points'] if item.get("hovertext") is not None]
            filtered_df = bulk_df_04[bulk_df_04['gene_id'].isin(gene_list)]
            rows = filtered_df.to_dict("records")
        elif(selected_data!=None and len(selected_data['points']) == 0):
            rows = []
        elif((selected_data==None)):    
            rows = bulk_df_04.to_dict("records")  # Show all rows if nothing is selected 
            
        return columns, rows   
    
@callback(
    Output("gene-list-dd-copy-volcano-04", "content"),
    Input("gene-list-dd-copy-volcano-04", "n_clicks"),
    State("drop-down-genes-volcano-04", "value"),
)
def custom_copy_list(n_clicks, value):
    str_to_return = ""    
    for i in value:
        str_to_return = str_to_return + i + ","
    str_to_return = str_to_return[:-1]
    return str_to_return

#--------------------------------------------------------------------------------

@callback(
        Output("heatmap-normalized-gene-expression-04", "figure"), 
        [Input("plot-genes-drop-down-button-04", "n_clicks"), Input("plot-genes-text-area-button-04", "n_clicks")],
        [State("drop-down-conditions-04", "value"), State("drop-down-genes-04", "value"), State("textarea-genes-04", "value")]
)
def update_heatmap(clicks_dd, clicks_ta, list_of_conditions, list_of_genes_dd, list_of_genes_ta):
   
    global bulk_df_04
    if bulk_df_04 is None:
        return px.imshow(np.array([[]]))
    else:
        trigger_id = ctx.triggered_id
        
        # gene from drop down
        list_of_genes = [gene for gene in list_of_genes_dd if gene in set(bulk_df_04['gene_id'])]

        gene_df = pd.DataFrame({'gene_id': list_of_genes})
        df_data = gene_df.merge(bulk_df_04, on='gene_id', how='left')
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
            if list_of_genes_ta[i] not in gene_list_04:
                elements_to_remove.append(list_of_genes_ta[i])
        for i in elements_to_remove:
            list_of_genes_ta.remove(i)

        list_of_genes = [gene for gene in list_of_genes_ta if gene in set(bulk_df_04['gene_id'])]
      
        gene_df = pd.DataFrame({'gene_id': list_of_genes})
        df_data = gene_df.merge(bulk_df_04, on='gene_id', how='left')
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
        
        if(trigger_id == "plot-genes-drop-down-button-04"): 
            fig = fig_1 
        else:
            fig = fig_2

        return fig
    
@callback(
    Output("gene-list-dd-copy-04", "content"),
    Input("gene-list-dd-copy-04", "n_clicks"),
    State("drop-down-genes-04", "value"),
)
def custom_copy(n_clicks, value):
    str_to_return = ""    
    for i in value:
        str_to_return = str_to_return + i + ","
    str_to_return = str_to_return[:-1]
    return str_to_return

@callback(
    Output("gene-list-text-copy-04", "content"),
    Input("gene-list-text-copy-04", "n_clicks"),
    State("textarea-genes-04", "value"),
)
def custom_copy(n_clicks, value):
    return value

#--------------------------------------------------------------------------------

@callback(
    Output("grid-gene-expression-04", "exportDataAsCsv"),
    Input("button-download-csv-04", "n_clicks"),
)
def export_data_as_csv(n_clicks):
    if n_clicks:
        return True
    return False

@callback(
    Output("grid-gene-expression-04", "dashGridOptions"),
    Input("input-page-size-04", "value"),
    State("grid-gene-expression-04", "dashGridOptions"),
)
def update_page_size(page_size, grid_options):
    page_size = 1 if page_size is None else page_size
    grid_options["paginationPageSize"] = page_size
    return grid_options

@callback(
    Output("drop-down-columns-for-table-04", "options"),
    Output("drop-down-columns-for-table-04", "value"),
    Input("drop-down-condition-for-table-04", "value")
)
def update_item_dropdown(condition):

    first = condition.split("_vs_")[0]
    first_columns = [col for col in column_names_04 if col.startswith(first) and col.endswith(("_1","_2","_3","_4"))]  

    second = condition.split("_vs_")[1]
    second_columns = [col for col in column_names_04 if col.startswith(second) and col.endswith(("_1","_2","_3","_4"))]

    all_columns = ['gene_id'] + first_columns + second_columns + [condition+"_log2FC"] + [condition+"_padj"]

    return all_columns, all_columns

@callback(
    Output("grid-gene-expression-04", "columnDefs"),
    Output("grid-gene-expression-04", "rowData"),
    Input("plot-button-table-04", "n_clicks"),
    State("drop-down-columns-for-table-04", "value"),
    State("grid-gene-expression-04", "rowData")
)
def update_grid(clicks, conditions, rowdata):
    global bulk_df_04
    global column_names_04
    if bulk_df_04 is not None:
        return [{'field': f} for f in conditions], bulk_df_04.to_dict("records")
    else:
        return [],[]
  
#--------------------------------------------------------------------------------
 
@callback(
    Output("bargraph-normalized-gene-expression-04", "figure"),
    Input("plot-button-boxplot-04", "n_clicks"),
    [
        State("drop-down-conditions-for-bargraph-04","value"),
        State("drop-down-genes-for-bargraph-04", "value"),
        State("radio-item-yaxis-scale-04", "value"),
        State("radio-item-yaxis-metric-04", "value"),
    ]
)
def update_box_plot(clicks, conditions, genes, radio_value, metric):
    # code to generate transpose
    """
    global bulk_df_04
    df_transposed = bulk_df_04.copy()
    df_transposed = df_transposed.set_index('gene_id').T
    df_transposed = df_transposed.reset_index()
    df_transposed.rename(columns={'index': 'condition'}, inplace=True)
    df_transposed['condition'] = df_transposed['condition'].str.replace(r'_\d+$', '', regex=True)
    df_transposed.to_json('df_transposed_04.json', orient='columns')
    """
    if metric=="Raw counts":
        df_transposed = pd.read_json('./assets/study_04/df_transposed_04.json', orient='columns')
    elif metric=="TPM (transcripts per million)":
        df_transposed = pd.read_json('./assets/study_04/df_transposed_tpm_04.json', orient='columns')
        
    if conditions==None or len(genes)==0:
        return {} 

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

@callback(
    Output("gene-list-dd-copy-boxplot-04", "content"),
    Input("gene-list-dd-copy-boxplot-04", "n_clicks"),
    State("drop-down-genes-for-bargraph-04", "value"),
)
def custom_copy_list(n_clicks, value):
    str_to_return = ""    
    for i in value:
        str_to_return = str_to_return + i + ","
    str_to_return = str_to_return[:-1]
    return str_to_return

#--------------------------------------------------------------------------------