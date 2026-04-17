import random
import dash
from dash import Dash, html, dcc, Input, Output, callback, State, ctx, exceptions
import dash_bootstrap_components as dbc
import gcsfs
import pandas as pd
import plotly.express as px
import numpy as np
import plotly.io as pio
import dash_ag_grid as dag
import plotly.graph_objects as go

import scanpy as sc
import scipy.sparse as sp
from scipy.io import mmread
import shared
import json
import ast

dash.register_page(__name__, title="A multi-omic atlas in the African turquoise killifish reveals increased glucocorticoid signaling as a hallmark of brain aging.")

custom_colors = (
    px.colors.qualitative.Plotly + 
    px.colors.qualitative.Vivid +
    px.colors.qualitative.Set3 + 
    px.colors.qualitative.Pastel + 
    px.colors.qualitative.Dark24   
)  

random.seed(40)
random.shuffle(custom_colors)

colorscales = px.colors.named_colorscales()

umap_df_41 = None

# SET code for the study
code = "41"

with open("./assets/study_41/dropdown_default_41.txt") as f:
    data = ast.literal_eval(f.read())

x = data[code]

with open("./assets/study_41/gene_list_41.json", "r") as f:
    gene_list_41 = json.load(f)

summary = dbc.Tab(label="Summary", children=[   
], id="summary-content-41")

umap = dbc.Tab(label="UMAP", children=[
                html.Div([
                    dbc.Row([
                        dbc.Col([
                            dcc.Graph(
                                id="umap-plot-41",
                                style={"height": "90vh"},
                                config={
                                    "scrollZoom": True,
                                    "modeBarButtonsToRemove":["lasso2d","select2d", "autoscale2d"],
                                    "displaylogo": False,
                                    "displayModeBar": True,
                                    "toImageButtonOptions": {"format": "svg"}  
                                },
                            )
                        ], width=9),
                        dbc.Col([
                            html.Br(),
                            html.Br(),
                            "Set marker size",
                            html.Br(),
                            dcc.Slider(1, 10, 1, value=6, marks=None          ,
                                tooltip={"placement": "bottom", "always_visible": True},
                                id="slider-marker-size-umap-41"),
                            html.Hr(),
                            html.Div([
                                html.B(x["list_of_conditions"][0]),
                                dbc.Checklist(
                                    x["umap"]["annotation_list"][x["list_of_conditions"][0]]["options"],
                                    x["umap"]["annotation_list"][x["list_of_conditions"][0]]["values"],
                                    inline=True,
                                    id="checklist-0-41"
                                ),
                                html.B(x["list_of_conditions"][1]),
                                dbc.Checklist(
                                    x["umap"]["annotation_list"][x["list_of_conditions"][1]]["options"],
                                    x["umap"]["annotation_list"][x["list_of_conditions"][1]]["values"],
                                    inline=True,
                                    id="checklist-1-41"
                                ),
                                html.B(x["list_of_conditions"][2]),
                                dbc.Checklist(
                                    x["umap"]["annotation_list"][x["list_of_conditions"][2]]["options"],
                                    x["umap"]["annotation_list"][x["list_of_conditions"][2]]["values"],
                                    inline=True,
                                    id="checklist-2-41"
                                ),
                                html.B(x["list_of_conditions"][3]),
                                dbc.Checklist(
                                    x["umap"]["annotation_list"][x["list_of_conditions"][3]]["options"],
                                    x["umap"]["annotation_list"][x["list_of_conditions"][3]]["values"],
                                    inline=True,
                                    id="checklist-3-41"
                                ),
                            ]),
                            html.Hr(),
                            "Select annotation",
                            dcc.Dropdown(
                                x["list_of_conditions"],
                                x["list_of_conditions"][0],
                                multi=True, 
                                clearable=False, 
                                placeholder="Select condition",
                                id="condition-selector-41"),
                            html.Div(style={"height": "10px"}), 
                            dbc.Row([
                                dbc.Col(html.Button("Plot", 
                                    id="plot-conditions-drop-down-umap-41", 
                                    n_clicks=0)),
                            ]),
                            html.Hr(),
                            "Select color theme",
                            dcc.Dropdown(
                                options=colorscales,
                                value="rainbow",
                                multi=False,
                                clearable=False, 
                                id="colorscale-selector-41",
                            ), 
                            html.Br(),
                            "Select genes",
                            dcc.Dropdown(
                                options=gene_list_41,
                                value=x["umap"]["list_of_genes_default_value_1"],
                                multi=True,
                                clearable=False, 
                                placeholder="Select genes",
                                id="gene-selector-41",
                            ),                        
                            html.Div(style={"height": "10px"}),
                            dbc.Row([
                                dbc.Col(dcc.Clipboard(
                                    id="copy-genes-drop-down-umap-41", 
                                    style={"fontSize":20}), width=1),
                                dbc.Col(html.Button("Plot",
                                    id="plot-genes-drop-down-umap-41",   
                                    n_clicks=0)),
                            ]),
                            html.H3(html.Center("or")),
                            "Paste genes as CSV",
                            dcc.Textarea(
                                id="textarea-genes-umap-41",
                                value="",
                                style={"width": "100%", "height": 200}),
                            html.Div(style={"height": "5px"}),
                            dbc.Row([
                                dbc.Col(dcc.Clipboard(
                                    id="gene-list-text-copy-umap-41", 
                                    style={"fontSize":20}), width=1),
                                dbc.Col(html.Button("Plot", 
                                   id="plot-genes-text-area-button-umap-41", 
                                   n_clicks=0)),
                            ]),
                        ])
                    ])
                ])
            ])

