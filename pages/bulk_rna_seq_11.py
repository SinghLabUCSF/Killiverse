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
from scipy.stats import linregress
import gcsfs

pd.set_option('future.no_silent_downcasting', True) 

dash.register_page(__name__, title="Ageing hallmarks exhibit organ-specific temporal signatures")

bulk_df_counts_11 = None
bulk_df_tpm_11 = None
bulk_df_11_rho_pval = None

custom_colors = (
    px.colors.qualitative.Plotly + 
    px.colors.qualitative.Vivid +
    px.colors.qualitative.Set3 + 
    px.colors.qualitative.Pastel + 
    px.colors.qualitative.Dark24   
)  


with open('./assets/study_11/genes_mouse.json', 'r') as f:
    gene_list_11 = json.load(f)

import ast

# SET code for the study
code = "11"

with open("./assets/study_11/dropdown_default_11.txt") as f:
    data = ast.literal_eval(f.read())

x = data[code]

#--------------------------------------------------------------------------------

summary = dbc.Tab(label='Summary', children=[
    html.Div([
        html.Br(),
        dcc.Markdown(x['summary']['abstract']),
        html.A("DOI: " + x['summary']['doi'], 
               href= x['summary']['link_to_publication'], 
               target="_blank"),
        html.Br(),
        html.A("GEO: " + x['summary']['dataset_id'], 
               href=x['summary']['link_to_dataset'], 
               target="_blank"),
    ])
])

#--------------------------------------------------------------------------------

heatmap = dbc.Tab(label='Heatmap', children=[
            html.Div([
                dbc.Row([
                    dbc.Col([
                        dcc.Graph(id="heatmap-normalized-gene-expression-11",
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
                            x['heatmap']['list_of_conditions'],
                            x['heatmap']['list_of_conditions_default_value'],
                            id="drop-down-conditions-11",
                            multi=True,  
                            placeholder="Select conditions"),
                        html.Br(),
                        "Select genes",
                        dcc.Dropdown(
                            gene_list_11,
                            #["Abt1", "Abtb1", "Abtb2"],
                            x['heatmap']['list_of_genes_default_value'],
                            id="drop-down-genes-11",
                            multi=True,
                            placeholder="Select genes"),
                        html.Div(style={"height": "10px"}),
                        dbc.Row([
                            dbc.Col(dcc.Clipboard(
                                id="gene-list-dd-copy-11", 
                                style={"fontSize":20}), width=1),
                            dbc.Col(html.Button("Plot", 
                                id="plot-genes-drop-down-button-11", 
                                n_clicks=0)),
                        ]),
                 
                        html.H3(html.Center("or")),
                
                        "Paste genes as CSV",
                        dcc.Textarea(
                            id="textarea-genes-11",
                            value='',
                            style={'width': '100%', 'height': 200}),
                        html.Div(style={"height": "5px"}),
                        dbc.Row([
                            dbc.Col(dcc.Clipboard(
                                id="gene-list-text-copy-11", 
                                style={"fontSize":20}), width=1),
                            dbc.Col(html.Button("Plot", 
                                   id="plot-genes-text-area-button-11", 
                                   n_clicks=0)),
                        ])
                    ])
                ])
            ])
        ])

#--------------------------------------------------------------------------------

