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

dash.register_page(__name__, title="Sodium-glucose co-transporter 2 inhibition improves age-dependent kidney microvascular rarefaction")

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

umap_df_37 = None

# SET code for the study
code = "37"

with open("./assets/study_37/dropdown_default_37.txt") as f:
    data = ast.literal_eval(f.read())

x = data[code]

with open("./assets/study_37/gene_list_37.json", "r") as f:
    gene_list_37 = json.load(f)

summary = dbc.Tab(label="Summary", children=[   
], id="summary-content-37")

umap = dbc.Tab(label="UMAP", children=[
                html.Div([
                    dbc.Row([
                        dbc.Col([
                            dcc.Graph(
                                id="umap-plot-37",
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
                                id="slider-marker-size-umap-37"),
                            html.Hr(),
                            html.Div([
                                html.B(x["list_of_conditions"][0]),
                                dbc.Checklist(
                                    x["umap"]["annotation_list"][x["list_of_conditions"][0]]["options"],
                                    x["umap"]["annotation_list"][x["list_of_conditions"][0]]["values"],
                                    inline=True,
                                    id="checklist-condition-37"
                                ),
                                html.B(x["list_of_conditions"][1]),
                                dbc.Checklist(
                                    x["umap"]["annotation_list"][x["list_of_conditions"][1]]["options"],
                                    x["umap"]["annotation_list"][x["list_of_conditions"][1]]["values"],
                                    inline=True,
                                    id="checklist-cell-type-37"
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
                                id="condition-selector-37"),
                            html.Div(style={"height": "10px"}), 
                            dbc.Row([
                                dbc.Col(html.Button("Plot", 
                                    id="plot-conditions-drop-down-umap-37", 
                                    n_clicks=0)),
                            ]),
                            html.Hr(),
                            "Select color theme",
                            dcc.Dropdown(
                                options=colorscales,
                                value="rainbow",
                                multi=False,
                                clearable=False, 
                                id="colorscale-selector-37",
                            ), 
                            html.Br(),
                            "Select genes",
                            dcc.Dropdown(
                                options=gene_list_37,
                                value=x["umap"]["list_of_genes_default_value_1"],
                                multi=True,
                                clearable=False, 
                                placeholder="Select genes",
                                id="gene-selector-37",
                            ),                        
                            html.Div(style={"height": "10px"}),
                            dbc.Row([
                                dbc.Col(dcc.Clipboard(
                                    id="copy-genes-drop-down-umap-37", 
                                    style={"fontSize":20}), width=1),
                                dbc.Col(html.Button("Plot",
                                    id="plot-genes-drop-down-umap-37",   
                                    n_clicks=0)),
                            ]),
                            html.H3(html.Center("or")),
                            "Paste genes as CSV",
                            dcc.Textarea(
                                id="textarea-genes-umap-37",
                                value="",
                                style={"width": "100%", "height": 200}),
                            html.Div(style={"height": "5px"}),
                            dbc.Row([
                                dbc.Col(dcc.Clipboard(
                                    id="gene-list-text-copy-umap-37", 
                                    style={"fontSize":20}), width=1),
                                dbc.Col(html.Button("Plot", 
                                   id="plot-genes-text-area-button-umap-37", 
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
                                id="bubble-plot-37",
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
                                id="condition-selector-bubble-plot-37",
                            ),
                            html.Br(),
                            "Add genes",
                            dcc.Dropdown(
                                options=gene_list_37,
                                value=x["bubble_plot"]["list_of_genes_default_value"],
                                multi=True,
                                clearable=False, 
                                placeholder="Select genes",
                                id="gene-selector-bubble-plot-37",
                            ),
                            html.Div(style={"height": "10px"}),
                            dbc.Row([
                                dbc.Col(dcc.Clipboard(
                                    id="gene-list-drop-down-copy-bubble-plot-37", 
                                    style={"fontSize":20}), width=1),
                                dbc.Col(html.Button("Plot",
                                    id="plot-genes-drop-down-bubble-plot-37",   
                                    n_clicks=0)),
                            ]),
                            html.H3(html.Center("or")),
                            "Paste genes as CSV",
                            dcc.Textarea(
                                id="textarea-genes-37",
                                value=",".join(x["bubble_plot"]["list_of_genes_default_value"]),
                                style={"width": "100%", "height": 200}),
                            html.Div(style={"height": "5px"}),
                            dbc.Row([
                                dbc.Col(dcc.Clipboard(
                                    id="gene-list-text-copy-37", 
                                    style={"fontSize":20}), width=1),
                                dbc.Col(html.Button("Plot", 
                                   id="plot-genes-text-area-button-37", 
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
                                id="bar-plot-37",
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
                                id="condition-selector-bar-plot-y-37",
                            ),
                            html.Br(),
                            "Select one or more variables to group the data by",
                            dcc.Dropdown(
                                value=x["list_of_conditions"][0],
                                multi=True, 
                                clearable=False, 
                                placeholder="Select condition",
                                id="condition-selector-bar-plot-x-37",
                            ),
                            html.Br(),
                            dcc.RadioItems(["Counts", "Percent"], 
                                       "Counts",
                                       id="radio-bar-plot-37"),
                            html.Div(style={"height": "10px"}),
                            dbc.Row([
                                dbc.Col(html.Button("Plot", 
                                    id="plot-bar-plot-37", 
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
                            id="input-page-size-37", 
                            type="number", 
                            min=1, 
                            value=20, 
                            debounce=True
                        ),
                        html.Div(style={"height": "10px"}),
                        dag.AgGrid(
                            id="grid-gene-expression-37",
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
                        html.Button("Download CSV", id="button-download-csv-37", n_clicks=0),
                    ], width=9),
                    dbc.Col([
                        html.Br(),
                        html.Br(),
                        "Select conditions",
                        dcc.Dropdown(
                            options=["cell_type","condition"],
                            value=["cell_type"],
                            multi=True,
                            clearable=False,
                            id="drop-down-condition-for-table-37"
                        ),
                        html.Br(),
                        "Select genes",
                        dcc.Dropdown(
                            options=gene_list_37,
                            value=["ncf2","ncf4"],
                            multi=True,
                            clearable=False, 
                            id="drop-down-genes-for-table-37"
                        ),
                        html.Div(style={"height": "10px"}),
                        dbc.Row([
                            dbc.Col(html.Button("View", 
                                id="plot-genes-button-table-37", 
                                n_clicks=0)),
                        ]),
                    ])
                ])
            ])       
        ])

layout = html.Div(id="layout-37", children=[
            dcc.Store(id="store-flag-37", data=[{"completed": False}]),
            dcc.Store(id="store-checklist-37", data=[{}]),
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
            id="layout-tabs-37"),
            html.Br(),
            html.Br()
        ])

# Load data when user visits this page

@callback(
    Output("store-flag-37", "data"),
    Input("layout-37", "id"), 
    [State("store-flag-37", "data")]
)
def load_file(layout_id, flag_data):
    global umap_df_37, summary, umap, bubbleplot, barplot, table
    if umap_df_37 is None:
            umap_df_37 = pd.read_parquet("./assets/study_37/df_umap_metadata_37.parquet", engine="pyarrow") 
            flag_data =[{"completed":True}]
            return flag_data
    return flag_data    

@callback(
    Output("summary-content-37", "children"),
    Input("store-flag-37", "data")
)
def load_summary(flag_data):
    global umap_df_37
    if umap_df_37 is None:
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
        [Output("grid-gene-expression-37","rowData"),
        Output("grid-gene-expression-37","columnDefs")],
        [Input("plot-genes-button-table-37","n_clicks")],
        [State("drop-down-condition-for-table-37", "value"),
        State("drop-down-genes-for-table-37", "value")],
)
def update_grid(click, conditions, genes):
    global umap_df_37

    if umap_df_37 is None:
        return [],[]
    if(conditions==[]): 
        return [],[]

    #List of genes
    gene_columns = genes

    # Add gene counts to umap_df_37
    path_parquet = "gs://killiverse_data/study_37/df_gene_expression.parquet"
    df_gene_expression = pd.read_parquet(
                path_parquet,
                filesystem=gcsfs.GCSFileSystem(),
                columns=gene_columns,
                engine="pyarrow"
    )
    umap_df_37[gene_columns] = df_gene_expression[gene_columns]

    # Group by "condition"
    grouped = umap_df_37.groupby(conditions, observed=False)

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

    # Remove gene_columns from umap_df_37
    umap_df_37.drop(columns=gene_columns, inplace=True)

    return result.to_dict("records"),[{"field": i} for i in result.columns]
       
@callback(
    Output("grid-gene-expression-37", "exportDataAsCsv"),
    Input("button-download-csv-37", "n_clicks"),
)
def export_data_as_csv(n_clicks):
    if n_clicks:
        return True
    return False

@callback(
    Output("grid-gene-expression-37", "dashGridOptions"),
    Input("input-page-size-37", "value"),
    State("grid-gene-expression-37", "dashGridOptions"),
)
def update_page_size(page_size, grid_options):
    page_size = 1 if page_size is None else page_size
    grid_options["paginationPageSize"] = page_size
    return grid_options

@callback(
    Output("gene-list-drop-down-copy-bubble-plot-37", "content"),
    Input("gene-list-drop-down-copy-bubble-plot-37", "n_clicks"),
    State("gene-selector-bubble-plot-37", "value"),
)
def custom_copy_dd(n_clicks, value):
    str_to_return = ""    
    for i in value:
        str_to_return = str_to_return + i + ","
    str_to_return = str_to_return[:-1]
    return str_to_return

@callback(
    Output("copy-genes-drop-down-umap-37", "content"),
    Input("copy-genes-drop-down-umap-37", "n_clicks"),
    State("gene-selector-37", "value"),
)
def custom_copy_dd(n_clicks, value):
    str_to_return = ""    
    for i in value:
        str_to_return = str_to_return + i + ","
    str_to_return = str_to_return[:-1]
    return str_to_return

@callback(
    Output("gene-list-text-copy-37", "content"),
    Input("gene-list-text-copy-37", "n_clicks"),
    State("textarea-genes-37", "value"),
)
def custom_copy_ta(n_clicks, value):
    return value

@callback(
    Output("gene-list-text-copy-umap-37", "content"),
    Input("gene-list-text-copy-umap-37", "n_clicks"),
    State("textarea-genes-umap-37", "value"),
)
def custom_copy_ta(n_clicks, value):
    return value

@callback(
        [Output("condition-selector-bar-plot-x-37", "options"),
        Output("condition-selector-bar-plot-x-37", "value")],
        Input("condition-selector-bar-plot-y-37", "value")
)
def update_dd(y_value):
    list_of_conditions=["cell_type", "condition"]
   # list_of_conditions = [c for c in list_of_conditions if c not in y_value]

    if y_value in list_of_conditions:
        list_of_conditions = [c for c in list_of_conditions if c != y_value]  # Create a new list excluding x_value
    
    return list_of_conditions, list_of_conditions[0]
    #return list_of_conditions.remove(x_value) 

@callback(
        Output("bar-plot-37","figure"),
        [Input("plot-bar-plot-37","n_clicks")],
        [State("condition-selector-bar-plot-x-37", "value"),
        State("condition-selector-bar-plot-y-37", "value"),
        State("radio-bar-plot-37", "value")],
        prevent_initial_call=True
)
def update_bar_plot(clicks, x_value, y_value, radio_value):
    global umap_df_37
    if umap_df_37 is None:
        return px.scatter() 
   
    if type(x_value) == str:
        tmp = x_value
        x_value = [tmp]

    df_for_bar_plot = (
        umap_df_37
        .groupby(x_value + [y_value], observed=False)
        .size()
        .reset_index(name="Counts")  # Rename the count column
    )
   
    # Compute the total count per conditionA
    total_counts_per_conditionx = df_for_bar_plot.groupby(x_value, observed=False)["Counts"].transform("sum")

    df_for_bar_plot["combined"] = df_for_bar_plot[x_value].agg("-".join, axis=1)
    
    # Compute the percentage within each conditionA group
    df_for_bar_plot["Percent"] = (df_for_bar_plot["Counts"] / total_counts_per_conditionx) * 100
    df_for_bar_plot["Percent"] = df_for_bar_plot["Percent"].round(2)
    
    fig_1 = px.bar(df_for_bar_plot, x="combined", y="Percent", color=y_value, 
                 color_discrete_sequence=custom_colors)
    fig_2 = px.bar(df_for_bar_plot, x="combined", y="Counts", color=y_value, 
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
        Output("bubble-plot-37","figure"),
        [Input("plot-genes-drop-down-bubble-plot-37", "n_clicks"),
         Input("plot-genes-text-area-button-37", "n_clicks")],
        [State("condition-selector-bubble-plot-37", "value"), 
         State("gene-selector-bubble-plot-37", "value"),
         State("textarea-genes-37", "value")],
        prevent_initial_call=True
)
def update_bubbleplot(nclciks_dd, nclciks_ta, condition, dd_genes, ta_value):

    global umap_df_37

    if umap_df_37 is None:
        return px.scatter() 
        
    trigger_id = ctx.triggered_id
    
    if type(condition) == str:
        tmp = condition
        condition = [tmp]

    if len(condition) > 1:
        umap_df_37["combined"] = umap_df_37[condition].agg("-".join, axis=1)
    elif len(condition)==1:
        umap_df_37["combined"] = umap_df_37[condition]

    conditions = umap_df_37["combined"].unique()
    
    if(trigger_id=="plot-genes-drop-down-bubble-plot-37"):

        # Add gene counts to umap_df_37
        path_parquet = "gs://killiverse_data/study_37/df_gene_expression.parquet"
        df_gene_expression = pd.read_parquet(
                    path_parquet,
                    filesystem=gcsfs.GCSFileSystem(),
                    columns=dd_genes,
                    engine="pyarrow"
        )

        umap_df_37[dd_genes] = df_gene_expression[dd_genes]
 
        dd_df = pd.DataFrame(
            [
                (
                    g, 
                    c, 
                    (umap_df_37.loc[umap_df_37["combined"] == c, g] > 0).sum() / (umap_df_37["combined"] == c).sum(),
                    umap_df_37.loc[(umap_df_37["combined"] == c) & (umap_df_37[g] > 0), g].mean()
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
        umap_df_37.drop(columns=dd_genes, inplace=True)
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
            if ta_genes[i] not in gene_list_37:
                elements_to_remove.append(ta_genes[i])
        for i in elements_to_remove:
            ta_genes.remove(i)
            
        # Add gene counts to umap_df_37
        path_parquet = "gs://killiverse_data/study_37/df_gene_expression.parquet"
        df_gene_expression = pd.read_parquet(
                    path_parquet,
                    filesystem=gcsfs.GCSFileSystem(),
                    columns=ta_genes,
                    engine="pyarrow"
        )
        umap_df_37[ta_genes] = df_gene_expression[ta_genes]

        #ta_df = pd.DataFrame()
        ta_df = pd.DataFrame(
            [
                (
                    g, 
                    c, 
                    (umap_df_37.loc[umap_df_37["combined"] == c, g] > 0).sum() / (umap_df_37["combined"] == c).sum(),
                    umap_df_37.loc[(umap_df_37["combined"] == c) & (umap_df_37[g] > 0), g].mean()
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
        umap_df_37.drop(columns=ta_genes, inplace=True)
        return ta_fig

@callback(
    [
     Output("umap-plot-37","figure"),
     Output("store-checklist-37","data")
    ],
    [
     Input("plot-conditions-drop-down-umap-37","n_clicks"), 
     Input("plot-genes-drop-down-umap-37", "n_clicks"),
     Input("plot-genes-text-area-button-umap-37", "n_clicks")
    ],
    [
     State("slider-marker-size-umap-37","value"), 
     State("colorscale-selector-37", "value"), 
     State("condition-selector-37", "value"),
     State("gene-selector-37","value"),
     State("textarea-genes-umap-37", "value"),
     State("checklist-condition-37","value"),
     State("checklist-cell-type-37","value"),
     State("store-checklist-37","data")
    ],
)
def update_umap(n_clicks_condition, n_clicks_gene, n_clicks_ta,
                marker_size_slider, colorscale_value, condition_value, 
                genes_dd, ta_value, checklist_condition,
                checklist_cell_type, checklist_store_data):
    
    global umap_df_37
    
    if umap_df_37 is None:
        #print("Dataframe is None")
        return px.scatter(), checklist_store_data
    else:
        current = {"condition": checklist_condition, "cell_type": checklist_cell_type}
        
        # initializing combined column
        umap_df_37["combined"] = umap_df_37[["condition","cell_type"]].astype(str).agg("-".join, axis=1)

        # if the checklist has been updated
        if(checklist_store_data != current):
            # Add column x based on condition
            umap_df_37["x"] = (umap_df_37["condition"].isin(checklist_condition)) & (umap_df_37["cell_type"].isin(checklist_cell_type))

        trigger_id = ctx.triggered_id
        
        # plot based on annotation selected from drop down menu:
        if trigger_id=="plot-conditions-drop-down-umap-37":
            if type(condition_value)==str:
                tmp = condition_value
                condition_value = [tmp]

            if len(condition_value) > 1:    
                umap_df_37["combined"] = umap_df_37[condition_value].astype(str).agg("-".join, axis=1)
            elif len(condition_value)==1:
                umap_df_37["combined"] = umap_df_37[condition_value]

            fig_condition = px.scatter(
                umap_df_37.loc[umap_df_37["x"],["UMAP_1","UMAP_2","combined"]], x="UMAP_1", y="UMAP_2",
                color="combined",  
                opacity=0.7,
                color_discrete_sequence=custom_colors,
                hover_data={"UMAP_1": False, "UMAP_2": False, "combined":True}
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
            #print(umap_df_37[["UMAP_1","UMAP_2","condition","cell_type","combined"]].head())
            return fig_condition, current

        # plot for drop down menu genes    
        elif trigger_id=="plot-genes-drop-down-umap-37":

            path_parquet = "gs://killiverse_data/study_37/df_gene_expression.parquet"
            df_gene_expression = pd.read_parquet(
                path_parquet,
                filesystem=gcsfs.GCSFileSystem(),
                columns=genes_dd,
                engine="pyarrow"
            )

            umap_df_37["avg_expr"] = df_gene_expression[genes_dd].mean(axis=1)

            fig_gene_1 = px.scatter(
                umap_df_37.loc[umap_df_37["x"],["UMAP_1","UMAP_2","combined","avg_expr"]], 
                x="UMAP_1", 
                y="UMAP_2",
                color="avg_expr",  # Color by gene expression
                color_continuous_scale=colorscale_value,  # Adjust color scheme
                opacity=0.7,
                hover_data={"UMAP_1": False, "UMAP_2": False, "combined":True, "avg_expr":True}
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
            umap_df_37.drop(columns=['avg_expr'], inplace=True)
            return fig_gene_1, current

        # plot for text area genes
        elif trigger_id=="plot-genes-text-area-button-umap-37":
            
            ta_genes = ta_value
            ta_genes = ta_genes.replace(" ","")
            ta_genes = ta_genes.replace("\n","")
            ta_genes = ta_genes.replace("\t","")
            ta_genes = ta_genes.split(",")
            ta_genes = list(dict.fromkeys(ta_genes))
        
            elements_to_remove = []
            for i in range(len(ta_genes)):
                if ta_genes[i] not in gene_list_37:
                    elements_to_remove.append(ta_genes[i])
            for i in elements_to_remove:
                ta_genes.remove(i)
            
            # Add gene counts to umap_df_37
            path_parquet = "gs://killiverse_data/study_37/df_gene_expression.parquet"
            df_gene_expression = pd.read_parquet(
                path_parquet,
                filesystem=gcsfs.GCSFileSystem(),
                columns=ta_genes,
                engine="pyarrow"
            )
            umap_df_37["avg_expr"] = df_gene_expression[ta_genes].mean(axis=1)

            fig_gene_2 = px.scatter(
                umap_df_37.loc[umap_df_37["x"],["UMAP_1","UMAP_2","combined","avg_expr"]], x="UMAP_1", y="UMAP_2",
                color="avg_expr",  # Color by gene expression
                color_continuous_scale=colorscale_value,  # Adjust color scheme
                opacity=0.7,
                hover_data={"UMAP_1": False, "UMAP_2": False, "combined":True,"avg_expr":True}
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
            umap_df_37.drop(columns=['avg_expr'], inplace=True)
            return fig_gene_2, current
        else:
            return px.scatter(), checklist_store_data