bubbleplot = dbc.Tab(label="Bubble plot", children=[
                html.Div([
                    dbc.Row([
                        dbc.Col([
                            dcc.Graph(
                                id="bubble-plot-41",
                                style={"height": "90vh"},
                                config={
                                    "displaylogo": False,
                                    "modeBarButtonsToRemove":["lasso2d","select2d", "autoscale2d"],
                                    "displayModeBar": True,
                                    "toImageButtonOptions": {"format": "svg"}
                                },
                            )
                        ], width=9),
                        dbc.Col([
                            html.Br(),
                            html.Br(),
                            "Select condition",
                            dcc.Dropdown(
                                options=x["list_of_conditions"],
                                value=x["list_of_conditions"][0],
                                multi=True, 
                                clearable=False, 
                                placeholder="Select condition",
                                id="condition-selector-bubble-plot-41",
                            ),
                            html.Br(),
                            "Add genes",
                            dcc.Dropdown(
                                options=gene_list_41,
                                value=x["bubble_plot"]["list_of_genes_default_value"],
                                multi=True,
                                clearable=False, 
                                placeholder="Select genes",
                                id="gene-selector-bubble-plot-41",
                            ),
                            html.Div(style={"height": "10px"}),
                            dbc.Row([
                                dbc.Col(dcc.Clipboard(
                                    id="gene-list-drop-down-copy-bubble-plot-41", 
                                    style={"fontSize":20}), width=1),
                                dbc.Col(html.Button("Plot",
                                    id="plot-genes-drop-down-bubble-plot-41",   
                                    n_clicks=0)),
                            ]),
                            html.H3(html.Center("or")),
                            "Paste genes as CSV",
                            dcc.Textarea(
                                id="textarea-genes-41",
                                value=",".join(x["bubble_plot"]["list_of_genes_default_value"]),
                                style={"width": "100%", "height": 200}),
                            html.Div(style={"height": "5px"}),
                            dbc.Row([
                                dbc.Col(dcc.Clipboard(
                                    id="gene-list-text-copy-41", 
                                    style={"fontSize":20}), width=1),
                                dbc.Col(html.Button("Plot", 
                                   id="plot-genes-text-area-button-41", 
                                   n_clicks=0)),
                            ]) 
                        ])
                    ])
                ])
            ])