linegraph = dbc.Tab(label='Line graph', children=[
            html.Div([
                dbc.Row([
                    dbc.Col([
                        dcc.Graph(id="lg-normalized-gene-expression-11",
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
                           # ['all', 'm', 'f', 'Heart', 'Kidney', 'WBC', 'Skin', 'BAT', 'Bone', 'Lung', 'GAT', 'Pancreas', 'SCAT', 'Small', 'Liver', 'MAT', 'Marrow', 'Brain', 'Limb', 'Spleen', 'Heart_m', 'Heart_f', 'Kidney_m', 'Kidney_f', 'WBC_m', 'WBC_f', 'Skin_m', 'Skin_f', 'BAT_m', 'BAT_f', 'Bone_m', 'Bone_f', 'Lung_m', 'Lung_f', 'GAT_m', 'GAT_f', 'Pancreas_m', 'Pancreas_f', 'SCAT_m', 'SCAT_f', 'Small_m', 'Small_f', 'Liver_m', 'Liver_f', 'MAT_m', 'MAT_f', 'Marrow_m', 'Marrow_f', 'Brain_m', 'Brain_f', 'Limb_m', 'Limb_f', 'Spleen_m', 'Spleen_f'],
                           # ['Limb_m', 'Limb_f', 'Spleen_m', 'Spleen_f'],
                            x['linegraph']['list_of_conditions'],
                            x['linegraph']['list_of_conditions_default_value'],
                            id="lg-drop-down-conditions-11",
                            multi=True,  
                            placeholder="Select conditions"),
                        html.Br(),
                        "Select genes",
                        dcc.Dropdown(
                            gene_list_11,
                            x['linegraph']['list_of_genes_default_value'],
                            id="lg-drop-down-genes-11",
                            multi=True,
                            placeholder="Select genes"),
                        html.Div(style={"height": "10px"}),
                        dbc.Row([
                            dbc.Col(dcc.Clipboard(
                                id="lg-gene-list-dd-copy-11", 
                                style={"fontSize":20}), width=1),
                        ]),
                        html.Br(),
                        "Scale",
                        dcc.RadioItems(
                            ['Linear', 'Log'], 
                            'Linear', 
                            id="lg-radio-item-yaxis-scale-11",
                        ),
                        html.Br(),
                        "Gene expression metric",
                        dcc.RadioItems(
                            ['Normalized counts'], 
                            'Normalized counts', 
                            id="lg-radio-item-yaxis-metric-11",
                        ),
                        html.Div(style={"height": "10px"}),
                        dbc.Col(html.Button("Plot", 
                                id="lg-plot-genes-drop-down-button-11", 
                                n_clicks=0)),
                        html.Br(),
                        dag.AgGrid(
                            id="grid-slope-pval-11",
                            rowData=[],
                            columnDefs=[],
                            defaultColDef={"resizable": True, "sortable": True, "filter": True},
                            columnSize="responsiveSizeToFit",
                            csvExportParams={"fileName": "killiverse_data.csv", },
                            dashGridOptions={
                                "pagination": True, 
                                "paginationPageSizeSelector": False, 
                                "animateRows": False,
                                "rowSelection":"multiple",
                                "skipHeaderOnAutoSize": True,
                                "enableClipboard": True,
                                "enableRangeSelection": True,
                            },
                            style={'height': '35vh'}
                        ),
                        html.Div(style={"height": "10px"}),
                        html.Button("Download CSV", id="button-download-slope-11", n_clicks=0),
                    ])
                ])
            ])
        ])

#--------------------------------------------------------------------------------

box_plot = dbc.Tab(label='Box plot', children=[
    html.Div([
        dbc.Row([
            dbc.Col([
                dcc.Graph(id="bargraph-normalized-gene-expression-11",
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
                    x['boxplot']['list_of_conditions'],
                    x['boxplot']['list_of_conditions_default_value'],
                    clearable=False, 
                    multi=True,
                    id="drop-down-conditions-for-bargraph-11",
                ),
                html.Br(),
                "Select genes",
                dcc.Dropdown(
                    gene_list_11,
                    x['boxplot']['list_of_genes_default_value'],
                    multi=True,
                    id="drop-down-genes-for-bargraph-11",
                ),
                html.Div(style={"height": "10px"}),
                dcc.Clipboard(
                    id="gene-list-dd-copy-boxplot-11", 
                    style={"fontSize":20}
                ),
                html.Br(),
                "Scale",
                dcc.RadioItems(
                    ['Linear', 'Log'], 
                    'Linear', 
                    id="radio-item-yaxis-scale-11",
                ),
                html.Br(),
                "Gene expression metric",
                dcc.RadioItems(
                    ['Normalized counts'], 
                    'Normalized counts', 
                    id="radio-item-yaxis-metric-11",
                ),
                html.Div(style={"height": "10px"}),
                html.Button("Plot", 
                        id="plot-button-boxplot-11", 
                        n_clicks=0)
            ])
        ])
    ])
]) 

