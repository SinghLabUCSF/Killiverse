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
from google.cloud import storage
import ast
import gcsfs

pd.set_option('future.no_silent_downcasting', True) 

dash.register_page(__name__, title="Ageing hallmarks exhibit organ-specific temporal signatures")

bulk_df_counts_12 = None
bulk_df_tpm_12 = None
bulk_df_12_rho_pval = None

custom_colors = (
    px.colors.qualitative.Plotly + 
    px.colors.qualitative.Vivid +
    px.colors.qualitative.Set3 + 
    px.colors.qualitative.Pastel + 
    px.colors.qualitative.Dark24   
)  

# SET code for the study
code = "12"

column_names_12 = []

with open('./assets/study_12/genes_human.json', 'r') as f:
    gene_list_12 = json.load(f)

with open("./assets/study_12/dropdown_default_12.txt") as f:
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
                        dcc.Graph(id="heatmap-normalized-gene-expression-12",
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
                            id="drop-down-conditions-12",
                            multi=True,  
                            placeholder="Select conditions"),
                        html.Br(),
                        "Select genes",
                        dcc.Dropdown(
                            gene_list_12,
                            x['heatmap']['list_of_genes_default_value'],
                            id="drop-down-genes-12",
                            multi=True,
                            placeholder="Select genes"),
                        html.Div(style={"height": "10px"}),
                        dbc.Row([
                            dbc.Col(dcc.Clipboard(
                                id="gene-list-dd-copy-12", 
                                style={"fontSize":20}), width=1),
                            dbc.Col(html.Button("Plot", 
                                id="plot-genes-drop-down-button-12", 
                                n_clicks=0)),
                        ]),
                 
                        html.H3(html.Center("or")),
                
                        "Paste genes as CSV",
                        dcc.Textarea(
                            id="textarea-genes-12",
                            value='',
                            style={'width': '100%', 'height': 200}),
                        html.Div(style={"height": "5px"}),
                        dbc.Row([
                            dbc.Col(dcc.Clipboard(
                                id="gene-list-text-copy-12", 
                                style={"fontSize":20}), width=1),
                            dbc.Col(html.Button("Plot", 
                                   id="plot-genes-text-area-button-12", 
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
                        dcc.Graph(id="lg-normalized-gene-expression-12",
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
                            x['linegraph']['list_of_conditions'],
                            x['linegraph']['list_of_conditions_default_value'],
                            id="lg-drop-down-conditions-12",
                            multi=True,  
                            placeholder="Select conditions"),
                        html.Br(),
                        "Select genes",
                        dcc.Dropdown(
                            gene_list_12,
                            x['linegraph']['list_of_genes_default_value'],
                            id="lg-drop-down-genes-12",
                            multi=True,
                            placeholder="Select genes"),
                        html.Div(style={"height": "10px"}),
                        dbc.Row([
                            dbc.Col(dcc.Clipboard(
                                id="lg-gene-list-dd-copy-12", 
                                style={"fontSize":20}), width=1),
                        ]),
                        html.Br(), 
                        "Scale",
                        dcc.RadioItems(
                            ['Linear', 'Log'], 
                            'Linear', 
                            id="lg-radio-item-yaxis-scale-12",
                        ),
                        html.Br(),
                        "Gene expression metric",
                        dcc.RadioItems(
                            ['Normalized counts', 'TPM (transcripts per million)'], 
                            'Normalized counts', 
                            id="lg-radio-item-yaxis-metric-12",
                        ),
                        html.Div(style={"height": "10px"}),
                        dbc.Col(html.Button("Plot", 
                                id="lg-plot-genes-drop-down-button-12", 
                                n_clicks=0)),
                        html.Br(),
                        dag.AgGrid(
                            id="grid-slope-pval-12",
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
                        html.Button("Download CSV", id="button-download-slope-12", n_clicks=0),
                    ])
                ])
            ])
        ])

#--------------------------------------------------------------------------------

