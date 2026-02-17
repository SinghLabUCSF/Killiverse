import dash
from dash import Dash, html, dcc, Input, Output, callback, State, ctx
import dash_bootstrap_components as dbc
import pandas as pd
import plotly.express as px
import numpy as np
import plotly.io as pio
import dash_ag_grid as dag
import plotly.graph_objects as go
import shared
import ast

pd.set_option('future.no_silent_downcasting', True) 

dash.register_page(__name__, title="Longitudinal RNA-seq analysis of vertebrate aging identifies mitochondrial complex I as a small-molecule-sensitive modifier of lifespan (Dataset 1)")

bulk_df_counts_20 = None
bulk_df_tpm_20 = None
bulk_df_20 = None

column_names = pd.read_csv('./assets/study_20/column_names.csv')
column_names_20 = column_names['0'].to_list()

# SET code for the study
code = "20"

with open("./assets/study_20/dropdown_default_20.txt") as f:
    data = ast.literal_eval(f.read())

x = data[code]

gene_list_20 = shared.gene_list

#--------------------------------------------------------------------------------

summary = dbc.Tab(label='Summary', children=[
    html.Div([
        html.Br(),
        dcc.Markdown(x['summary']['abstract']),
        html.A("DOI: " + x['summary']['doi'], 
               href= x['summary']['link_to_publication'], 
               target="_blank"),
        html.Br(),
        html.A(x['summary']['dataset_id'], 
               href=x['summary']['link_to_dataset'], 
               target="_blank"),
    ])
])

#--------------------------------------------------------------------------------