#--------------------------------------------------------------------------------

table = dbc.Tab(label='Table', children=[
    html.Div([
        dbc.Row([
            dbc.Col([
                html.Br(),
                "Enter no. of records per page ",
                dcc.Input(id="input-page-size-11", type="number", min=1, max=200, value=20, debounce=True),
                dag.AgGrid(
                    id="grid-gene-expression-11",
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
                #html.Button("Download CSV", id="button-download-csv-11", n_clicks=0),
                html.Div(style={"height": "10px"}),
                dbc.Row([
                    dbc.Col(html.Button("Download as CSV", 
                        id="button-download-csv-11", 
                        n_clicks=0), width=1),
                    "Copy genes",
                    dbc.Col( 
                        dcc.Clipboard(
                        id="button-copy-genes-11", 
                        style={"fontSize":20}), 
                        ),
                ]),
            ], width=9),
            dbc.Col([
                html.Br(),
                html.Br(),
                "Select a condition",
                dcc.Dropdown(
                 #  ['all', 'm', 'f', 'Heart', 'Kidney', 'WBC', 'Skin', 'BAT', 'Bone', 'Lung', 'GAT', 'Pancreas', 'SCAT', 'Small', 'Liver', 'MAT', 'Marrow', 'Brain', 'Limb', 'Spleen', 'Heart_m', 'Heart_f', 'Kidney_m', 'Kidney_f', 'WBC_m', 'WBC_f', 'Skin_m', 'Skin_f', 'BAT_m', 'BAT_f', 'Bone_m', 'Bone_f', 'Lung_m', 'Lung_f', 'GAT_m', 'GAT_f', 'Pancreas_m', 'Pancreas_f', 'SCAT_m', 'SCAT_f', 'Small_m', 'Small_f', 'Liver_m', 'Liver_f', 'MAT_m', 'MAT_f', 'Marrow_m', 'Marrow_f', 'Brain_m', 'Brain_f', 'Limb_m', 'Limb_f', 'Spleen_m', 'Spleen_f'],
                 #   ['all', 'm', 'f', 'Heart', 'Kidney', 'WBC', 'Skin', 'BAT', 'Bone'],
                    x['table']['list_of_conditions'],
                    x['table']['list_of_conditions_default_value'],
                    clearable=False,
                    multi=True,
                    id="drop-down-condition-for-table-11"
                ),
                html.Div(style={"height": "10px"}),
                html.Button("View", 
                    id="plot-button-table-11", 
                    n_clicks=0),
            ]),
        ])
    ])       
])

#--------------------------------------------------------------------------------

layout = html.Div(id="layout-11", children=[
            dcc.Store(id="store-flag-11", data=[{"completed": False}]),    
            html.Br(style={"margin": "0", "padding": "0"}),
            dbc.Tabs([
                summary,
                linegraph,
                heatmap,
                table,
                box_plot
            ]),
            html.Br(),
            html.Br()
        ])

#--------------------------------------------------------------------------------

@callback(
    [Output("store-flag-11", "data")],
    Input("layout-11", "id"), 
    [State("store-flag-11", "data")]
)
def load_file(layout_id, flag_data):
    global bulk_df_counts_11, bulk_df_tpm_11, bulk_df_11_rho_pval


    if (bulk_df_counts_11 is None or bulk_df_11_rho_pval is None):
            
            path_parquet = "gs://killiverse_data/study_11/sample_tissue_age_sex_norm_counts.parquet" 
            bulk_df_counts_11 = pd.read_parquet(path_parquet, filesystem=gcsfs.GCSFileSystem())
            
            path_parquet = "gs://killiverse_data/study_11/gene_id_rho_pval_pval_adj_norm_counts_replace.parquet" 
            bulk_df_11_rho_pval = pd.read_parquet(path_parquet, filesystem=gcsfs.GCSFileSystem())

            flag_data=[{"completed":True}]

            
            return flag_data
    
    return flag_data

#--------------------------------------------------------------------------------

@callback(
        Output("heatmap-normalized-gene-expression-11", "figure"), 
        [Input("plot-genes-drop-down-button-11", "n_clicks"), Input("plot-genes-text-area-button-11", "n_clicks")],
        [State("drop-down-conditions-11", "value"), State("drop-down-genes-11", "value"), State("textarea-genes-11", "value")]
)
def update_heatmap(clicks_dd, clicks_ta, list_of_conditions, list_of_genes_dd, list_of_genes_ta):
   
    global bulk_df_counts_11
    if bulk_df_counts_11 is None:
        return px.imshow(np.array([[]]))
    else:
        trigger_id = ctx.triggered_id
        df = bulk_df_counts_11.copy()
        df = df.drop(columns=['age','sex','tissue','tissue_sex_age','sample'])
        df = df.T.reset_index()
        df = df.rename(columns={'index': 'gene_id'})
        df = df.set_index('gene_id')
        df.columns = df.loc['tissue_sex_age_sample']
        df = df.drop('tissue_sex_age_sample')
        # sort by gene_id
        df = df.sort_values('gene_id', key=lambda x: x.str.lower())
      
        # gene from drop down
        list_of_genes = [gene for gene in list_of_genes_dd if gene in set(df.index)]

        gene_df = pd.DataFrame({'gene_id': list_of_genes})
        df_data = gene_df.merge(df, on='gene_id', how='left')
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
            if list_of_genes_ta[i] not in gene_list_11:
                elements_to_remove.append(list_of_genes_ta[i])
        for i in elements_to_remove:
            list_of_genes_ta.remove(i)

        list_of_genes = [gene for gene in list_of_genes_ta if gene in set(df.index)]
      
        gene_df = pd.DataFrame({'gene_id': list_of_genes})
        df_data = gene_df.merge(df, on='gene_id', how='left')
        df_data = df_data[list_of_conditions]

        zscores_df = df_data.sub(df_data.mean(axis=1), axis=0).div(df_data.std(axis=1), axis=0)
        
        fig_2 = px.imshow(zscores_df, 
                    y=list_of_genes,
                    labels=dict(x="Conditions", y="Genes", color="z-score"),
                    aspect='auto')
        fig_2.update_layout(
            yaxis=dict(
                tickfont=dict(
                    style="italic", 
                )
            )
        )
        
        if(trigger_id == "plot-genes-drop-down-button-11"): 
            fig = fig_1 
        else:
            fig = fig_2

        return fig
    
@callback(
    Output("lg-gene-list-dd-copy-11", "content"),
    Input("lg-gene-list-dd-copy-11", "n_clicks"),
    State("lg-drop-down-genes-11", "value"),
)
def custom_copy(n_clicks, value):
    str_to_return = ""    
    for i in value:
        str_to_return = str_to_return + i + ","
    str_to_return = str_to_return[:-1]
    return str_to_return

@callback(
    Output("gene-list-text-copy-11", "content"),
    Input("gene-list-text-copy-11", "n_clicks"),
    State("textarea-genes-11", "value"),
)
def custom_copy(n_clicks, value):
    return value

#--------------------------------------------------------------------------------
 
@callback(
        Output("lg-normalized-gene-expression-11", "figure"),
        Output("grid-slope-pval-11", "columnDefs"),
        Output("grid-slope-pval-11", "rowData"),
        [Input("lg-plot-genes-drop-down-button-11", "n_clicks")],
        [State("lg-drop-down-conditions-11", "value"), 
        State("lg-drop-down-genes-11", "value"), 
        State("lg-radio-item-yaxis-metric-11","value"),
        State("lg-radio-item-yaxis-scale-11","value")]
)
def update_lg(clicks_dd, list_of_conditions, list_of_genes_dd, gene_count_metric, scale):
    global bulk_df_counts_11, bulk_df_tpm_11
    if (gene_count_metric=='Normalized counts'):
        df = bulk_df_counts_11    
    #elif(gene_count_metric=='TPM (transcripts per million)'):
    #    df = bulk_df_tpm_11
    
    if df is None:
        return px.imshow(np.array([[]])),[],[]
    else:
        condition = ['all', 'm', 'f', 'Heart', 'Kidney', 'WBC', 'Skin', 'BAT', 'Bone', 'Lung', 'GAT', 'Pancreas', 'SCAT', 'Small', 'Liver', 'MAT', 'Marrow', 'Brain', 'Limb', 'Spleen', 'Heart_m', 'Heart_f', 'Kidney_m', 'Kidney_f', 'WBC_m', 'WBC_f', 'Skin_m', 'Skin_f', 'BAT_m', 'BAT_f', 'Bone_m', 'Bone_f', 'Lung_m', 'Lung_f', 'GAT_m', 'GAT_f', 'Pancreas_m', 'Pancreas_f', 'SCAT_m', 'SCAT_f', 'Small_m', 'Small_f', 'Liver_m', 'Liver_f', 'MAT_m', 'MAT_f', 'Marrow_m', 'Marrow_f', 'Brain_m', 'Brain_f', 'Limb_m', 'Limb_f', 'Spleen_m', 'Spleen_f']
   
        df_lg = pd.DataFrame(columns=['condition','gene','slope','R²','p-value'])

        #print(df)
    
        if len(list_of_conditions) > 0 and len(list_of_genes_dd) > 0:
            fig = go.Figure(
                    layout=go.Layout(
                        xaxis_title="months post natal",
                        yaxis_title="expression"
                    )
                )
            color_pos = 0
            list_of_genes_dd = [f for f in list_of_genes_dd if f in df.columns]
            for i in list_of_conditions:
                for j in list_of_genes_dd:
                    if(i == condition[0]):        
                        df_filter = df[[j, 'age']]
                    elif(i in condition[1:3]):
                        df_filter = df[df['sex'] == i][[j, 'age']]
                    elif(i in condition[3:21]):
                        df_filter = df[df['tissue'] == i][[j, 'age']]
                    elif(i in condition[21:]):
                        df_filter = df[(df['sex'] == i.split('_')[1]) & (df['tissue'] == i.split('_')[0])][[j, 'age']]
                        #print(df_filter)
                    
                    color_m = custom_colors[color_pos]
                    color_pos = color_pos + 1

                    fig.add_trace(go.Scatter(
                        x=df_filter["age"], 
                        y=df_filter[j], 
                        mode='markers', 
                        name=f"{i}_{j}",
                        opacity=0.7,
                        marker=dict(size=10,color=color_m)
                    ))

                    # To bring order in line chart. See https://plotly.com/python/line-charts/#data-order-in-line-charts
                    df_filter = df_filter.sort_values(by="age")
                    
                    slope, intercept, r_value, p_value, std_err = linregress(df_filter["age"], df_filter[j])

                    y_fit = slope * df_filter["age"] + intercept
                    
                    df_lg.loc[len(df_lg)] = [i, j, round(slope, 2), "{:.2g}".format(r_value**2), "{:.2g}".format(p_value)]

                    fig.add_trace(go.Scatter(
                        x=df_filter["age"],
                        y=y_fit,
                        mode='lines',
                        name=f"{i}_{j}",
                        line=dict(color=color_m)
                    ))

            fig.update_layout(
                plot_bgcolor='#F7F8F9',  # White background
                xaxis=dict(
                    linecolor='black',  # Black x-axis
                    gridcolor='lightgray',  # Light gray grid lines
                ),
                yaxis=dict(
                    linecolor='black',  # Black y-axis
                    gridcolor='lightgray',  # Light gray grid lines
                )  
            )

            if(scale=='Log'):
                fig.update_yaxes(type='log')
            elif(scale=='Linear'):
                fig.update_yaxes(type='linear') 

        return fig, [{'field': f} for f in df_lg.columns], df_lg.to_dict("records")

@callback(
    Output("gene-list-dd-copy-11", "content"),
    Input("gene-list-dd-copy-11", "n_clicks"),
    State("drop-down-genes-11", "value"),
)
def custom_copy(n_clicks, value):
    str_to_return = ""    
    for i in value:
        str_to_return = str_to_return + i + ","
    str_to_return = str_to_return[:-1]
    return str_to_return

@callback(
    Output("grid-slope-pval-11", "exportDataAsCsv"),
    Input("button-download-slope-11", "n_clicks"),
)
def export_data_as_csv(n_clicks):
    if n_clicks:
        return True
    return False

#--------------------------------------------------------------------------------

@callback(
    Output("bargraph-normalized-gene-expression-11", "figure"),
    Input("plot-button-boxplot-11", "n_clicks"),
    [
        State("drop-down-conditions-for-bargraph-11","value"),
        State("drop-down-genes-for-bargraph-11", "value"),
        State("radio-item-yaxis-scale-11", "value"),
        State("radio-item-yaxis-metric-11", "value"),
    ]
)
def update_box_plot(clicks, conditions, genes, radio_value, metric):
    global bulk_df_counts_11, bulk_df_tpm_11
    if metric=="Normalized counts":
        df_transposed = bulk_df_counts_11
    #elif metric=="TPM (transcripts per million)":
    #    df_transposed = bulk_df_tpm_11

    if conditions==None or len(genes)==0 or df_transposed is None:
        return {} 

    if type(genes)==str:
        cols = [genes] + ['tissue_sex_age']
    else:
        cols = genes + ['tissue_sex_age']
        
    # Retain only the genes that are present in df_transposed
    cols = [x for x in cols if x in df_transposed.columns]
    df_tmp = df_transposed[cols].copy()
    
    # This is done to resolve the issue of log(0) = infinity
    df_tmp.replace(0.0, 0.01, inplace=True)

    df_tmp = df_tmp[df_tmp['tissue_sex_age'].isin(conditions)]

    # Create a mapping dictionary
    order_map = {key: i for i, key in enumerate(conditions)}

    # Sort using the mapping
    df_tmp = df_tmp.sort_values(by='tissue_sex_age', key=lambda x: x.map(order_map))


    figure = px.box(df_tmp, color='tissue_sex_age', color_discrete_sequence=custom_colors, labels=dict(variable="genes", value="expression"))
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
        plot_bgcolor='#F7F8F9',  # White background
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
    Output("gene-list-dd-copy-boxplot-11", "content"),
    Input("gene-list-dd-copy-boxplot-11", "n_clicks"),
    State("drop-down-genes-for-bargraph-11", "value"),
)
def custom_copy_list(n_clicks, value):
    str_to_return = ""    
    for i in value:
        str_to_return = str_to_return + i + ","
    str_to_return = str_to_return[:-1]
    return str_to_return