barplot = dbc.Tab(label="Proportion plot", children=[
                html.Div([
                    dbc.Row([
                        dbc.Col([
                            dcc.Graph(
                                id="bar-plot-41",
                                style={"height": "90vh"},
                                config={
                                    "displaylogo": False,
                                    "modeBarButtonsToRemove":["lasso2d","select2d", "autoscale2d"],
                                    "displayModeBar": True,
                                    "toImageButtonOptions": {"format": "svg"}  
                                },
                            )
                        ], width=9),
                        dbc.Col([
                            html.Br(),
                            html.Br(),
                            "Select one variable whose proportions will be shown",
                            dcc.Dropdown(
                                options=x["list_of_conditions"],
                                value=x["list_of_conditions"][0],
                                multi=False,
                                clearable=False, 
                                id="condition-selector-bar-plot-y-41",
                            ),
                            html.Br(),
                            "Select one or more variables to group the data by",
                            dcc.Dropdown(
                                value=x["list_of_conditions"][1:],
                                multi=True, 
                                clearable=False, 
                                placeholder="Select condition",
                                id="condition-selector-bar-plot-x-41",
                            ),
                            html.Br(),
                            dcc.RadioItems(["Counts", "Percent"], 
                                       "Counts",
                                       id="radio-bar-plot-41"),
                            html.Div(style={"height": "10px"}),
                            dbc.Row([
                                dbc.Col(html.Button("Plot", 
                                    id="plot-bar-plot-41", 
                                    n_clicks=0)),
                            ])
                        ])
                    ])
                ])
            ])

table = dbc.Tab(label="Table", children=[
            html.Div([
                dbc.Row([
                    dbc.Col([
                        html.Br(),
                        "Enter no. of records per page ",
                        dcc.Input(
                            id="input-page-size-41", 
                            type="number", 
                            min=1, 
                            value=20, 
                            debounce=True
                        ),
                        html.Div(style={"height": "10px"}),
                        dag.AgGrid(
                            id="grid-gene-expression-41",
                            defaultColDef={"resizable": True, "sortable": True, "filter": True},
                            columnSize="sizeToFit",
                            csvExportParams={"fileName": "Killiverse_gene_expression.csv", },
                            dashGridOptions={"pagination": True, 
                                "paginationPageSizeSelector": False, 
                                "animateRows": False,
                                "rowSelection":"multiple",
                            },
                            style={"height": "75vh"}
                        ),
                        html.Div(style={"height": "10px"}),
                        html.Button("Download CSV", id="button-download-csv-41", n_clicks=0),
                    ], width=9),
                    dbc.Col([
                        html.Br(),
                        html.Br(),
                        "Select conditions",
                        dcc.Dropdown(
                            options=x["list_of_conditions"],
                            value=x["list_of_conditions"][0:2],
                            multi=True,
                            clearable=False,
                            id="drop-down-condition-for-table-41"
                        ),
                        html.Br(),
                        "Select genes",
                        dcc.Dropdown(
                            options=gene_list_41,
                            value=["piezo1"],
                            multi=True,
                            clearable=False, 
                            id="drop-down-genes-for-table-41"
                        ),
                        html.Div(style={"height": "10px"}),
                        dbc.Row([
                            dbc.Col(html.Button("View", 
                                id="plot-genes-button-table-41", 
                                n_clicks=0)),
                        ]),
                    ])
                ])
            ])       
        ])

layout = html.Div(id="layout-41", children=[
            dcc.Store(id="store-flag-41", data=[{"completed": False}]),
            dcc.Store(id="store-checklist-41", data=[{}]),
            html.Div([
                html.Br(style={"margin": "0", "padding": "0"}),
                dbc.Tabs([
                    summary,
                    umap,
                    bubbleplot,
                    barplot,
                    table    
                ])
            ], 
            id="layout-tabs-41"),
            html.Br(),
            html.Br()
        ])

# Load data when user visits this page

@callback(
    Output("store-flag-41", "data"),
    Input("layout-41", "id"), 
    [State("store-flag-41", "data")]
)
def load_file(layout_id, flag_data):
    global umap_df_41, summary, umap, bubbleplot, barplot, table
    if umap_df_41 is None:
            umap_df_41 = pd.read_parquet("./assets/study_41/df_umap_metadata_41.parquet")
            umap_df_41 = umap_df_41.set_index("names") 
            flag_data =[{"completed":True}]
            return flag_data
    return flag_data    

