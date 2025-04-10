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

pd.set_option('future.no_silent_downcasting', True) 

dash.register_page(__name__, title="Vertebrate diapause preserves organisms long term through Polycomb complex members")

bulk_df_00 = None

column_names_00 = []
with open('./assets/study_0/column_names.json', 'r') as f:
    column_names_00 = json.load(f)

gene_list_00 = []
with open('./assets/study_0/gene_list.json', 'r') as f:
    gene_list_00 = json.load(f)


volcano_plot = dbc.Tab(label='Volcano plot', children=[   
    html.Div([
        dbc.Row([ 
            dbc.Col([
                dcc.Graph(
                    id="volcano-plot-00",
                    config={
                        'displaylogo': False,
                        'toImageButtonOptions': {'format': 'svg'}  
                    },
                    style={
                        'height': '90vh'
                    }
                ),
                html.Br(),
                dag.AgGrid(
                    id="grid-gene-expression-volcano-plot-00",
                    rowData=[],
                    columnDefs=[],
                    #columnDefs=[{"field": i} for i in column_names_00],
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
                    [col for col in column_names_00 if col.endswith('_pps_log2fc')],
                    'PreD_D6d_pps_log2fc',
                    placeholder="Select an option...",
                    clearable=False, 
                    id="drop-down-condition-00"
                ),
                html.Br(),
                "Select genes",
                dcc.Dropdown(
                    gene_list_00,
                    ['hmox1','sephs1','rpa1','stard10'],
                    multi=True, 
                    placeholder="Select genes",
                    id="drop-down-genes-volcano-00",
                ),
                dbc.Row([
                    dbc.Col(dcc.Clipboard(
                        id="gene-list-dd-copy-volcano-00", 
                        style={"fontSize":20}), width=1),
                ]),
                html.Br(),
                "Select adjusted p-value",
                dbc.RadioItems(
                    options=[
                        {"label": "p < 0.05", "value": 0.05},
                        {"label": "p < 0.01", "value": 0.01},
                        {"label": "p < 0.001", "value": 0.001}],
                    inline=True,
                    value=0.01,
                    id="radio-p-value-00"
                ),

                html.Br(),

                "Select cutoff for log2(fold change)",
                dbc.RadioItems(
                    options=[
                        {"label": "> 0.5 ", "value": 0.5},
                        {"label": "> 1.0", "value": 1.0},
                        {"label": "> 2.0", "value": 2.0}],
                    inline=True,
                    value=1.0,
                    id="radio-log2fc-00"
                ),

                html.Br(),
                html.Button("Plot", 
                        id="plot-button-volcanoplot-00", 
                        n_clicks=0)

            ])           
        ])
    ])    
])

