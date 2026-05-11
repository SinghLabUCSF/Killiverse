import json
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

dash.register_page(__name__, title="Evolution of diapause in the African turquoise killifish by remodeling the ancient gene regulatory landscape (Dataset 2)")

bulk_df_counts_42 = None
#bulk_df_tpm_42 = None
bulk_df_42 = None

column_names = pd.read_csv('./assets/study_42/column_names_42.csv')
column_names_42 = column_names['0'].to_list()

# SET code for the study
code = "42"

with open("./assets/study_42/dropdown_default_42.txt") as f:
    data = ast.literal_eval(f.read())

x = data[code]

with open('./assets/study_42/lipids_42.json', 'r') as f:
    gene_list_42 = json.load(f)

#--------------------------------------------------------------------------------

summary = dbc.Tab(label='Summary', children=[
    html.Div([
        html.Br(),
        dcc.Markdown(x['summary']['abstract']),
        html.A("DOI: " + x['summary']['doi'], 
               href= x['summary']['link_to_publication'], 
               target="_blank"),
        html.Br(),
        html.A("Data: " + x['summary']['dataset_id'], 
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
                    id="volcano-plot-42",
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
                    id="grid-gene-expression-volcano-plot-42",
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
                    id="drop-down-condition-42"
                ),
                html.Br(),
                "Select lipids",
                dcc.Dropdown(
                    gene_list_42,
                    x['volcanoplot']['list_of_genes_default_value'],
                    multi=True, 
                    placeholder="Select lipids",
                    id="drop-down-genes-volcano-42",
                ),
                html.Div(style={"height": "10px"}),
                dbc.Row([
                    dbc.Col(dcc.Clipboard(
                        id="gene-list-dd-copy-volcano-42", 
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
                    id="radio-p-value-42"
                ),

                html.Br(),

                "Select cutoff for fold change",
                dcc.Slider(0, 6, 0.5,
                    value=2,
                    id="slider-log2fc-42"
                ),

                html.Div(style={"height": "10px"}),
                html.Button("Plot", 
                        id="plot-button-volcanoplot-42", 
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
                        dcc.Graph(id="heatmap-normalized-gene-expression-42",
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
                            id="drop-down-conditions-42",
                            multi=True,  
                            placeholder="Select conditions"),
                        html.Br(),
                        "Select lipids",
                        dcc.Dropdown(
                            gene_list_42,
                            x['heatmap']['list_of_genes_default_value'],
                            id="drop-down-genes-42",
                            multi=True,
                            placeholder="Select lipids"),
                        html.Div(style={"height": "10px"}),
                        dbc.Row([
                            dbc.Col(dcc.Clipboard(
                                id="gene-list-dd-copy-42", 
                                style={"fontSize":20}), width=1),
                            dbc.Col(html.Button("Plot", 
                                id="plot-genes-drop-down-button-42", 
                                n_clicks=0)),
                        ]),

                        html.H3(html.Center("or")),

                        "Paste lipids as CSV",
                        dcc.Textarea(
                            id="textarea-genes-42",
                            value='',
                            style={'width': '100%', 'height': 200}),
                        html.Div(style={"height": "5px"}),
                        dbc.Row([
                            dbc.Col(dcc.Clipboard(
                                id="gene-list-text-copy-42", 
                                style={"fontSize":20}), width=1),
                            dbc.Col(html.Button("Plot", 
                                   id="plot-genes-text-area-button-42", 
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
                dcc.Graph(id="bargraph-normalized-gene-expression-42",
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
                    id="drop-down-conditions-for-bargraph-42",
                ),
                html.Br(),
                "Select lipids",
                dcc.Dropdown(
                    gene_list_42,
                    x['boxplot']['list_of_genes_default_value'],
                    multi=True,
                    id="drop-down-genes-for-bargraph-42",
                ),
                html.Div(style={"height": "10px"}),
                dcc.Clipboard(
                    id="gene-list-dd-copy-boxplot-42", 
                    style={"fontSize":20}
                ),
                html.Br(),
                "Scale",
                dcc.RadioItems(
                    ['Linear', 'Log'], 
                    'Linear', 
                    id="radio-item-yaxis-scale-42",
                ),
                html.Br(),
                "Gene expression metric",
                dcc.RadioItems(
                    ['Normalized counts'], 
                    'Normalized counts', 
                    id="radio-item-yaxis-metric-42",
                ),
                html.Div(style={"height": "10px"}),
                html.Button("Plot", 
                        id="plot-button-boxplot-42", 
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
                dcc.Input(id="input-page-size-42", type="number", min=1, max=200, value=20, debounce=True),
                dag.AgGrid(
                    id="grid-gene-expression-42",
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
                        id="button-download-csv-42", 
                        n_clicks=0), width=1),
                    "Copy genes",
                    dbc.Col( 
                        dcc.Clipboard(
                        id="button-copy-genes-42", 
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
                    id="drop-down-condition-for-table-42"
                ),
                html.Br(),
                "Select columns",
                dcc.Dropdown(
                    [],
                    [],
                    clearable=False,
                    multi=True,
                    id="drop-down-columns-for-table-42"
                ),
                html.Div(style={"height": "10px"}),
                html.Button("View", 
                    id="plot-button-table-42", 
                    n_clicks=0)
            ]),
        ])
    ])       
])

#--------------------------------------------------------------------------------

layout = html.Div(id="layout-42", children=[
            dcc.Store(id="store-flag-42", data=[{"completed": False}]),    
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
    Output("store-flag-42", "data"),
    Input("layout-42", "id"), 
    State("store-flag-42", "data")
)
def load_file(layout_id, flag_data):

    # global bulk_df_counts_42, bulk_df_tpm_42, bulk_df_42
    global bulk_df_counts_42, bulk_df_42

    #if bulk_df_counts_42 is None or bulk_df_tpm_42 is None:
    if bulk_df_counts_42 is None:

        bulk_df_counts_42 = pd.read_csv('./assets/study_42/normalized_counts_df_42.csv')
        #bulk_df_tpm_42 = pd.read_parquet('./assets/study_42/tpm_df_42.parquet')
    
        bulk_df_42 = bulk_df_counts_42.drop('condition', axis=1)
        bulk_df_42 = bulk_df_42.T
        bulk_df_42.columns = bulk_df_42.iloc[0]
        bulk_df_42 = bulk_df_42[1:]

        #bulk_df_42.index.name = 'fatty_acid'

        bulk_df_42["fatty_acid"] = bulk_df_42.index
        bulk_df_42 = bulk_df_42.reset_index(drop=True)

        bulk_df_42 = bulk_df_42.sort_values(by="fatty_acid", key=lambda col: col.str.lower())
        
        # convert columns type to numeric wherever possible
        for col in bulk_df_42.columns:
            try:
                bulk_df_42[col] = pd.to_numeric(bulk_df_42[col])
            except (ValueError, TypeError):
                # Leave column as is
                pass
        
        columns_to_round = [
            col for col in bulk_df_42.select_dtypes(include=['float64', 'Float64',np.number]).columns 
            if not col.endswith('_padj')
        ]
        
        # Apply rounding to selected numeric columns
        bulk_df_42[columns_to_round] = bulk_df_42[columns_to_round].map(
            lambda x: np.ceil(x * 1000) / 1000
        )

        flag_data=[{"completed":True}]

        return flag_data

    return flag_data

#---------------------------------------------

# callback to plot volcano plot
@callback(
    Output("volcano-plot-42", "figure"),    
    Input("plot-button-volcanoplot-42", "n_clicks"),
    Input("drop-down-genes-volcano-42", "value"),
    State("drop-down-condition-42", "value"),
    State("radio-p-value-42", "value"),
    State("slider-log2fc-42", "value")
)
def update_volcano_plot(clicks, value_genes, value_drop_down, value_p, value_log2fc):
    global bulk_df_42

    if bulk_df_42 is None:
        return go.Figure()

    tmp_df = bulk_df_42.copy()

    dd_padj = value_drop_down + "_padj"
    dd_FC = value_drop_down + "_FC"

    # Only consider dd_padj column when checking for NaNs. 
    # If that column has a NaN, drop the entire row.
    tmp_df.dropna(subset=[dd_padj], inplace=True)

    # Find the smallest non-zero value
    min_nonzero = tmp_df[dd_padj][tmp_df[dd_padj] != 0].min()
    
    # Replace zeros with the smallest non-zero value
    tmp_df[dd_padj] = tmp_df[dd_padj].replace(0, min_nonzero)

    tmp_df['p_padj'] = -np.log10(tmp_df[dd_padj].astype(float))

    tmp_df.loc[(tmp_df[dd_FC] > 0) & (tmp_df[dd_padj] < float(value_p)), 'color'] = 'upregulated'
    tmp_df.loc[(tmp_df[dd_FC ] < 0) & (tmp_df[dd_padj] < float(value_p)), 'color'] = 'downregulated'
    tmp_df.loc[(tmp_df[dd_padj] > float(value_p)), 'color'] = 'not significant'
    tmp_df.loc[(abs(tmp_df[dd_FC]) < float(value_log2fc)), 'color'] = 'not significant'

    figure=px.scatter(
                    tmp_df,
                    x=dd_FC, 
                    y="p_padj",
                    labels={dd_FC:"fold change","p_padj":"-log10(p)"}, 
                    opacity=0.42,
                    color="color",
                    color_discrete_map={'upregulated': '#E45756', 'downregulated': '#17BECF', 'not significant': 'gray'},
                    hover_name='fatty_acid',
                    hover_data={
                        'color':False,
                        dd_FC:False,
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
        df_select = tmp_df.loc[tmp_df['fatty_acid'].isin(value_genes)]
        figure.add_trace(go.Scatter(
            x=df_select[dd_FC],
            y=df_select['p_padj'],
            mode="markers+text",
            text=df_select['fatty_acid'],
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
    Output("drop-down-genes-volcano-42","value"),
    Input("volcano-plot-42","clickData"),
    State("drop-down-genes-volcano-42","value")
)
def add_genes_to_drop_down_volcano(value_clicks, value_drop_down):
    trigger_id = ctx.triggered[0]["prop_id"].split(".")[0]
    if trigger_id == "volcano-plot-42":
        if value_clicks != None:
            item_to_add = value_clicks['points'][0]['hovertext']
            if item_to_add not in value_drop_down:
                value_drop_down.append(item_to_add)
    return value_drop_down

#---------------------------------------------

# Update table(grid) based on the selection 

@callback(
    Output("grid-gene-expression-volcano-plot-42", "columnDefs"),
    Output("grid-gene-expression-volcano-plot-42", "rowData"),
    Input("volcano-plot-42", "selectedData"),
    Input("plot-button-volcanoplot-42", "n_clicks"),
    State("drop-down-condition-42","value")
)
def update_volcano_plot_grid(selected_data, clicks, condition):
    global bulk_df_42
    if bulk_df_42 is None:
        return [],[]
    else:
        first = condition.split("_vs_")[0]
        first_columns = [col for col in bulk_df_42.columns if col.startswith(first) and col.endswith(('1','2','3','4'))]

        second = condition.split("_vs_")[1]
        second_columns = [col for col in bulk_df_42.columns if col.startswith(second) and col.endswith(('1','2','3','4'))]

        all_columns = ['fatty_acid'] + first_columns + second_columns + [condition+"_FC"] + [condition+"_padj"]

        columns = [{"field": i} for i in all_columns]

        if(selected_data!=None and len(selected_data['points']) != 0):
            gene_list = [item["hovertext"] for item in selected_data['points'] if item.get("hovertext") is not None]
            filtered_df = bulk_df_42[bulk_df_42['fatty_acid'].isin(gene_list)]
            rows = filtered_df.to_dict("records")
        elif(selected_data!=None and len(selected_data['points']) == 0):
            rows = []
        elif((selected_data==None)):    
            rows = bulk_df_42.to_dict("records")  # Show all rows if nothing is selected 

        return columns, rows   

#---------------------------------------------        

# callback to copy genes from the drop down list

@callback(
    Output("gene-list-dd-copy-volcano-42", "content"),
    Input("gene-list-dd-copy-volcano-42", "n_clicks"),
    State("drop-down-genes-volcano-42", "value"),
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
    Output("heatmap-normalized-gene-expression-42", "figure"), 
    Input("plot-genes-drop-down-button-42", "n_clicks"), 
    Input("plot-genes-text-area-button-42", "n_clicks"),
    State("drop-down-conditions-42", "value"), 
    State("drop-down-genes-42", "value"), 
    State("textarea-genes-42", "value")
)
def update_heatmap(clicks_dd, clicks_ta, list_of_conditions, list_of_genes_dd, list_of_genes_ta):

    global bulk_df_42
    if bulk_df_42 is None:
        return px.imshow(np.array([[]]))
    else:
        trigger_id = ctx.triggered_id

        l = []
        for i in list_of_conditions:
            for col in column_names_42:
                if not col.endswith(('FC','padj')) and col.startswith(i):
                    l.append(col)
        
        # gene from drop down
        list_of_genes = [gene for gene in list_of_genes_dd if gene in set(bulk_df_42['fatty_acid'])]
        
        gene_df = pd.DataFrame({'fatty_acid': list_of_genes})
        df_data = gene_df.merge(bulk_df_42, on='fatty_acid', how='left')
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
            if list_of_genes_ta[i] not in gene_list_42:
                elements_to_remove.append(list_of_genes_ta[i])
        for i in elements_to_remove:
            list_of_genes_ta.remove(i)

        list_of_genes = [gene for gene in list_of_genes_ta if gene in set(bulk_df_42['fatty_acid'])]

        gene_df = pd.DataFrame({'fatty_acid': list_of_genes})
        df_data = gene_df.merge(bulk_df_42, on='fatty_acid', how='left')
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

        if(trigger_id == "plot-genes-drop-down-button-42"): 
            fig = fig_1 
        else:
            fig = fig_2

        return fig

#---------------------------------------------        

# copy genes from drop down menu

@callback(
    Output("gene-list-dd-copy-42", "content"),
    Input("gene-list-dd-copy-42", "n_clicks"),
    State("drop-down-genes-42", "value"),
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
    Output("gene-list-text-copy-42", "content"),
    Input("gene-list-text-copy-42", "n_clicks"),
    State("textarea-genes-42", "value"),
)
def custom_copy(n_clicks, value):
    return value

#---------------------------------------------
# export table data as csv

@callback(
    Output("grid-gene-expression-42", "exportDataAsCsv"),
    Input("button-download-csv-42", "n_clicks"),
)
def export_data_as_csv(n_clicks):
    if n_clicks:
        return True
    return False

#---------------------------------------------
# copy genes from table

@callback(
    Output("button-copy-genes-42", "content"),
    Input("button-copy-genes-42", "n_clicks"),
    State("grid-gene-expression-42", "virtualRowData"),
)
def get_virtual_data(nclicks, virtual):
    if virtual is None:
        return ""
    result = [d['fatty_acid'] for d in virtual]
    return str(result).replace("[","").replace("]","").replace("'","")

#---------------------------------------------

# change page size, no. of rows which are displayed

@callback(
    Output("grid-gene-expression-42", "dashGridOptions"),
    Input("input-page-size-42", "value"),
    State("grid-gene-expression-42", "dashGridOptions"),
)
def update_page_size(page_size, grid_options):
    page_size = 1 if page_size is None else page_size
    grid_options["paginationPageSize"] = page_size
    return grid_options

#---------------------------------------------    

# update column dropdown based on condition selected

@callback(
    Output("drop-down-columns-for-table-42", "options"),
    Output("drop-down-columns-for-table-42", "value"),
    Input("drop-down-condition-for-table-42", "value")
)
def update_item_dropdown(condition):

    for_endswith = tuple(str(i) for i in range(10))

    first = condition.split("_vs_")[0]
    first_columns = [col for col in column_names_42 if col.startswith(first) and col.endswith(for_endswith)]

    second = condition.split("_vs_")[1]
    second_columns = [col for col in column_names_42 if col.startswith(second) and col.endswith(for_endswith)]

    all_columns = ['fatty_acid'] + first_columns + second_columns + [condition+"_FC"] + [condition+"_padj"]

    return all_columns, all_columns

#---------------------------------------------    

# callback to update contents of the table on clicking view

@callback(
    Output("grid-gene-expression-42", "columnDefs"),
    Output("grid-gene-expression-42", "rowData"),
    Input("plot-button-table-42", "n_clicks"),
    State("drop-down-columns-for-table-42", "value"),
    State("grid-gene-expression-42", "rowData")
)
def update_grid(clicks, conditions, rowdata):
    global bulk_df_42, column_names_42

    if bulk_df_42 is None:
        return [],[]

    # Take a copy to round of
    table = bulk_df_42.copy()

    # Select columns that do NOT end with '_padj'
    cols_to_round = [col for col in table.columns if not col.endswith(('_padj','fatty_acid'))]

    # Round only those columns
    table[cols_to_round] = table[cols_to_round].round(2)

    return [{'field': f} for f in conditions], table.to_dict("records")

#---------------------------------------------

@callback(
    Output("bargraph-normalized-gene-expression-42", "figure"),
    Input("plot-button-boxplot-42", "n_clicks"),
    State("drop-down-conditions-for-bargraph-42","value"),
    State("drop-down-genes-for-bargraph-42", "value"),
    State("radio-item-yaxis-scale-42", "value"),
    State("radio-item-yaxis-metric-42", "value"),
)
def update_box_plot(clicks, conditions, genes, radio_value, metric):
    global bulk_df_counts_42, bulk_df_tpm_42

    #if bulk_df_tpm_42 is None or bulk_df_counts_42 is None:
    if bulk_df_counts_42 is None:
        return {}

    if metric=="Normalized counts":
        df_transposed = bulk_df_counts_42
    #elif metric=="TPM (transcripts per million)":
    #    df_transposed = bulk_df_tpm_42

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
    Output("gene-list-dd-copy-boxplot-42", "content"),
    Input("gene-list-dd-copy-boxplot-42", "n_clicks"),
    State("drop-down-genes-for-bargraph-42", "value"),
)
def custom_copy_list(n_clicks, value):
    str_to_return = ""    
    for i in value:
        str_to_return = str_to_return + i + ","
    str_to_return = str_to_return[:-1]
    return str_to_return

#---------------------------------------------