@callback(
    Output("summary-content-41", "children"),
    Input("store-flag-41", "data")
)
def load_summary(flag_data):
    global umap_df_41
    if umap_df_41 is None:
        return 
    else:
        div = html.Div([
        html.Br(),
        dcc.Markdown(x["summary"]["abstract"]),
        html.A("DOI: " + x["summary"]["doi"], 
               href= x["summary"]["link_to_publication"], 
               target="_blank"),
        html.Br(),
        html.A(x["summary"]["dataset_id"], 
               href=x["summary"]["link_to_dataset"], 
               target="_blank"),
        ])
        return div

@callback(
        [Output("grid-gene-expression-41","rowData"),
        Output("grid-gene-expression-41","columnDefs")],
        [Input("plot-genes-button-table-41","n_clicks")],
        [State("drop-down-condition-for-table-41", "value"),
        State("drop-down-genes-for-table-41", "value")],
)
def update_grid(click, conditions, genes):
    global umap_df_41

    if umap_df_41 is None:
        return [],[]
    if(conditions==[]): 
        return [],[]

    #List of genes
    gene_columns = genes

    # Add gene counts to umap_df_41
    path_parquet = "gs://killiverse_data/study_41/df_gene_expression_41.parquet"
    df_gene_expression = pd.read_parquet(
                path_parquet,
                filesystem=gcsfs.GCSFileSystem(),
                columns=gene_columns,
                engine="pyarrow"
    )
    umap_df_41[gene_columns] = df_gene_expression[gene_columns]

    # Group by "condition"
    grouped = umap_df_41.groupby(conditions, observed=False)

    # Calculate number of cells
    number_of_cells = grouped.size().rename("number_of_cells")

    # Compute percentage of cells where each gene is > 0
    gene_percentages = grouped[gene_columns].apply(lambda x: (x > 0).sum() / len(x) * 100).round(2)

    # Compute count of cells where gene > 0
    gene_counts = grouped[gene_columns].apply(lambda x: (x > 0).sum())

    # Compute average expression across cells where the gene is > 0
    gene_avg = grouped[gene_columns].apply(lambda x: x.where(x > 0).mean()).round(2)

    # 0.1e notation for gene_avg columns
    for i in gene_columns:
        gene_avg[i] = gene_avg[i].apply(lambda x: float(f"{x:.2e}"))
    
    # Combine results
    result = pd.concat([number_of_cells, gene_counts, gene_percentages, gene_avg], axis=1).reset_index()

    # Rename columns for better clarity
    result.columns = conditions + ["number_of_cells"] + [f"{gene}_count" for gene in gene_columns] + \
                 [f"{gene}_positive_percent" for gene in gene_columns] + \
                 [f"{gene}_positive_avg" for gene in gene_columns]

    # Remove gene_columns from umap_df_41
    umap_df_41.drop(columns=gene_columns, inplace=True)

    return result.to_dict("records"),[{"field": i} for i in result.columns]
       
@callback(
    Output("grid-gene-expression-41", "exportDataAsCsv"),
    Input("button-download-csv-41", "n_clicks"),
)
def export_data_as_csv(n_clicks):
    if n_clicks:
        return True
    return False

@callback(
    Output("grid-gene-expression-41", "dashGridOptions"),
    Input("input-page-size-41", "value"),
    State("grid-gene-expression-41", "dashGridOptions"),
)
def update_page_size(page_size, grid_options):
    page_size = 1 if page_size is None else page_size
    grid_options["paginationPageSize"] = page_size
    return grid_options

@callback(
    Output("gene-list-drop-down-copy-bubble-plot-41", "content"),
    Input("gene-list-drop-down-copy-bubble-plot-41", "n_clicks"),
    State("gene-selector-bubble-plot-41", "value"),
)
def custom_copy_dd(n_clicks, value):
    str_to_return = ""    
    for i in value:
        str_to_return = str_to_return + i + ","
    str_to_return = str_to_return[:-1]
    return str_to_return

@callback(
    Output("copy-genes-drop-down-umap-41", "content"),
    Input("copy-genes-drop-down-umap-41", "n_clicks"),
    State("gene-selector-41", "value"),
)
def custom_copy_dd(n_clicks, value):
    str_to_return = ""    
    for i in value:
        str_to_return = str_to_return + i + ","
    str_to_return = str_to_return[:-1]
    return str_to_return