"""
ma_plot = dbc.Tab(label='MA plot', children=[
            html.Br(),
            dcc.Dropdown(
                bulk_df_00_header.columns[bulk_df_00_header.columns.str.match('.*_pps_log2fc')],
                'PreD_D6d_pps_log2fc',
                style={'width': '40%'},
                placeholder="Select an option...",
                clearable=False, 
                id="drop-down-condition-ma-plot-00"),
            html.Br(),
            dcc.Dropdown(
                bulk_df_00['gene'],
                ['ccng1','rplp1','cenpn'],
                multi=True,
                style={'width': '60%'},  
                placeholder="Select genes",
                id="drop-down-genes-ma-00",
            ),
            html.Br(),
            dbc.RadioItems(
                options=[
                    {"label": "p < 0.05", "value": 0.05},
                    {"label": "p < 0.01", "value": 0.01},
                    {"label": "p < 0.001", "value": 0.001}],
                inline=True,
                value=0.01,
                id="radio-p-value-ma-plot-00"),
            dcc.Graph(
                id="ma-plot-00",
                style={'width': '75%', 
                       'height': '70vh'})
            ])

bubbleplot = dbc.Tab(label='Bubbleplot', children=[
                html.Div([
                    dbc.Row([
                        dbc.Col([
                            dcc.Graph(id="bubbleplot-normalized-gene-expression-00",
                                config={
                                    'displaylogo': False,
                                    'toImageButtonOptions': {'format': 'svg'}  
                                },
                                style={
                                    #'width': '75%', 
                                    'height': '90vh'
                                }
                            )
                        ], width=9),
                    dbc.Col([
                        html.Br(),
                        html.Br(),
                        "Select conditions",
                        dcc.Dropdown(
                            bulk_df_00.columns[bulk_df_00.columns.str.match('.*_pps$')],
                            ['D1m1_pps','D1m2_pps','PreD2_pps','PreD3_pps'],
                            id='drop-down-conditions-bubbleplot',
                            multi=True,  
                       #    style={'width': '60%'},
                            placeholder="Select conditions"
                        ),
                        html.Br(),
                        "Select genes",
                        dcc.Dropdown(
                            bulk_df_00['gene'],
                            ['hmox1','sephs1','rpa1','stard10'],
                            id="drop-down-genes-bubbleplot-00",
                            multi=True,
                         #  style={'width': '60%'},  
                            placeholder="Select genes"),
                        html.Div(style={"height": "10px"}),
                        dbc.Row([
                            dbc.Col(dcc.Clipboard(
                            id='gene-list-dd-copy-bubbleplot', 
                                style={"fontSize":20}), width=1),
                            dbc.Col(html.Button("Plot", 
                                id="plot-genes-drop-down-button-bubbleplot-00", 
                                n_clicks=0)),
                        ]),  
                        html.H3(html.Center("or")),
                        "Paste genes as CSV",
                        dcc.Textarea(
                            id="textarea-genes-bubbleplot-00",
                            value='',
                            style={'width': '100%', 'height': 200}),
                        html.Div(style={"height": "10px"}),
                        dbc.Row([
                            dbc.Col(dcc.Clipboard(
                                id="gene-list-text-copy-bubbleplot-00", 
                                style={"fontSize":20}), width=1),
                            dbc.Col(html.Button("Plot", 
                                   id="plot-genes-text-area-button-bubbleplot-00", 
                                   n_clicks=0)),
                        ])
                    ])
                ])
    ])
])
"""