#--------------------------------------------------------------------------------

@callback(
    Output("grid-gene-expression-11", "columnDefs"),
    Output("grid-gene-expression-11", "rowData"),
    Input("plot-button-table-11", "n_clicks"),
    State("drop-down-condition-for-table-11","value")
)
def update_grid(clicks, conditions):
    # column headers are gene_id, rho_, pval_*, pval_adj_*. This was generated by performing 
    # spearmans correlation followed by FDR coorection on normalized counts.
    # This is used in table
    global bulk_df_11_rho_pval
    if bulk_df_11_rho_pval is None:
        return [],[]
    else:
        new_list = [prefix + x for x in conditions for prefix in ['rho_', 'pval_adj_']]
        new_list.insert(0, 'gene_id') 
        return [{'field': f} for f in new_list], bulk_df_11_rho_pval.to_dict("records")
   
@callback(
    Output("grid-gene-expression-11", "exportDataAsCsv"),
    Input("button-download-csv-11", "n_clicks"),
)
def export_data_as_csv(n_clicks):
    if n_clicks:
        return True
    return False

@callback(
    Output("grid-gene-expression-11", "dashGridOptions"),
    Input("input-page-size-11", "value"),
    State("grid-gene-expression-11", "dashGridOptions"),
)
def update_page_size(page_size, grid_options):
    page_size = 1 if page_size is None else page_size
    grid_options["paginationPageSize"] = page_size
    return grid_options

@callback(
    Output("button-copy-genes-11", "content"),
    Input("button-copy-genes-11", "n_clicks"),
    State("grid-gene-expression-11", "virtualRowData"),
)
def get_virtual_data(nclicks, virtual):
    if virtual is None:
        return ""
    result = [d['gene_id'] for d in virtual]
    return str(result).replace("[","").replace("]","").replace("'","")

#--------------------------------------------------------------------------------