@callback(
    Output("gene-list-text-copy-41", "content"),
    Input("gene-list-text-copy-41", "n_clicks"),
    State("textarea-genes-41", "value"),
)
def custom_copy_ta(n_clicks, value):
    return value

@callback(
    Output("gene-list-text-copy-umap-41", "content"),
    Input("gene-list-text-copy-umap-41", "n_clicks"),
    State("textarea-genes-umap-41", "value"),
)
def custom_copy_ta(n_clicks, value):
    return value

@callback(
        [Output("condition-selector-bar-plot-x-41", "options"),
        Output("condition-selector-bar-plot-x-41", "value")],
        Input("condition-selector-bar-plot-y-41", "value")
)
def update_dd(y_value):
    list_of_conditions=x["list_of_conditions"].copy()

    if y_value in list_of_conditions:
        list_of_conditions = [c for c in list_of_conditions if c != y_value]  # Create a new list excluding x_value
    
    return list_of_conditions, list_of_conditions[0]
    
@callback(
        Output("bar-plot-41","figure"),
        [Input("plot-bar-plot-41","n_clicks")],
        [State("condition-selector-bar-plot-x-41", "value"),
        State("condition-selector-bar-plot-y-41", "value"),
        State("radio-bar-plot-41", "value")],
        prevent_initial_call=True
)
def update_bar_plot(clicks, x_value, y_value, radio_value):
    global umap_df_41
    if umap_df_41 is None:
        return px.scatter() 
   
    if type(x_value) == str:
        tmp = x_value
        x_value = [tmp]

    df_for_bar_plot = (
        umap_df_41
        .groupby(x_value + [y_value], observed=False)
        .size()
        .reset_index(name="Counts")  # Rename the count column
    )
   
    # Compute the total count per conditionA
    total_counts_per_conditionx = df_for_bar_plot.groupby(x_value, observed=False)["Counts"].transform("sum")

    df_for_bar_plot["annotation"] = df_for_bar_plot[x_value].agg("-".join, axis=1)
    
    # Compute the percentage within each conditionA group
    df_for_bar_plot["Percent"] = (df_for_bar_plot["Counts"] / total_counts_per_conditionx) * 100
    df_for_bar_plot["Percent"] = df_for_bar_plot["Percent"].round(2)
    
    fig_1 = px.bar(df_for_bar_plot, x="annotation", y="Percent", color=y_value, 
                 color_discrete_sequence=custom_colors)
    fig_2 = px.bar(df_for_bar_plot, x="annotation", y="Counts", color=y_value, 
                 color_discrete_sequence=custom_colors)
    
    fig_1.update_layout(
                plot_bgcolor="#F7F8F9",  # White background
                xaxis=dict(
                    linecolor="black",  # Black x-axis
                    gridcolor="lightgray",  # Light gray grid lines
                ),
                yaxis=dict(
                    linecolor="black",  # Black y-axis
                    gridcolor="lightgray",  # Light gray grid lines
                )  
            )
    
    fig_2.update_layout(
                plot_bgcolor="#F7F8F9",  # White background
                xaxis=dict(
                    linecolor="black",  # Black x-axis
                    gridcolor="lightgray",  # Light gray grid lines
                ),
                yaxis=dict(
                    linecolor="black",  # Black y-axis
                    gridcolor="lightgray",  # Light gray grid lines
                )  
            )

    if (radio_value=="Percent"):
        return fig_1
    else:
        return fig_2                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          
        