box_plot = dbc.Tab(label='Box plot', children=[
    html.Div([
        dbc.Row([
            dbc.Col([
                dcc.Graph(id="bargraph-normalized-gene-expression-12",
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
                    id="drop-down-conditions-for-bargraph-12",
                ),
                html.Br(),
                "Select genes",
                dcc.Dropdown(
                    gene_list_12,
                    x['boxplot']['list_of_genes_default_value'],
                    multi=True,
                    id="drop-down-genes-for-bargraph-12",
                ),
                html.Div(style={"height": "10px"}),
                dcc.Clipboard(
                    id="gene-list-dd-copy-boxplot-12", 
                    style={"fontSize":20}
                ),
                html.Br(),
                "Scale",
                dcc.RadioItems(
                    ['Linear', 'Log'], 
                    'Linear', 
                    id="radio-item-yaxis-scale-12",
                ),
                html.Br(),
                "Gene expression metric",
                dcc.RadioItems(
                    ['Normalized counts', 'TPM (transcripts per million)'], 
                    'Normalized counts', 
                    id="radio-item-yaxis-metric-12",
                ),
                html.Div(style={"height": "10px"}),
                html.Button("Plot", 
                        id="plot-button-boxplot-12", 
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
                dcc.Input(id="input-page-size-12", type="number", min=1, max=200, value=20, debounce=True),
                dag.AgGrid(
                    id="grid-gene-expression-12",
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
                html.Div(style={"height": "10px"}),
                dbc.Row([
                    dbc.Col(html.Button("Download as CSV",
                        id="button-download-csv-12", 
                        n_clicks=0), width=1),
                    "Copy genes",
                    dbc.Col( 
                        dcc.Clipboard(
                        id="button-copy-genes-12", 
                        style={"fontSize":20}), 
                        ),
                ]),
            ], width=9),
            dbc.Col([
                html.Br(),
                html.Br(),
                "Select a condition",
                dcc.Dropdown(
                    x['table']['list_of_conditions'],
                    x['table']['list_of_conditions_default_value'],
                    clearable=False,
                    multi=True,
                    id="drop-down-condition-for-table-12"
                ),
                html.Div(style={"height": "10px"}),
                html.Button("View", 
                    id="plot-button-table-12", 
                    n_clicks=0),
            ]),
        ])
    ])       
])

#--------------------------------------------------------------------------------

layout = html.Div(id="layout-12", children=[
            dcc.Store(id="store-flag-12", data=[{"completed": False}]),    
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
    [Output("store-flag-12", "data")],
    Input("layout-12", "id"), 
    [State("store-flag-12", "data")]
)
def load_file(layout_id, flag_data):
    flag_data=[{"completed":True}]
    return flag_data
    
#--------------------------------------------------------------------------------

@callback(
        Output("heatmap-normalized-gene-expression-12", "figure"), 
        [Input("plot-genes-drop-down-button-12", "n_clicks"), Input("plot-genes-text-area-button-12", "n_clicks")],
        [State("drop-down-conditions-12", "value"), State("drop-down-genes-12", "value"), State("textarea-genes-12", "value")]
)
def update_heatmap(clicks_dd, clicks_ta, list_of_conditions, list_of_genes_dd, list_of_genes_ta):
    
    # genes from text area
    list_of_genes_ta = list_of_genes_ta.replace(" ","")
    list_of_genes_ta = list_of_genes_ta.replace("\n","")
    list_of_genes_ta = list_of_genes_ta.replace("\t","")
    list_of_genes_ta = list_of_genes_ta.split(",")
    list_of_genes_ta = list(dict.fromkeys(list_of_genes_ta))
        
    elements_to_remove = []
    for i in range(len(list_of_genes_ta)):
        if list_of_genes_ta[i] not in gene_list_12:
            elements_to_remove.append(list_of_genes_ta[i])
    for i in elements_to_remove:
        list_of_genes_ta.remove(i)
        
    tissue_list = []
    for i in list_of_conditions:
        tissue_list.append("_".join(i.split("_")[:-2]))
    
    # remove redundant tissue names
    tissue_list = list(set(tissue_list))

    # Start with empty DataFrame
    df = pd.DataFrame()

    if ctx.triggered_id == "plot-genes-drop-down-button-12":
        list_of_genes = list_of_genes_dd
    else:
        list_of_genes = list_of_genes_ta

    for i in tissue_list:
        path_parquet = "gs://killiverse_data/human_gtex/norm_counts_parquet/" + i  + "_norm_counts_df.parquet"

        if ctx.triggered_id == "plot-genes-drop-down-button-12":
            df_i = pd.read_parquet(path_parquet, columns=["SUBJID", "SEX", "AGE"] + list_of_genes, filesystem=gcsfs.GCSFileSystem())
        else:
            df_i = pd.read_parquet(path_parquet, columns=["SUBJID", "SEX", "AGE"] + list_of_genes, filesystem=gcsfs.GCSFileSystem())
        
        # Add new column 'tissue' with tissue name for all rows
        df_i["tissue"] = i

        if df.empty:
            df = df_i.copy()
        else:
            df = pd.concat([df, df_i], ignore_index=True)
    
    df['tissue_sex_age_sample'] = df['tissue'] + '_' + df['SEX'].str.lower() + '_' + df['AGE'].astype(str) + '_' + df.index.astype(str)

    df = df.drop(columns=['AGE','SEX','tissue'])
    df = df.T
    df.index.name = "gene_id"    
    df.columns = df.loc['tissue_sex_age_sample']
    df = df.drop('tissue_sex_age_sample')
        
    # sort by gene_id
    df = df.sort_values('gene_id', key=lambda x: x.str.lower())

    columns = []

    for i in list_of_conditions:
        for j in df.columns.to_list():
            if i == "_".join(j.split("_")[:-2]):
                columns.append(j)

    df = df[columns]

    zscores_df = df.sub(df.mean(axis=1), axis=0).div(df.std(axis=1), axis=0)
     
    fig = px.imshow(zscores_df, 
                    y=list_of_genes,
                    labels=dict(x="Conditions", y="Genes", color="z-score"),
                    aspect='auto')

    fig.update_layout(
            yaxis=dict(
                tickfont=dict(
                    style="italic",  # Italicizes text
                )
            )
        )
       
    return fig
    
@callback(
    Output("gene-list-dd-copy-12", "content"),
    Input("gene-list-dd-copy-12", "n_clicks"),
    State("drop-down-genes-12", "value"),
)
def custom_copy(n_clicks, value):
    str_to_return = ""    
    for i in value:
        str_to_return = str_to_return + i + ","
    str_to_return = str_to_return[:-1]
    return str_to_return

@callback(
    Output("gene-list-text-copy-12", "content"),
    Input("gene-list-text-copy-12", "n_clicks"),
    State("textarea-genes-12", "value"),
)
def custom_copy(n_clicks, value):
    return value

#--------------------------------------------------------------------------------
 
@callback(
        Output("lg-normalized-gene-expression-12", "figure"),
        Output("grid-slope-pval-12", "columnDefs"),
        Output("grid-slope-pval-12", "rowData"),
        [Input("lg-plot-genes-drop-down-button-12", "n_clicks")],
        [State("lg-drop-down-conditions-12", "value"), 
        State("lg-drop-down-genes-12", "value"), 
        State("lg-radio-item-yaxis-metric-12","value"),
        State("lg-radio-item-yaxis-scale-12","value")]
)
def update_lg(clicks_dd, list_of_conditions, list_of_genes_dd, gene_count_metric, scale):
    
    tissue_list = []
    for i in list_of_conditions:
        if 'male' in i.split("_") or 'female' in i.split("_"):
            tissue_list.append("_".join(i.split("_")[:-1]))
        else:
            tissue_list.append(i)
    
    # remove redundant tissue names
    tissue_list = list(set(tissue_list))

    # Start with empty DataFrame
    merged_df = pd.DataFrame()

    for i in tissue_list:
        if gene_count_metric=="Normalized counts":
            path_parquet = "gs://killiverse_data/human_gtex/norm_counts_parquet/" + i  + "_norm_counts_df.parquet"
            df_i = pd.read_parquet(path_parquet, columns=["SUBJID", "SEX", "AGE"] + list_of_genes_dd, filesystem=gcsfs.GCSFileSystem())
            # Add new column 'tissue' with tissue name for all rows
            df_i["tissue"] = i
            if merged_df.empty:
                merged_df = df_i.copy()
            else:
                merged_df = pd.concat([merged_df, df_i], ignore_index=True)
        elif gene_count_metric=="TPM (transcripts per million)":
            path_parquet = "gs://killiverse_data/human_gtex/tpm_parquet/" + i  + "_tpm_df.parquet"
            df_i = pd.read_parquet(path_parquet, columns=["SUBJID", "SEX", "AGE"] + list_of_genes_dd, filesystem=gcsfs.GCSFileSystem())
            # Add new column 'tissue' with tissue name for all rows
            df_i["tissue"] = i
            if merged_df.empty:
                merged_df = df_i.copy()
            else:
                merged_df = pd.concat([merged_df, df_i], ignore_index=True)

    merged_df['tissue_sex_age'] = merged_df['tissue'] + '_' + merged_df['SEX'].str.lower() + '_' + merged_df['AGE'].astype(str)

    df = merged_df

    #global bulk_df_counts_12, bulk_df_tpm_12
    #if (gene_count_metric=='Normalized counts'):
    #    df = bulk_df_counts_12    
    #elif(gene_count_metric=='TPM (transcripts per million)'):
    #    df = bulk_df_tpm_12

    if df is None:
        return px.imshow(np.array([[]])),[],[]
    else:
        condition_list_full = [d['value'] for d in x['linegraph']['list_of_conditions']]

        #print(condition_list_full)

        df_lg = pd.DataFrame(columns=['condition','gene','slope','R²','p-value'])

        #print(df)
        
        fig = go.Figure(
                    layout=go.Layout(
                        xaxis_title="years",
                        yaxis_title="expression"
                    )
                )

        if len(list_of_conditions) > 0 and len(list_of_genes_dd) > 0:
            
            color_pos = 0
            list_of_genes_dd = [f for f in list_of_genes_dd if f in df.columns]
            for i in list_of_conditions:
                for j in list_of_genes_dd:
                    if 'male' in i.split("_") or 'female' in i.split("_"):
                        df_filter = df[(df['SEX'] == i.split('_')[-1].title()) & (df['tissue'] == '_'.join(i.split('_')[:-1]))][[j, 'AGE']]
                    else:
                        df_filter = df[df['tissue'] == i][[j, 'AGE']]

                    color_m = custom_colors[color_pos]
                    color_pos = color_pos + 1

                    fig.add_trace(go.Scatter(
                        x=df_filter["AGE"], 
                        y=df_filter[j], 
                        mode='markers', 
                        name=f"{i}_{j}",
                        opacity=0.7,
                        marker=dict(size=10,color=color_m)
                    ))
                    
                    # To bring order in line chart. See https://plotly.com/python/line-charts/#data-order-in-line-charts
                    df_filter = df_filter.sort_values(by="AGE")
                    slope, intercept, r_value, p_value, std_err = linregress(df_filter["AGE"], df_filter[j])

                    y_fit = slope * df_filter["AGE"] + intercept
                    
                    df_lg.loc[len(df_lg)] = [i, j, round(slope, 2), "{:.2g}".format(r_value**2), "{:.2g}".format(p_value)]

                    fig.add_trace(go.Scatter(
                        x=df_filter["AGE"],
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
    Output("lg-gene-list-dd-copy-12", "content"),
    Input("lg-gene-list-dd-copy-12", "n_clicks"),
    State("lg-drop-down-genes-12", "value"),
)
def custom_copy(n_clicks, value):
    str_to_return = ""    
    for i in value:
        str_to_return = str_to_return + i + ","
    str_to_return = str_to_return[:-1]
    return str_to_return

@callback(
    Output("grid-slope-pval-12", "exportDataAsCsv"),
    Input("button-download-slope-12", "n_clicks"),
)
def export_data_as_csv(n_clicks):
    if n_clicks:
        return True
    return False

#--------------------------------------------------------------------------------

@callback(
    Output("bargraph-normalized-gene-expression-12", "figure"),
    Input("plot-button-boxplot-12", "n_clicks"),
    [
        State("drop-down-conditions-for-bargraph-12","value"),
        State("drop-down-genes-for-bargraph-12", "value"),
        State("radio-item-yaxis-scale-12", "value"),
        State("radio-item-yaxis-metric-12", "value"),
    ]
)
def update_box_plot(clicks, conditions, genes, radio_value, metric):

    # ['stomach_male_25', 'stomach_male_35', 'stomach_male_45', 'stomach_male_55', 'stomach_male_65', 'stomach_male_75']
    tissue_list = []
    for i in conditions:
        tissue_list.append("_".join(i.split("_")[:-2]))
          
    # remove redundant tissue names
    tissue_list = list(set(tissue_list))

    # Start with empty DataFrame
    merged_df = pd.DataFrame()

    for i in tissue_list:
        if metric=="Normalized counts":
            path_parquet = "gs://killiverse_data/human_gtex/norm_counts_parquet/" + i  + "_norm_counts_df.parquet"
            df_i = pd.read_parquet(path_parquet, columns=["SUBJID", "SEX", "AGE"] + genes, filesystem=gcsfs.GCSFileSystem())
            # Add new column 'tissue' with tissue name for all rows
            df_i["tissue"] = i
            if merged_df.empty:
                merged_df = df_i.copy()
            else:
                merged_df = pd.concat([merged_df, df_i], ignore_index=True)
        elif metric=="TPM (transcripts per million)":
            path_parquet = "gs://killiverse_data/human_gtex/tpm_parquet/" + i  + "_tpm_df.parquet"
            df_i = pd.read_parquet(path_parquet, columns=["SUBJID", "SEX", "AGE"] + genes, filesystem=gcsfs.GCSFileSystem())
            # Add new column 'tissue' with tissue name for all rows
            df_i["tissue"] = i
            if merged_df.empty:
                merged_df = df_i.copy()
            else:
                merged_df = pd.concat([merged_df, df_i], ignore_index=True)


    merged_df['tissue_sex_age'] = merged_df['tissue'] + '_' + merged_df['SEX'].str.lower() + '_' + merged_df['AGE'].astype(str)

    df_transposed = merged_df

    #print(merged_df)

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
    Output("gene-list-dd-copy-boxplot-12", "content"),
    Input("gene-list-dd-copy-boxplot-12", "n_clicks"),
    State("drop-down-genes-for-bargraph-12", "value"),
)
def custom_copy_list(n_clicks, value):
    str_to_return = ""    
    for i in value:
        str_to_return = str_to_return + i + ","
    str_to_return = str_to_return[:-1]
    return str_to_return

#--------------------------------------------------------------------------------
@callback(
    Output("grid-gene-expression-12", "columnDefs"),
    Output("grid-gene-expression-12", "rowData"),
    Input("plot-button-table-12", "n_clicks"),
    State("drop-down-condition-for-table-12","value")
)
def update_grid(clicks, conditions):
    # column headers are gene_id, rho_, pval_*, pval_adj_*. This was generated by performing 
    # spearmans correlation followed by FDR coorection on normalized counts.
    # This is used in table
    df_to_retrieve = []
    for i in conditions:
            df_to_retrieve.append(i + "_gene_id_rho_pval_pval_adj_norm_counts_replace.parquet")
    
    # Start with empty DataFrame
    merged_df = pd.DataFrame()

    for i in df_to_retrieve:
        """
        # old way
        client = storage.Client()
        bucket = client.bucket("killiverse_data")
        blob = bucket.blob("human_gtex/rho_pval_parquet/" + i)
        content = blob.download_as_bytes()  # download as bytes
        df_i = pd.read_parquet(io.BytesIO(content))
        """
        path_parquet = "gs://killiverse_data/human_gtex/rho_pval_replace_nan/" + i 
        df_i = pd.read_parquet(path_parquet, filesystem=gcsfs.GCSFileSystem())
        
        if merged_df.empty:
            merged_df = df_i.copy()  # first iteration
        else:
            merged_df = pd.merge(merged_df, df_i, on='gene_id')  

    if merged_df is None:
        return [],[]
    else:
        new_list = [prefix + x for x in conditions for prefix in ['rho_', 'pval_adj_']]
        new_list.insert(0, 'gene_id') 
        return [{'field': f} for f in new_list], merged_df.to_dict("records")
   
@callback(
    Output("grid-gene-expression-12", "exportDataAsCsv"),
    Input("button-download-csv-12", "n_clicks"),
)
def export_data_as_csv(n_clicks):
    if n_clicks:
        return True
    return False

@callback(
    Output("grid-gene-expression-12", "dashGridOptions"),
    Input("input-page-size-12", "value"),
    State("grid-gene-expression-12", "dashGridOptions"),
)
def update_page_size(page_size, grid_options):
    page_size = 1 if page_size is None else page_size
    grid_options["paginationPageSize"] = page_size
    return grid_options

@callback(
    Output("button-copy-genes-12", "content"),
    Input("button-copy-genes-12", "n_clicks"),
    State("grid-gene-expression-12", "virtualRowData"),
)
def get_virtual_data(nclicks, virtual):
    if virtual is None:
        return ""
    result = [d['gene_id'] for d in virtual]
    return str(result).replace("[","").replace("]","").replace("'","")
#--------------------------------------------------------------------------------