heatmap = dbc.Tab(label='Heatmap', children=[
            html.Div([
                dbc.Row([
                    dbc.Col([
                        dcc.Graph(id="heatmap-normalized-gene-expression-00",
                            config={
                                'displaylogo': False,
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
                           # bulk_df_00.columns[bulk_df_00.columns.str.match('.*_pps$')],
                            [col for col in column_names_00 if col.endswith('_pps')],
                            ['D1m1_pps','D1m2_pps','PreD2_pps','PreD3_pps'],
                            id="drop-down-conditions-00",
                            multi=True,  
                            placeholder="Select conditions"),
                        html.Br(),
                        "Select genes",
                        dcc.Dropdown(
                            gene_list_00,
                            ['hmox1','sephs1','rpa1','stard10'],
                            id="drop-down-genes-00",
                            multi=True,
                            placeholder="Select genes"),
                        html.Div(style={"height": "10px"}),
                        dbc.Row([
                            dbc.Col(dcc.Clipboard(
                                id="gene-list-dd-copy-00", 
                                style={"fontSize":20}), width=1),
                            dbc.Col(html.Button("Plot", 
                                id="plot-genes-drop-down-button-00", 
                                n_clicks=0)),
                        ]),
                 
                        html.H3(html.Center("or")),
                
                        "Paste genes as CSV",
                        dcc.Textarea(
                            id="textarea-genes-00",
                            value='',
                            style={'width': '100%', 'height': 200}),
                        dbc.Row([
                            dbc.Col(dcc.Clipboard(
                                id="gene-list-text-copy-00", 
                                style={"fontSize":20}), width=1),
                            dbc.Col(html.Button("Plot", 
                                   id="plot-genes-text-area-button-00", 
                                   n_clicks=0)),
                        ])
                    ])
                ])
            ])
        ])

box_plot = dbc.Tab(label='Box plot', children=[
    html.Div([
        dbc.Row([
            dbc.Col([
                dcc.Graph(id="bargraph-normalized-gene-expression-00",
                    config={
                        'displaylogo': False,
                        'toImageButtonOptions': {'format': 'svg'}  
                    },
                    style={
                        #'width': '75%', 
                        'height': '90vh'}),
            ], width=9),
            dbc.Col([
                html.Br(),
                html.Br(),
                "Select conditions",
                dcc.Dropdown(
                    ['D1m','D3d','D6d','PreD','NonD'],
                    ['D1m','D3d','D6d'],
                #    style={'width': '60%'},
                    clearable=False, 
                    multi=True,
                    id="drop-down-conditions-for-bargraph-00",
                ),
                html.Br(),
                "Select genes",
                dcc.Dropdown(
         #           bulk_df_00['gene'],
                    gene_list_00,
                    ['adm','aadat','aagab'],
                    multi=True,
                  #  style={'width': '60%'},
                    id="drop-down-genes-for-bargraph-00",
                ),
                dcc.Clipboard(
                    id="gene-list-dd-copy-boxplot-00", 
                    style={"fontSize":20}
                ),
                html.Br(),
                "Scale",
                dcc.RadioItems(
                    ['Linear', 'Log'], 
                    'Linear', 
                    id="radio-item-yaxis-scale-00",
                ),
                html.Br(),
                html.Button("Plot", 
                        id="plot-button-boxplot-00", 
                        n_clicks=0)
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
                dcc.Input(id="input-page-size-00", type="number", min=1, max=200, value=20, debounce=True),
                dag.AgGrid(
                    id="grid-gene-expression-00",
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
                html.Button("Download CSV", id="button-download-csv-00", n_clicks=0),
            ], width=9),
            dbc.Col([
                html.Br(),
                html.Br(),
                "Select a condition",
                dcc.Dropdown(
                    [col for col in column_names_00 if col.endswith('_pps_log2fc')],
                    'PreD_D1m_pps_log2fc',
                    clearable=False,
                    id="drop-down-condition-for-table-00"
                ),
                html.Br(),
                "Select columns",
                dcc.Dropdown(
                    [],
                    [],
                    clearable=False,
                    multi=True,
                    id="drop-down-columns-for-table-00"
                ),
                html.Br(),
                html.Button("View", 
                    id="plot-button-table-00", 
                    n_clicks=0)
            ]),
        ])
    ])       
])

summary = dbc.Tab(label='Summary', children=[
    html.Div([
        html.Br(),
        html.H6("""
             Diapause is a state of suspended development that helps organisms survive extreme environments.
            How diapause protects living organisms is largely unknown. Using the African turquoise killifish  
            (Nothobranchius furzeri), we show that diapause preserves complex organisms for extremely long
            periods of time without trade-offs for subsequent adult growth, fertility, and life span. Transcriptome
            analyses indicate that diapause is an active state, with dynamic regulation of metabolism and
            organ development genes. The most up-regulated genes in diapause include Polycomb complex members.
            The chromatin mark regulated by Polycomb, H3K27me3, is maintained at key developmental genes in
            diapause, and the Polycomb member CBX7 mediates repression of metabolism and muscle genes in diapause.
            CBX7 is functionally required for muscle preservation and diapause maintenance.
            Thus, vertebrate diapause is a state of suspended life that is actively maintained by specific chromatin
            regulators, and this has implications for long-term organism preservation.
            """),
        html.Br(),
        html.A("DOI: 10.1126/science.aaw2601", 
               href="https://www.science.org/doi/10.1126/science.aaw2601", 
               target="_blank"),
        html.Br(),
        html.A("BioProject: PRJNA503701", 
               href="https://www.ncbi.nlm.nih.gov/bioproject/PRJNA503701", 
               target="_blank"),
    ])
])

layout = html.Div(id="layout-00", children=[
            dcc.Store(id="store-flag-00", data={"completed": False}),    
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

@callback(
    [Output("store-flag-00", "data"),
     Output("plot-button-boxplot-00", "n_clicks"),
     Output("plot-button-volcanoplot-00", "n_clicks"),
     Output("plot-button-table-00", "n_clicks"),
     Output("plot-genes-drop-down-button-00", "n_clicks")],
    Input("layout-00", "id"), 
    [State("store-flag-00", "data"),
     State("plot-button-boxplot-00", "n_clicks"),
     State("plot-button-volcanoplot-00", "n_clicks"),
     State("plot-button-table-00", "n_clicks"),
     State("plot-genes-drop-down-button-00", "n_clicks")]
)
def load_file(layout_id, flag, boxplot_clicks, volcanoplot_clicks, table_clicks, heatmap_clicks):
    global bulk_df_00
    global column_names_00
#    if not flag["running"] and bulk_df_00 is None:
    if bulk_df_00 is None:
            
            df = pd.read_csv('./assets/study_0/normalized_counts_and_log2fc_and_padj.csv')

            # Remove rows with NaN values
            df.dropna(inplace=True)

            # Find the smallest non-zero value
            min_nonzero = df['PreD_D6d_pps_padj'][df['PreD_D6d_pps_padj'] != 0].min()

            # Replace zeros with the smallest non-zero value
            df['PreD_D6d_pps_padj'] = df['PreD_D6d_pps_padj'].replace(0, min_nonzero)

            df['p_padj'] = -np.log10(df['PreD_D6d_pps_padj'])

            df['color'] = 'magenta'
            df.loc[(df['PreD_D6d_pps_log2fc'] > 0) & (df['PreD_D6d_pps_padj'] < 0.05), 'color'] = 'upregulated'
            df.loc[(df['PreD_D6d_pps_log2fc'] < 0) & (df['PreD_D6d_pps_padj'] < 0.05), 'color'] = 'downregulated'
            df.loc[(df['PreD_D6d_pps_padj'] > 0.05), 'color'] = 'not significant'

            #df = df.sort_values(by='gene', ascending=True)
            df = df.sort_values('gene', key=lambda x: x.str.lower())

            # Copy the DataFrame
            df_rounded_up = df.copy()

            # Identify numeric columns that do NOT end with _padj
            columns_to_round = [
                col for col in df.select_dtypes(include=['number']).columns 
                if not col.endswith('_padj')
            ]

            # Apply rounding to selected numeric columns
            df_rounded_up[columns_to_round] = df_rounded_up[columns_to_round].map(
                lambda x: np.ceil(x * 10) / 10
            )

            bulk_df_00 = df_rounded_up.copy()
            """
            gene_list = df['gene'].tolist()
            with open('gene_list.json', 'w') as f:
                 json.dump(gene_list, f)
            """

            """
            column_names = bulk_df_00.columns.tolist()
            with open('column_names.json', 'w') as f:
                json.dump(column_names, f)
            """
            # print("inside load file")
            flag["completed"] = True
            return flag, 1, 1, 1, 1
    return flag, boxplot_clicks, volcanoplot_clicks, table_clicks, heatmap_clicks

@callback(
        Output("volcano-plot-00","figure"), 
        [Input("plot-button-volcanoplot-00", "n_clicks"),
        Input("drop-down-genes-volcano-00","value")],
    [
        State("drop-down-condition-00","value"),
        State("radio-p-value-00","value"),
        State("radio-log2fc-00","value")
    ]
)
def update_volcano_plot(clicks, value_genes, value_drop_down, value_radio,  value_log2fc):
    global bulk_df_00
    m = value_drop_down.replace("log2fc","padj")
    # Find the smallest non-zero value
    min_nonzero = bulk_df_00[m][bulk_df_00[m] != 0].min()
    # Replace zeros with the smallest non-zero value
    bulk_df_00[m] = bulk_df_00[m].replace(0, min_nonzero)
    bulk_df_00['p_padj'] = -np.log10(bulk_df_00[m])
    
    bulk_df_00.loc[(bulk_df_00[value_drop_down] > 0) & (bulk_df_00[m] < float(value_radio)), 'color'] = 'upregulated'
    bulk_df_00.loc[(bulk_df_00[value_drop_down] < 0) & (bulk_df_00[m] < float(value_radio)), 'color'] = 'downregulated'
    bulk_df_00.loc[(bulk_df_00[m] > float(value_radio)), 'color'] = 'not significant'
    bulk_df_00.loc[(abs(bulk_df_00[value_drop_down]) < float(value_log2fc)), 'color'] = 'not significant'

    figure=px.scatter(
                    bulk_df_00,
                    x=value_drop_down, 
                    y="p_padj",
                    labels={value_drop_down:"log2(foldchange)","p_padj":"-log10(p)"}, 
                    opacity=0.35,
                    color="color",
                    color_discrete_map={'upregulated': '#E45756', 'downregulated': '#17BECF', 'not significant': 'gray'},
                    hover_name='gene',
                    hover_data={
                        'color':False,
                        value_drop_down:False,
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
        df_select = bulk_df_00.loc[bulk_df_00['gene'].isin(value_genes)]
        figure.add_trace(go.Scatter(
            x=df_select[value_drop_down],
            y=df_select['p_padj'],
            mode="markers+text",
            text=df_select['gene'],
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
        Output("drop-down-genes-volcano-00","value"),
        [Input("volcano-plot-00","clickData")],
        State("drop-down-genes-volcano-00","value")
)
def add_genes_to_drop_down_volcano(value_clicks, value_drop_down):
    trigger_id = ctx.triggered[0]["prop_id"].split(".")[0]
    #print(trigger_id)
    if trigger_id == "volcano-plot-00":
        if value_clicks != None:
            item_to_add = value_clicks['points'][0]['hovertext']
            #print(item_to_add)
            if item_to_add not in value_drop_down:
                value_drop_down.append(item_to_add)
            # elif item_to_add in value_drop_down:
            #    value_drop_down.remove(item_to_add)
    return value_drop_down    

@callback(
        [Output("grid-gene-expression-volcano-plot-00", "columnDefs"),
         Output("grid-gene-expression-volcano-plot-00", "rowData")],
        [Input("drop-down-condition-00","value"),
         Input("volcano-plot-00", "selectedData")]
)
def update_volcano_plot_grid(condition, selected_data):
    global bulk_df_00
    if bulk_df_00 is None:
        return [],[]
    else:
        if(selected_data!=None and len(selected_data['points']) != 0):
            gene_list = [item["hovertext"] for item in selected_data['points'] if item.get("hovertext") is not None]
            filtered_df = bulk_df_00[bulk_df_00['gene'].isin(gene_list)]
            rows = filtered_df.to_dict("records")
        else:    
            rows = bulk_df_00.to_dict("records")  # Show all rows if nothing is selected 
        first = condition.split("_")[0]
        first_columns = [col for col in bulk_df_00.columns if col.startswith(first) and col.endswith('_pps')]
        second = condition.split("_")[1]
        second_columns = [col for col in bulk_df_00.columns if col.startswith(second) and col.endswith('_pps')]
        padj = [condition.replace("log2fc","padj")]
        all_columns = ['gene'] + first_columns + second_columns + [condition] + padj
        columns = [{"field": i} for i in all_columns]

        return columns, rows

@callback(
    Output("gene-list-dd-copy-volcano-00", "content"),
    Input("gene-list-dd-copy-volcano-00", "n_clicks"),
    State("drop-down-genes-volcano-00", "value"),
)
def custom_copy_list(n_clicks, value):
    str_to_return = ""    
    for i in value:
        str_to_return = str_to_return + i + ","
    str_to_return = str_to_return[:-1]
    return str_to_return

@callback(
        Output("heatmap-normalized-gene-expression-00", "figure"), 
        [Input("plot-genes-drop-down-button-00", "n_clicks"), Input("plot-genes-text-area-button-00", "n_clicks")],
        [State("drop-down-conditions-00", "value"), State("drop-down-genes-00", "value"), State("textarea-genes-00", "value")]
)
def update_heatmap(clicks_dd, clicks_ta, list_of_conditions, list_of_genes_dd, list_of_genes_ta):
   
    global bulk_df_00
    if bulk_df_00 is None:
        return px.imshow(np.array([[]]))
    else:
        trigger_id = ctx.triggered_id
        
        list_of_genes = list_of_genes_ta
        list_of_genes = list_of_genes.replace(" ","")
        list_of_genes = list_of_genes.replace("\n","")
        list_of_genes = list_of_genes.replace("\t","")
        list_of_genes = list_of_genes.split(",")
        list_of_genes = list(set(list_of_genes))
        
        elements_to_remove = []
        for i in range(len(list_of_genes)):
            if list_of_genes[i] not in bulk_df_00['gene'].tolist():
                elements_to_remove.append(list_of_genes[i])
        for i in elements_to_remove:
            list_of_genes.remove(i)

        df_data = bulk_df_00.loc[bulk_df_00['gene'].isin(list_of_genes), list_of_conditions]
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
        
        list_of_genes = list_of_genes_dd

        df_data = bulk_df_00.loc[bulk_df_00['gene'].isin(list_of_genes), list_of_conditions]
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
        
        if(trigger_id == "plot-genes-text-area-button-00"): 
            fig = fig_1 
        else:
            fig = fig_2
        return fig

@callback(
    Output("gene-list-dd-copy-00", "content"),
    Input("gene-list-dd-copy-00", "n_clicks"),
    State("drop-down-genes-00", "value"),
)
def custom_copy(n_clicks, value):
    str_to_return = ""    
    for i in value:
        str_to_return = str_to_return + i + ","
    str_to_return = str_to_return[:-1]
    return str_to_return

@callback(
    Output("gene-list-text-copy-00", "content"),
    Input("gene-list-text-copy-00", "n_clicks"),
    State("textarea-genes-00", "value"),
)
def custom_copy(n_clicks, value):
    return value


@callback(
    Output("grid-gene-expression-00", "exportDataAsCsv"),
    Input("button-download-csv-00", "n_clicks"),
)
def export_data_as_csv(n_clicks):
    if n_clicks:
        return True
    return False

@callback(
    Output("grid-gene-expression-00", "dashGridOptions"),
    Input("input-page-size-00", "value"),
    State("grid-gene-expression-00", "dashGridOptions"),
)
def update_page_size(page_size, grid_options):
    page_size = 1 if page_size is None else page_size
    grid_options["paginationPageSize"] = page_size
    return grid_options

@callback(
    Output("drop-down-columns-for-table-00", "options"),
    Output("drop-down-columns-for-table-00", "value"),
    Input("drop-down-condition-for-table-00", "value")
)
def update_item_dropdown(condition):
    first = condition.split("_")[0]
    first_columns = [col for col in column_names_00 if col.startswith(first) and col.endswith('_pps')]
    second = condition.split("_")[1]
    second_columns = [col for col in column_names_00 if col.startswith(second) and col.endswith('_pps')]
    padj = [condition.replace("log2fc","padj")]
    all_columns = ['gene'] + first_columns + second_columns + [condition] + padj
    return all_columns, all_columns

@callback(
    Output("grid-gene-expression-00", "columnDefs"),
    Output("grid-gene-expression-00", "rowData"),
    Input("plot-button-table-00", "n_clicks"),
    State("drop-down-columns-for-table-00", "value"),
    State("grid-gene-expression-00", "rowData")
)
def update_grid(clicks, conditions, rowdata):
    global bulk_df_00
    global column_names_00
    if bulk_df_00 is not None:
        return [{'field': f} for f in conditions], bulk_df_00.to_dict("records")
    else:
        return [],[]
  
@callback(
    Output("bargraph-normalized-gene-expression-00", "figure"),
    Input("plot-button-boxplot-00", "n_clicks"),
    [State("drop-down-conditions-for-bargraph-00","value"),
     State("drop-down-genes-for-bargraph-00", "value"),
     State("radio-item-yaxis-scale-00", "value"),
     State("store-flag-00", "data")]
)
def update_box_plot(clicks, conditions, genes, radio_value, flag):
    #global bulk_df_00
    #if bulk_df_00 is None or flag["completed"] == False:
    #    return px.box()
    """
    df_transposed = bulk_df_00.copy()
    df_transposed = df_transposed.set_index('gene').T
    df_transposed = df_transposed[df_transposed.index.str.contains('pps', na=False)]
    df_transposed = df_transposed.reset_index()
    df_transposed.rename(columns={'index': 'condition'}, inplace=True)
    df_transposed['condition'] = df_transposed['condition'].str.replace(r'D1m\d_pps', 'D1m_pps', regex=True)
    df_transposed['condition'] = df_transposed['condition'].str.replace(r'D3d\d_pps', 'D3d_pps', regex=True)
    df_transposed['condition'] = df_transposed['condition'].str.replace(r'D6d\d_pps', 'D6d_pps', regex=True)
    df_transposed['condition'] = df_transposed['condition'].str.replace(r'NonD\d_pps', 'NonD_pps', regex=True)
    df_transposed['condition'] = df_transposed['condition'].str.replace(r'PreD\d_pps', 'PreD_pps', regex=True)
    
    df_transposed.to_json('df_transposed_00.json', orient='columns')
    """
    df_transposed = pd.read_json('./assets/study_0/df_transposed_00.json', orient='columns')
    if conditions==None or len(genes)==0:
        return {} 
    for i in range(len(conditions)):
        conditions[i] = conditions[i] + '_pps'
    if type(genes)==str:
        cols = [genes] + ['condition']
    else:
        cols = genes + ['condition']
    df_tmp = df_transposed[cols].copy()
    
    # This is done to resolve the issue of log(0) = infinity
    df_tmp.replace(0.0, 0.01, inplace=True)

    df_tmp = df_tmp[df_tmp['condition'].isin(conditions)]
    figure = px.box(df_tmp,color='condition')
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
    Output("gene-list-dd-copy-boxplot-00", "content"),
    Input("gene-list-dd-copy-boxplot-00", "n_clicks"),
    State("drop-down-genes-for-bargraph-00", "value"),
)
def custom_copy_list(n_clicks, value):
    str_to_return = ""    
    for i in value:
        str_to_return = str_to_return + i + ","
    str_to_return = str_to_return[:-1]
    return str_to_return

"""
@callback(
    Output('gene-list-text-copy-volcano', "content"),
    Input('gene-list-text-copy-volcano', "n_clicks"),
    State('textarea-genes-volcano', "value"),
)
def custom_copy(n_clicks, value):
    return value
"""

"""    
@callback(
    Output('bargraph-normalized-gene-expression', 'figure'),
    [Input('drop-down-conditions-for-bargraph','value'),
     Input('drop-down-genes-for-bargraph', 'value')]
)
def update_box_plot(contrast, genes):
    if contrast==None or len(genes)==0:
        return {} 
    condition_1 = contrast.split("_")[0] + '_pps'
    condition_2 = contrast.split("_")[1] + '_pps'
    if type(genes)==str:
        cols = [genes] + ['condition']
    else:
        cols = genes + ['condition']
    df_tmp = df_transposed[cols].copy()
    df_tmp = df_tmp[df_tmp['condition'].isin([condition_1, condition_2])]
    figure = px.box(df_tmp,color='condition')
    figure.update_traces(boxpoints='all', jitter=0.1)
    figure.update_layout(
    legend={
        'x': 0.5,  # Horizontal position (0 to 1)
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
    return figure
"""

"""    
@callback(
    Output('ma-plot','figure'),
    [Input('drop-down-condition-ma-plot','value'),
    Input('radio-p-value-ma-plot','value'),
    Input('drop-down-genes-ma','value')]
)
def update_ma_plot(value_drop_down, value_radio, value_genes):
    m = value_drop_down.replace("log2fc","padj")
    # Find the smallest non-zero value
    min_nonzero = df[m][df[m] != 0].min()
    # Replace zeros with the smallest non-zero value
    df[m] = df[m].replace(0, min_nonzero)
    df['p_padj'] = -np.log10(df[m])
    df.loc[(df[value_drop_down] > 0) & (df[m] < float(value_radio)), 'color'] = 'upregulated'
    df.loc[(df[value_drop_down] < 0) & (df[m] < float(value_radio)), 'color'] = 'downregulated'
    df.loc[(df[m] > float(value_radio)), 'color'] = 'not significant'
   
    col1 = value_drop_down.split('_')[0]+'_pps'
    col2 = value_drop_down.split('_')[1]+'_pps'
    df['mean'] = df[[value_drop_down.split('_')[0]+'1_pps', 
                     value_drop_down.split('_')[0]+'2_pps', 
                     value_drop_down.split('_')[0]+'3_pps', 
                     value_drop_down.split('_')[1]+'1_pps', 
                     value_drop_down.split('_')[1]+'2_pps', 
                     value_drop_down.split('_')[1]+'3_pps']].mean(axis=1)
 
    figure=px.scatter(
                    df,
                    x='mean', 
                    y=value_drop_down,
                    labels={value_drop_down:"log2(foldchange)"}, 
                    opacity=0.35,
                    color="color",
                    hover_name='gene',
                    hover_data={
                        'color':False,
                        value_drop_down:False,
                        'mean':False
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
        df_select = df.loc[df['gene'].isin(value_genes)]
        figure.add_trace(go.Scatter(
            x=df_select['mean'],
            y=df_select[value_drop_down],
            mode="markers+text",
            text=df_select['gene'],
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
"""
    
"""    
@callback(
        Output('drop-down-genes-ma','value'),
        [Input('ma-plot','clickData'),
        Input('drop-down-genes-ma','value')]
)
def add_genes_to_drop_down_ma(value_clicks, value_drop_down):
    trigger_id = ctx.triggered[0]["prop_id"].split(".")[0]
    #print(trigger_id)
    if trigger_id == "ma-plot":
        if value_clicks != None:
            item_to_add = value_clicks['points'][0]['hovertext']
            #print(item_to_add)
            if item_to_add not in value_drop_down:
                value_drop_down.append(item_to_add)
            # elif item_to_add in value_drop_down:
            #    value_drop_down.remove(item_to_add)
    return value_drop_down    
"""