@callback(
        Output("bubble-plot-41","figure"),
        [Input("plot-genes-drop-down-bubble-plot-41", "n_clicks"),
         Input("plot-genes-text-area-button-41", "n_clicks")],
        [State("condition-selector-bubble-plot-41", "value"), 
         State("gene-selector-bubble-plot-41", "value"),
         State("textarea-genes-41", "value")],
        prevent_initial_call=True
)
def update_bubbleplot(nclciks_dd, nclciks_ta, condition, dd_genes, ta_value):

    global umap_df_41

    if umap_df_41 is None:
        return px.scatter() 
        
    trigger_id = ctx.triggered_id
    
    if type(condition) == str:
        tmp = condition
        condition = [tmp]

    if len(condition) > 1:
        umap_df_41["annotation"] = umap_df_41[condition].agg("-".join, axis=1)
    elif len(condition)==1:
        umap_df_41["annotation"] = umap_df_41[condition]

    conditions = umap_df_41["annotation"].unique()
    
    if(trigger_id=="plot-genes-drop-down-bubble-plot-41"):

        # Add gene counts to umap_df_41
        path_parquet = "gs://killiverse_data/study_41/df_gene_expression_41.parquet"
        df_gene_expression = pd.read_parquet(
                    path_parquet,
                    filesystem=gcsfs.GCSFileSystem(),
                    columns=dd_genes,
                    engine="pyarrow"
        )

        umap_df_41[dd_genes] = df_gene_expression[dd_genes]
 
        dd_df = pd.DataFrame(
            [
                (
                    g, 
                    c, 
                    (umap_df_41.loc[umap_df_41["annotation"] == c, g] > 0).sum() / (umap_df_41["annotation"] == c).sum(),
                    umap_df_41.loc[(umap_df_41["annotation"] == c) & (umap_df_41[g] > 0), g].mean()
                ) 
                for g in dd_genes for c in conditions
            ], 
            columns=["Gene", "Condition", "Size", "Expression"]
        )

        # Creating the bubble chart
        dd_fig = px.scatter(
                    dd_df,
                    x="Gene", 
                    y="Condition",
                    size="Size",  
                    color="Expression",
                    opacity=0.6)

        # Adjust layout for better readability
        dd_fig.update_traces(marker=dict(sizemode="area"))  # Ensure equal sizes

        dd_fig.update_layout(
            xaxis=dict(
                tickfont=dict(
                    style="italic",  # Italicizes text
                )
            )
        )
        dd_fig.update_layout(
                    plot_bgcolor="#F7F8F9",  # White background
                    xaxis=dict(
                        linecolor="black",  # Black x-axis
                        gridcolor="lightgray",  # Light gray grid lines
                    ),
                    yaxis=dict(
                        linecolor="black",  # Black y-axis
                        gridcolor="lightgray",  # Light gray grid lines
                    )  
                )
        umap_df_41.drop(columns=dd_genes, inplace=True)
        return dd_fig
    else:

        ta_genes = ta_value
        ta_genes = ta_genes.replace(" ","")
        ta_genes = ta_genes.replace("\n","")
        ta_genes = ta_genes.replace("\t","")
        ta_genes = ta_genes.split(",")
        ta_genes = list(dict.fromkeys(ta_genes))
        
        elements_to_remove = []
        for i in range(len(ta_genes)):
            if ta_genes[i] not in gene_list_41:
                elements_to_remove.append(ta_genes[i])
        for i in elements_to_remove:
            ta_genes.remove(i)
            
        # Add gene counts to umap_df_41
        path_parquet = "gs://killiverse_data/study_41/df_gene_expression_41.parquet"
        df_gene_expression = pd.read_parquet(
                    path_parquet,
                    filesystem=gcsfs.GCSFileSystem(),
                    columns=ta_genes,
                    engine="pyarrow"
        )
        umap_df_41[ta_genes] = df_gene_expression[ta_genes]

        #ta_df = pd.DataFrame()
        ta_df = pd.DataFrame(
            [
                (
                    g, 
                    c, 
                    (umap_df_41.loc[umap_df_41["annotation"] == c, g] > 0).sum() / (umap_df_41["annotation"] == c).sum(),
                    umap_df_41.loc[(umap_df_41["annotation"] == c) & (umap_df_41[g] > 0), g].mean()
                ) 
                for g in ta_genes for c in conditions
            ], 
            columns=["Gene", "Condition", "Size", "Expression"]
        )
        
        # Creating the bubble chart
        ta_fig = px.scatter(
                    ta_df, 
                    x="Gene", 
                    y="Condition", 
                    size="Size",  
                    color="Expression",
                    opacity=0.6)

        # Adjust layout for better readability
        ta_fig.update_traces(marker=dict(sizemode="area"))  # Ensure equal sizes
        ta_fig.update_layout(
            xaxis=dict(
                tickfont=dict(
                    style="italic",  # Italicizes text
                )
            )
        )
        ta_fig.update_layout(
                    plot_bgcolor="#F7F8F9",  # White background
                    xaxis=dict(
                        linecolor="black",  # Black x-axis
                        gridcolor="lightgray",  # Light gray grid lines
                    ),
                    yaxis=dict(
                        linecolor="black",  # Black y-axis
                        gridcolor="lightgray",  # Light gray grid lines
                    )  
                )
        umap_df_41.drop(columns=ta_genes, inplace=True)
        return ta_fig