volcano_plot = dbc.Tab(label='Volcano plot', children=[   
    html.Div([
        dbc.Row([ 
            dbc.Col([
                dcc.Graph(
                    id="volcano-plot-20",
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
                    id="grid-gene-expression-volcano-plot-20",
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
                    x['volcanoplot']['list_of_conditions'],
                    x['volcanoplot']['list_of_conditions_default_value'],
                    placeholder="Select an option...",
                    clearable=False, 
                    id="drop-down-condition-20"
                ),
                html.Br(),
                "Select genes",
                dcc.Dropdown(
                    shared.gene_list,
                    x['volcanoplot']['list_of_genes_default_value'],
                    multi=True, 
                    placeholder="Select genes",
                    id="drop-down-genes-volcano-20",
                ),
                html.Div(style={"height": "10px"}),
                dbc.Row([
                    dbc.Col(dcc.Clipboard(
                        id="gene-list-dd-copy-volcano-20", 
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
                    id="radio-p-value-20"
                ),

                html.Br(),

                "Select cutoff for log2(fold change)",
                dcc.Slider(0, 6, 0.5,
                    value=2,
                    id="slider-log2fc-20"
                ),
                html.Div(style={"height": "10px"}),
                html.Button("Plot", 
                        id="plot-button-volcanoplot-20", 
                        n_clicks=0)

            ])           
        ])
    ])    
])

#--------------------------------------------------------------------------------

heatmap = dbc.Tab(label='Heatmap', children=[
            html.Div([
                dbc.Row([
                    dbc.Col([
                        dcc.Graph(id="heatmap-normalized-gene-expression-20",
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
                            id="drop-down-conditions-20",
                            multi=True,  
                            placeholder="Select conditions"),
                        html.Br(),
                        "Select genes",
                        dcc.Dropdown(
                            shared.gene_list,
                            x['heatmap']['list_of_genes_default_value'],
                            id="drop-down-genes-20",
                            multi=True,
                            placeholder="Select genes"),
                        html.Div(style={"height": "10px"}),
                        dbc.Row([
                            dbc.Col(dcc.Clipboard(
                                id="gene-list-dd-copy-20", 
                                style={"fontSize":20}), width=1),
                            dbc.Col(html.Button("Plot", 
                                id="plot-genes-drop-down-button-20", 
                                n_clicks=0)),
                        ]),

                        html.H3(html.Center("or")),

                        "Paste genes as CSV",
                        dcc.Textarea(
                            id="textarea-genes-20",
                            value='',
                            style={'width': '100%', 'height': 200}),
                        html.Div(style={"height": "10px"}),
                        dbc.Row([
                            dbc.Col(dcc.Clipboard(
                                id="gene-list-text-copy-20", 
                                style={"fontSize":20}), width=1),
                            dbc.Col(html.Button("Plot", 
                                   id="plot-genes-text-area-button-20", 
                                   n_clicks=0)),
                        ])
                    ])
                ])
            ])
        ])

#--------------------------------------------------------------------------------

box_plot = dbc.Tab(label='Box plot', children=[
    html.Div([
        dbc.Row([
            dbc.Col([
                dcc.Graph(id="bargraph-normalized-gene-expression-20",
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
                    id="drop-down-conditions-for-bargraph-20",
                ),
                html.Br(),
                "Select genes",
                dcc.Dropdown(
                    shared.gene_list,
                    x['boxplot']['list_of_genes_default_value'],
                    multi=True,
                    id="drop-down-genes-for-bargraph-20",
                ),
                html.Div(style={"height": "10px"}),
                dcc.Clipboard(
                    id="gene-list-dd-copy-boxplot-20", 
                    style={"fontSize":20}
                ),
                html.Br(),
                "Scale",
                dcc.RadioItems(
                    ['Linear', 'Log'], 
                    'Linear', 
                    id="radio-item-yaxis-scale-20",
                ),
                html.Br(),
                "Gene expression metric",
                dcc.RadioItems(
                    ['Normalized counts', 'TPM (transcripts per million)'], 
                    'Normalized counts', 
                    id="radio-item-yaxis-metric-20",
                ),
                html.Div(style={"height": "10px"}),
                html.Button("Plot", 
                        id="plot-button-boxplot-20", 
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
                dcc.Input(id="input-page-size-20", type="number", min=1, max=200, value=20, debounce=True),
                dag.AgGrid(
                    id="grid-gene-expression-20",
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
                html.Div(style={"height": "10px"}),
                dbc.Row([
                    dbc.Col(html.Button("Download as CSV", 
                        id="button-download-csv-20", 
                        n_clicks=0), width=1),
                    "Copy genes",
                    dbc.Col( 
                        dcc.Clipboard(
                        id="button-copy-genes-20", 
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
                    id="drop-down-condition-for-table-20"
                ),
                html.Br(),
                "Select columns",
                dcc.Dropdown(
                    [],
                    [],
                    clearable=False,
                    multi=True,
                    id="drop-down-columns-for-table-20"
                ),
                html.Div(style={"height": "10px"}),
                html.Button("View", 
                    id="plot-button-table-20", 
                    n_clicks=0)
            ]),
        ])
    ])       
])

#--------------------------------------------------------------------------------

layout = html.Div(id="layout-20", children=[
            dcc.Store(id="store-flag-20", data=[{"completed": False}]),    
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
    Output("store-flag-20", "data"),
    Input("layout-20", "id"), 
    State("store-flag-20", "data")
)
def load_file(layout_id, flag_data):

    global bulk_df_counts_20, bulk_df_tpm_20, bulk_df_20

    if bulk_df_counts_20 is None or bulk_df_tpm_20 is None:

        bulk_df_counts_20 = pd.read_parquet('./assets/study_20/normalized_counts_df_20.parquet')
        bulk_df_tpm_20 = pd.read_parquet('./assets/study_20/tpm_df_20.parquet')
    
        bulk_df_20 = bulk_df_counts_20.drop('condition', axis=1)
        bulk_df_20 = bulk_df_20.T
        bulk_df_20.columns = bulk_df_20.iloc[0]
        bulk_df_20 = bulk_df_20[1:]

        #bulk_df_20.index.name = 'gene_id'

        bulk_df_20["gene_id"] = bulk_df_20.index
        bulk_df_20 = bulk_df_20.reset_index(drop=True)

        bulk_df_20 = bulk_df_20.sort_values(by="gene_id", key=lambda col: col.str.lower())
        
        # convert columns type to numeric wherever possible
        for col in bulk_df_20.columns:
            try:
                bulk_df_20[col] = pd.to_numeric(bulk_df_20[col])
            except (ValueError, TypeError):
                # Leave column as is
                pass
        
        columns_to_round = [
            col for col in bulk_df_20.select_dtypes(include=['float64', 'Float64',np.number]).columns 
            if not col.endswith('_padj')
        ]
        
        # Apply rounding to selected numeric columns
        bulk_df_20[columns_to_round] = bulk_df_20[columns_to_round].map(
            lambda x: np.ceil(x * 10) / 10
        )

        flag_data=[{"completed":True}]

        return flag_data

    return flag_data

#---------------------------------------------

# callback to plot volcano plot
@callback(
    Output("volcano-plot-20", "figure"),    
    Input("plot-button-volcanoplot-20", "n_clicks"),
    Input("drop-down-genes-volcano-20", "value"),
    State("drop-down-condition-20", "value"),
    State("radio-p-value-20", "value"),
    State("slider-log2fc-20", "value")
)
def update_volcano_plot(clicks, value_genes, value_drop_down, value_p, value_log2fc):
    global bulk_df_20

    if bulk_df_20 is None:
        return go.Figure()

    tmp_df = bulk_df_20.copy()

    dd_padj = value_drop_down + "_padj"
    dd_log2FC = value_drop_down + "_log2FC"

    # Only consider dd_padj column when checking for NaNs. 
    # If that column has a NaN, drop the entire row.
    tmp_df.dropna(subset=[dd_padj], inplace=True)

    # Find the smallest non-zero value
    min_nonzero = tmp_df[dd_padj][tmp_df[dd_padj] != 0].min()
    
    # Replace zeros with the smallest non-zero value
    tmp_df[dd_padj] = tmp_df[dd_padj].replace(0, min_nonzero)

    tmp_df['p_padj'] = -np.log10(tmp_df[dd_padj].astype(float))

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
                    color_discrete_map={'upregulated': '#E45756', 'downregulated': '#20BECF', 'not significant': 'gray'},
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
        plot_bgcolor='#F7F8F9',  # White background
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
    Output("drop-down-genes-volcano-20","value"),
    Input("volcano-plot-20","clickData"),
    State("drop-down-genes-volcano-20","value")
)
def add_genes_to_drop_down_volcano(value_clicks, value_drop_down):
    trigger_id = ctx.triggered[0]["prop_id"].split(".")[0]
    if trigger_id == "volcano-plot-20":
        if value_clicks != None:
            item_to_add = value_clicks['points'][0]['hovertext']
            if item_to_add not in value_drop_down:
                value_drop_down.append(item_to_add)
    return value_drop_down

#---------------------------------------------

# Update table(grid) based on the selection 

@callback(
    Output("grid-gene-expression-volcano-plot-20", "columnDefs"),
    Output("grid-gene-expression-volcano-plot-20", "rowData"),
    Input("volcano-plot-20", "selectedData"),
    Input("plot-button-volcanoplot-20", "n_clicks"),
    State("drop-down-condition-20","value")
)
def update_volcano_plot_grid(selected_data, clicks, condition):
    global bulk_df_20
    if bulk_df_20 is None:
        return [],[]
    else:
        local_df = bulk_df_20.copy()

        for_endswith = tuple(str(i) for i in range(10))

        first = condition.split("_vs_")[0]
        first_columns = [col for col in local_df.columns if col.startswith(first) and col.endswith(for_endswith)]

        second = condition.split("_vs_")[1]
        second_columns = [col for col in local_df.columns if col.startswith(second) and col.endswith(for_endswith)]

        all_columns = ['gene_id'] + first_columns + second_columns + [condition+"_log2FC"] + [condition+"_padj"]

        # working around the point in column names
        column_list = []
        for i in all_columns:
            column_list.append(i.replace(".","pt"))
        all_columns = column_list

        # working around the point in column names
        column_list = []
        for i in local_df.columns:
            column_list.append(i.replace(".","pt"))
        local_df.columns = column_list
        
        columns = [{"field": i} for i in all_columns]

        if(selected_data!=None and len(selected_data['points']) != 0):
            gene_list = [item["hovertext"] for item in selected_data['points'] if item.get("hovertext") is not None]
            filtered_df = local_df[local_df['gene_id'].isin(gene_list)]
            rows = filtered_df.to_dict("records")
        elif(selected_data!=None and len(selected_data['points']) == 0):
            rows = []
        elif((selected_data==None)):    
            rows = local_df.to_dict("records")  # Show all rows if nothing is selected 

        return columns, rows   

#---------------------------------------------        

# callback to copy genes from the drop down list

@callback(
    Output("gene-list-dd-copy-volcano-20", "content"),
    Input("gene-list-dd-copy-volcano-20", "n_clicks"),
    State("drop-down-genes-volcano-20", "value"),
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
    Output("heatmap-normalized-gene-expression-20", "figure"), 
    Input("plot-genes-drop-down-button-20", "n_clicks"), 
    Input("plot-genes-text-area-button-20", "n_clicks"),
    State("drop-down-conditions-20", "value"), 
    State("drop-down-genes-20", "value"), 
    State("textarea-genes-20", "value")
)
def update_heatmap(clicks_dd, clicks_ta, list_of_conditions, list_of_genes_dd, list_of_genes_ta):

    global bulk_df_20
    if bulk_df_20 is None:
        return px.imshow(np.array([[]]))
    else:
        trigger_id = ctx.triggered_id

        l = []
        for i in list_of_conditions:
            for col in column_names_20:
                if not col.endswith(('log2FC','padj')) and col.startswith(i):
                    l.append(col)
        
        # gene from drop down
        list_of_genes = [gene for gene in list_of_genes_dd if gene in set(bulk_df_20['gene_id'])]
        
        gene_df = pd.DataFrame({'gene_id': list_of_genes})
        df_data = gene_df.merge(bulk_df_20, on='gene_id', how='left')
        df_data = df_data[l]
        
        df_data = df_data.apply(pd.to_numeric, errors='coerce')
        zscores_df = df_data.sub(df_data.mean(axis=1), axis=0).div(df_data.std(axis=1), axis=0).fillna(0)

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

        list_of_genes = [gene for gene in list_of_genes_ta if gene in set(bulk_df_20['gene_id'])]

        gene_df = pd.DataFrame({'gene_id': list_of_genes})
        df_data = gene_df.merge(bulk_df_20, on='gene_id', how='left')
        df_data = df_data[l]
        
        df_data = df_data.apply(pd.to_numeric, errors='coerce')
        zscores_df = df_data.sub(df_data.mean(axis=1), axis=0).div(df_data.std(axis=1), axis=0).fillna(0)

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

        if(trigger_id == "plot-genes-drop-down-button-20"): 
            fig = fig_1 
        else:
            fig = fig_2

        return fig

#---------------------------------------------        

# copy genes from drop down menu

@callback(
    Output("gene-list-dd-copy-20", "content"),
    Input("gene-list-dd-copy-20", "n_clicks"),
    State("drop-down-genes-20", "value"),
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
    Output("gene-list-text-copy-20", "content"),
    Input("gene-list-text-copy-20", "n_clicks"),
    State("textarea-genes-20", "value"),
)
def custom_copy(n_clicks, value):
    return value

#---------------------------------------------
# export table data as csv

@callback(
    Output("grid-gene-expression-20", "exportDataAsCsv"),
    Input("button-download-csv-20", "n_clicks"),
)
def export_data_as_csv(n_clicks):
    if n_clicks:
        return True
    return False

#---------------------------------------------
# copy genes from table

@callback(
    Output("button-copy-genes-20", "content"),
    Input("button-copy-genes-20", "n_clicks"),
    State("grid-gene-expression-20", "virtualRowData"),
)
def get_virtual_data(nclicks, virtual):
    if virtual is None:
        return ""
    result = [d['gene_id'] for d in virtual]
    return str(result).replace("[","").replace("]","").replace("'","")

#---------------------------------------------

# change page size, no. of rows which are displayed

@callback(
    Output("grid-gene-expression-20", "dashGridOptions"),
    Input("input-page-size-20", "value"),
    State("grid-gene-expression-20", "dashGridOptions"),
)
def update_page_size(page_size, grid_options):
    page_size = 1 if page_size is None else page_size
    grid_options["paginationPageSize"] = page_size
    return grid_options

#---------------------------------------------    

# update column dropdown based on condition selected

@callback(
    Output("drop-down-columns-for-table-20", "options"),
    Output("drop-down-columns-for-table-20", "value"),
    Input("drop-down-condition-for-table-20", "value")
)
def update_item_dropdown(condition):

    for_endswith = tuple(str(i) for i in range(10))
    
    first = condition.split("_vs_")[0]
    first_columns = [col for col in column_names_20 if col.startswith(first) and col.endswith(for_endswith)]

    second = condition.split("_vs_")[1]
    second_columns = [col for col in column_names_20 if col.startswith(second) and col.endswith(for_endswith)]

    all_columns = ['gene_id'] + first_columns + second_columns + [condition+"_log2FC"] + [condition+"_padj"]

    return all_columns, all_columns

#---------------------------------------------    

# callback to update contents of the table on clicking view

@callback(
    Output("grid-gene-expression-20", "columnDefs"),
    Output("grid-gene-expression-20", "rowData"),
    Input("plot-button-table-20", "n_clicks"),
    State("drop-down-columns-for-table-20", "value"),
    State("grid-gene-expression-20", "rowData")
)
def update_grid(clicks, conditions, rowdata):
    global bulk_df_20, column_names_20

    if bulk_df_20 is None:
        return [],[]

    # Take a copy to round of
    table = bulk_df_20.copy()

    # working around the point in column names
    new_column_names = []
    for i in table.columns:
        new_column_names.append(i.replace(".","pt"))
    table.columns = new_column_names

    new_conditions = []
    for i in conditions:
        new_conditions.append(i.replace(".","pt"))

    # Select columns that do NOT end with '_padj'
    cols_to_round = [col for col in table.columns if not col.endswith(('_padj','gene_id'))]

    # Round only those columns
    table[cols_to_round] = table[cols_to_round].round(2)
    #print([{'field': f} for f in conditions], table.to_dict("records"))
    return [{'field': f} for f in new_conditions], table.to_dict("records")

#---------------------------------------------

@callback(
    Output("bargraph-normalized-gene-expression-20", "figure"),
    Input("plot-button-boxplot-20", "n_clicks"),
    State("drop-down-conditions-for-bargraph-20","value"),
    State("drop-down-genes-for-bargraph-20", "value"),
    State("radio-item-yaxis-scale-20", "value"),
    State("radio-item-yaxis-metric-20", "value"),
)
def update_box_plot(clicks, conditions, genes, radio_value, metric):
    global bulk_df_counts_20, bulk_df_tpm_20

    if bulk_df_tpm_20 is None or bulk_df_counts_20 is None:
        return {}

    if metric=="Normalized counts":
        df_transposed = bulk_df_counts_20
    elif metric=="TPM (transcripts per million)":
        df_transposed = bulk_df_tpm_20

    if type(genes)==str:
        cols = [genes] + ['condition']
    else:
        cols = genes + ['condition']
    # Retain only the genes that are present in df_transposed
    cols = [x for x in cols if x in df_transposed.columns]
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

#---------------------------------------------

# copy list of genes in drop down

@callback(
    Output("gene-list-dd-copy-boxplot-20", "content"),
    Input("gene-list-dd-copy-boxplot-20", "n_clicks"),
    State("drop-down-genes-for-bargraph-20", "value"),
)
def custom_copy_list(n_clicks, value):
    str_to_return = ""    
    for i in value:
        str_to_return = str_to_return + i + ","
    str_to_return = str_to_return[:-1]
    return str_to_return

#---------------------------------------------