@callback(
    [
     Output("umap-plot-41","figure"),
     Output("store-checklist-41","data")
    ],
    [
     Input("plot-conditions-drop-down-umap-41","n_clicks"), 
     Input("plot-genes-drop-down-umap-41", "n_clicks"),
     Input("plot-genes-text-area-button-umap-41", "n_clicks")
    ],
    [
     State("slider-marker-size-umap-41","value"), 
     State("colorscale-selector-41", "value"), 
     State("condition-selector-41", "value"),
     State("gene-selector-41","value"),
     State("textarea-genes-umap-41", "value"),
     State("checklist-0-41","value"),
     State("checklist-1-41","value"),
     State("checklist-2-41","value"),
     State("checklist-3-41","value"),
     State("store-checklist-41","data")
    ],
)
def update_umap(n_clicks_condition, n_clicks_gene, n_clicks_ta,
                marker_size_slider, colorscale_value, condition_value, 
                genes_dd, ta_value, checklist_strain, checklist_sex, 
                checklist_age_group, check_cell_identity, 
                checklist_store_data):
    
    global umap_df_41
    
    if umap_df_41 is None:
        #print("Dataframe is None")
        return px.scatter(), checklist_store_data
    else:
        current = {"Strain": checklist_strain, "Sex": checklist_sex, "Age_Group": checklist_age_group, "Cell_Identity": check_cell_identity}
        #print(checklist_strain, checklist_sex, checklist_age_group, check_cell_identity)
        # initializing annotation column
        umap_df_41["annotation"] = umap_df_41[["Strain","Sex","Age_Group","Cell_Identity"]].astype(str).agg("-".join, axis=1)

        # if the checklist has been updated
        if(checklist_store_data != current):
            # Add column x based on condition
            umap_df_41["x"] = (umap_df_41["Strain"].isin(checklist_strain)) & (umap_df_41["Sex"].isin(checklist_sex)) & (umap_df_41["Age_Group"].isin(checklist_age_group)) & (umap_df_41["Cell_Identity"].isin(check_cell_identity))

        trigger_id = ctx.triggered_id
        
        # plot based on annotation selected from drop down menu:
        if trigger_id=="plot-conditions-drop-down-umap-41":
            if type(condition_value)==str:
                tmp = condition_value
                condition_value = [tmp]

            if len(condition_value) > 1:    
                umap_df_41["annotation"] = umap_df_41[condition_value].astype(str).agg("-".join, axis=1)
            elif len(condition_value)==1:
                umap_df_41["annotation"] = umap_df_41[condition_value]

            fig_condition = px.scatter(
                umap_df_41.loc[umap_df_41["x"],["UMAP_1","UMAP_2","annotation"]], 
                x="UMAP_1", 
                y="UMAP_2",
                color="annotation",  
                opacity=0.7,
                color_discrete_sequence=custom_colors,
                hover_data={"UMAP_1": False, "UMAP_2": False, "annotation":True}
            )
            fig_condition.update_layout(coloraxis_colorbar=dict(title="Expression"), uirevision=True)
            fig_condition.update_traces(marker_size=marker_size_slider, visible=True)
            fig_condition.update_layout(
                plot_bgcolor="#F7F8F9",  # White background
                xaxis=dict(
                    linecolor="black",  # Black x-axis
                    gridcolor="lightgray",  # Light gray grid lines
                ),
                yaxis=dict(
                    linecolor="black",  # Black y-axis
                    gridcolor="lightgray",  # Light gray grid lines
                )  
            )
            
            return fig_condition, current

        # plot for drop down menu genes    
        elif trigger_id=="plot-genes-drop-down-umap-41":

            path_parquet = "gs://killiverse_data/study_41/df_gene_expression_41.parquet"
            df_gene_expression = pd.read_parquet(
                path_parquet,
                filesystem=gcsfs.GCSFileSystem(),
                columns=genes_dd,
                engine="pyarrow"
            )
            
            umap_df_41["avg_expr"] = df_gene_expression[genes_dd].mean(axis=1)

            #print("df_gene_expression", df_gene_expression.index)
            #print("umap_df_41", umap_df_41)

            fig_gene_1 = px.scatter(
                umap_df_41.loc[umap_df_41["x"],["UMAP_1","UMAP_2","annotation","avg_expr"]], 
                x="UMAP_1", 
                y="UMAP_2",
                color="avg_expr",  # Color by gene expression
                color_continuous_scale=colorscale_value,  # Adjust color scheme
                opacity=0.7,
                hover_data={"UMAP_1": False, "UMAP_2": False, "annotation":True, "avg_expr":True}
            )
            fig_gene_1.update_layout(coloraxis_colorbar=dict(title="avg. expression"), uirevision=True)
            fig_gene_1.update_traces(marker_size=marker_size_slider, visible=True)
            fig_gene_1.update_layout(
                plot_bgcolor="#F7F8F9",  # White background
                xaxis=dict(
                    linecolor="black",  # Black x-axis
                    gridcolor="lightgray",  # Light gray grid lines
                ),
                yaxis=dict(
                    linecolor="black",  # Black y-axis
                    gridcolor="lightgray",  # Light gray grid lines
                )  
            )
            umap_df_41.drop(columns=['avg_expr'], inplace=True)
            return fig_gene_1, current

        # plot for text area genes
        elif trigger_id=="plot-genes-text-area-button-umap-41":
            
            ta_genes = ta_value
            ta_genes = ta_genes.replace(" ","")
            ta_genes = ta_genes.replace("\n","")
            ta_genes = ta_genes.replace("\t","")
            ta_genes = ta_genes.split(",")
            ta_genes = list(dict.fromkeys(ta_genes))
        
            elements_to_remove = []
            for i in range(len(ta_genes)):
                if ta_genes[i] not in gene_list_41:
                    elements_to_remove.append(ta_genes[i])
            for i in elements_to_remove:
                ta_genes.remove(i)
            
            # Add gene counts to umap_df_41
            path_parquet = "gs://killiverse_data/study_41/df_gene_expression_41.parquet"
            df_gene_expression = pd.read_parquet(
                path_parquet,
                filesystem=gcsfs.GCSFileSystem(),
                columns=ta_genes,
                engine="pyarrow"
            )
            umap_df_41["avg_expr"] = df_gene_expression[ta_genes].mean(axis=1)

            fig_gene_2 = px.scatter(
                umap_df_41.loc[umap_df_41["x"],["UMAP_1","UMAP_2","annotation","avg_expr"]], x="UMAP_1", y="UMAP_2",
                color="avg_expr",  # Color by gene expression
                color_continuous_scale=colorscale_value,  # Adjust color scheme
                opacity=0.7,
                hover_data={"UMAP_1": False, "UMAP_2": False, "annotation":True,"avg_expr":True}
            )
            fig_gene_2.update_layout(coloraxis_colorbar=dict(title="avg. expression"), uirevision=True)
            fig_gene_2.update_traces(marker_size=marker_size_slider, visible=True)
            fig_gene_2.update_layout(
                plot_bgcolor="#F7F8F9",  # White background
                xaxis=dict(
                    linecolor="black",  # Black x-axis
                    gridcolor="lightgray",  # Light gray grid lines
                ),
                yaxis=dict(
                    linecolor="black",  # Black y-axis
                    gridcolor="lightgray",  # Light gray grid lines
                )  
            )
            umap_df_41.drop(columns=['avg_expr'], inplace=True)
            return fig_gene_2, current
        else:
            return px.scatter(), checklist_store_data