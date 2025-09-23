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

dash.register_page(__name__, title="Vertebrate diapause preserves organisms long term through Polycomb complex members")

bulk_df_00 = None
bulk_df_T_counts_00 = None
bulk_df_T_tpm_00 = None

column_names = pd.read_csv('./assets/study_00/column_names.csv')
column_names_00 = column_names['0'].to_list()

#---------------------------------------------

volcano_plot = dbc.Tab(label='Volcano plot', children=[   
    html.Div([
        dbc.Row([ 
            dbc.Col([
                dcc.Graph(
                    id="volcano-plot-00",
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
                    id="grid-gene-expression-volcano-plot-00",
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
                    [{'label': 'pre-diapause vs diapause day-3', 'value': 'PreD_vs_D3d'}, {'label': 'pre-diapause(PreD) vs diapause 6-day(D6d)', 'value': 'PreD_vs_D6d'}, {'label': 'pre-diapause(PreD) vs diapause 1-month(D1m)', 'value': 'PreD_vs_D1m'}, {'label': 'non-diapause(NonD) vs diapause 3-day(D3d)', 'value': 'NonD_vs_D3d'}, {'label': 'non-diapause(NonD) vs diapause 6-day(D6d)', 'value': 'NonD_vs_D6d'}, {'label': 'non-diapause(NonD) vs diapause 1-month(D1m)', 'value': 'NonD_vs_D1m'}, {'label': 'pre-diapause(PreD) vs non-diapause(NonD)', 'value': 'PreD_vs_NonD'}],
                    'PreD_vs_D6d',
                    placeholder="Select an option...",
                    clearable=False, 
                    id="drop-down-condition-00"
                ),
                html.Br(),
                "Select genes",
                dcc.Dropdown(
                    shared.gene_list,
                    ['sephs1', 'rpa1', 'stard10'],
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
                        {"label": "p < 0.1", "value": 0.1},
                        {"label": "p < 0.05", "value": 0.05},
                        {"label": "p < 0.01", "value": 0.01},
                        {"label": "p < 0.001", "value": 0.001}],
                    inline=True,
                    value=0.01,
                    id="radio-p-value-00"
                ),

                html.Br(),

                "Select cutoff for log2(fold change)",
                dcc.Slider(0, 6, 0.5,
                    value=2,
                    id="slider-log2fc-00"
                ),

                html.Br(),
                html.Button("Plot", 
                        id="plot-button-volcanoplot-00", 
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
                        dcc.Graph(id="heatmap-normalized-gene-expression-00",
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
                            [{'label': 'pre-diapause 1', 'value': 'PreD1'}, {'label': 'pre-diapause 2', 'value': 'PreD2'}, {'label': 'pre-diapause 3', 'value': 'PreD3'}, {'label': 'non-diapause 1', 'value': 'NonD1'}, {'label': 'non-diapause 2', 'value': 'NonD2'}, {'label': 'non-diapause 3', 'value': 'NonD3'}, {'label': 'diapause 3-day 1', 'value': 'D3d1'}, {'label': 'diapause 3-day 2', 'value': 'D3d2'}, {'label': 'diapause 3-day 3', 'value': 'D3d3'}, {'label': 'diapause 6-day 1', 'value': 'D6d1'}, {'label': 'diapause 6-day 2', 'value': 'D6d2'}, {'label': 'diapause 6-day 3', 'value': 'D6d3'}, {'label': 'diapause 1-month 1', 'value': 'D1m1'}, {'label': 'diapause 1-month 2', 'value': 'D1m2'}, {'label': 'diapause 1-month 3', 'value': 'D1m3'}],
                            ['D1m1', 'D1m2', 'PreD2', 'PreD3'],
                            id="drop-down-conditions-00",
                            multi=True,  
                            placeholder="Select conditions"),
                        html.Br(),
                        "Select genes",
                        dcc.Dropdown(
                            shared.gene_list,
                            ['sephs1', 'rpa1', 'stard10'],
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
#---------------------------------------------

box_plot = dbc.Tab(label='Box plot', children=[
    html.Div([
        dbc.Row([
            dbc.Col([
                dcc.Graph(id="bargraph-normalized-gene-expression-00",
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
                    [{'label': 'Pre-diapause', 'value': 'PreD'}, {'label': 'diapause 6-day', 'value': 'D6d'}, {'label': 'diapause 1-month', 'value': 'D1m'}, {'label': 'diapause 3-day', 'value': 'D3d'}, {'label': 'non-diapause', 'value': 'NonD'}],
                    ['D6d', 'PreD'],
                    clearable=False, 
                    multi=True,
                    id="drop-down-conditions-for-bargraph-00",
                ),
                html.Br(),
                "Select genes",
                dcc.Dropdown(
                    shared.gene_list,
                    ['sephs1', 'rpa1', 'stard10'],
                    multi=True,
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
                "Gene expression metric",
                dcc.RadioItems(
                    ['Normalized counts', 'TPM (transcripts per million)'], 
                    'Normalized counts', 
                    id="radio-item-yaxis-metric-00",
                ),
                html.Br(),
                html.Button("Plot", 
                        id="plot-button-boxplot-00", 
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
                dbc.Row([
                    dbc.Col(html.Button("Download as CSV", 
                        id="button-download-csv-00", 
                        n_clicks=0), width=1),
                    "Copy genes",
                    dbc.Col( 
                        dcc.Clipboard(
                        id="button-copy-genes-00", 
                        style={"fontSize":20}), 
                        ),
                ]),
            ], width=9),
            dbc.Col([
                html.Br(),
                html.Br(),
                "Select a condition",
                dcc.Dropdown(
                    [{'label': 'pre-diapause(PreD) vs diapause 3-day(D3d)', 'value': 'PreD_vs_D3d'}, {'label': 'pre-diapause(PreD) vs diapause 6-day(D6d)', 'value': 'PreD_vs_D6d'}, {'label': 'pre-diapause(PreD) vs diapause 1-month(D1m)', 'value': 'PreD_vs_D1m'}, {'label': 'non-diapause(NonD) vs diapause 3-day(D3d)', 'value': 'NonD_vs_D3d'}, {'label': 'non-diapause(NonD) vs diapause 6-day(D6d)', 'value': 'NonD_vs_D6d'}, {'label': 'non-diapause(NonD) vs diapause 1-month(D1m)', 'value': 'NonD_vs_D1m'}, {'label': 'pre-diapause(PreD) vs non-diapause(NonD)', 'value': 'PreD_vs_NonD'}],
                    'PreD_vs_D1m',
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

#---------------------------------------------

summary = dbc.Tab(label='Summary', children=[
    html.Div([
        html.Br(),
        dcc.Markdown(
                '''
                Diapause is a state of suspended development that helps organisms survive extreme environments.
                How diapause protects living organisms is largely unknown. Using the African turquoise killifish
                (_Nothobranchius furzeri_), we show that diapause preserves complex organisms for extremely long
                periods of time without trade-offs for subsequent adult growth, fertility, and life span. Transcriptome
                analyses indicate that diapause is an active state, with dynamic regulation of metabolism and
                organ development genes. The most up-regulated genes in diapause include Polycomb complex members.
                The chromatin mark regulated by Polycomb, H3K27me3, is maintained at key developmental genes in
                diapause, and the Polycomb member CBX7 mediates repression of metabolism and muscle genes in diapause.
                CBX7 is functionally required for muscle preservation and diapause maintenance.
                Thus, vertebrate diapause is a state of suspended life that is actively maintained by specific chromatin
                regulators, and this has implications for long-term organism preservation.
                '''
                ),
        html.A("DOI: 10.1126/science.aaw2601", 
               href="https://www.science.org/doi/10.1126/science.aaw2601", 
               target="_blank"),
        html.Br(),
        html.A("BioProject: PRJNA503701", 
               href="https://www.ncbi.nlm.nih.gov/bioproject/PRJNA503701", 
               target="_blank"),
    ])
])

#---------------------------------------------

layout = html.Div(id="layout-00", children=[
            dcc.Store(id="store-flag-00", data=[{"completed": False}]),    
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
    Output("store-flag-00", "data"),
    Input("layout-00", "id"), 
    State("store-flag-00", "data")
)
def load_file(layout_id, flag_data):

    global bulk_df_00, bulk_df_T_counts_00, bulk_df_T_tpm_00

    if bulk_df_00 is None or bulk_df_T_counts_00 is None or bulk_df_T_tpm_00 is None:

        bulk_df_T_counts_00 = pd.read_csv('./assets/study_00/df_T_counts.csv')

        bulk_df_T_tpm_00 = pd.read_csv('./assets/study_00/df_T_tpm.csv')

        bulk_df_00 = pd.read_csv('./assets/study_00/df_T_counts.csv')

        bulk_df_00 = bulk_df_00.drop('condition', axis=1)
        bulk_df_00 = bulk_df_00.T
        bulk_df_00.columns = bulk_df_00.iloc[0]
        bulk_df_00 = bulk_df_00[1:]
        bulk_df_00.index.name = 'gene_id'
        bulk_df_00 = bulk_df_00.reset_index()
        bulk_df_00 = bulk_df_00.sort_values(by="gene_id", key=lambda col: col.str.lower())

        # convert columns type to numeric wherever possible
        bulk_df_00 = bulk_df_00.apply(pd.to_numeric, errors='ignore')

        columns_to_round = [
            col for col in bulk_df_00.select_dtypes(include=['number']).columns 
            if not col.endswith('_padj')
        ]

        # Apply rounding to selected numeric columns
        bulk_df_00[columns_to_round] = bulk_df_00[columns_to_round].map(
            lambda x: np.ceil(x * 10) / 10
        )

        flag_data=[{"completed":True}]

        return flag_data

    return flag_data

#---------------------------------------------

# callback to plot volcano plot
@callback(
    Output("volcano-plot-00", "figure"),    
    Input("plot-button-volcanoplot-00", "n_clicks"),
    Input("drop-down-genes-volcano-00", "value"),
    State("drop-down-condition-00", "value"),
    State("radio-p-value-00", "value"),
    State("slider-log2fc-00", "value")
)
def update_volcano_plot(clicks, value_genes, value_drop_down, value_p, value_log2fc):
    global bulk_df_00

    if bulk_df_00 is None:
        return go.Figure()

    tmp_df = bulk_df_00.copy()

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
    Output("drop-down-genes-volcano-00","value"),
    Input("volcano-plot-00","clickData"),
    State("drop-down-genes-volcano-00","value")
)
def add_genes_to_drop_down_volcano(value_clicks, value_drop_down):
    trigger_id = ctx.triggered[0]["prop_id"].split(".")[0]
    if trigger_id == "volcano-plot-00":
        if value_clicks != None:
            item_to_add = value_clicks['points'][0]['hovertext']
            if item_to_add not in value_drop_down:
                value_drop_down.append(item_to_add)
    return value_drop_down

#---------------------------------------------

# Update table(grid) based on the selection 

@callback(
    Output("grid-gene-expression-volcano-plot-00", "columnDefs"),
    Output("grid-gene-expression-volcano-plot-00", "rowData"),
    Input("volcano-plot-00", "selectedData"),
    Input("plot-button-volcanoplot-00", "n_clicks"),
    State("drop-down-condition-00","value")
)
def update_volcano_plot_grid(selected_data, clicks, condition):
    global bulk_df_00
    if bulk_df_00 is None:
        return [],[]
    else:
        first = condition.split("_vs_")[0]
        first_columns = [col for col in bulk_df_00.columns if col.startswith(first) and col.endswith(('1','2','3','4'))]

        second = condition.split("_vs_")[1]
        second_columns = [col for col in bulk_df_00.columns if col.startswith(second) and col.endswith(('1','2','3','4'))]

        all_columns = ['gene_id'] + first_columns + second_columns + [condition+"_log2FC"] + [condition+"_padj"]

        columns = [{"field": i} for i in all_columns]

        if(selected_data!=None and len(selected_data['points']) != 0):
            gene_list = [item["hovertext"] for item in selected_data['points'] if item.get("hovertext") is not None]
            filtered_df = bulk_df_00[bulk_df_00['gene_id'].isin(gene_list)]
            rows = filtered_df.to_dict("records")
        elif(selected_data!=None and len(selected_data['points']) == 0):
            rows = []
        elif((selected_data==None)):    
            rows = bulk_df_00.to_dict("records")  # Show all rows if nothing is selected 

        return columns, rows   

#---------------------------------------------        

# callback to copy genes from the drop down list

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

#---------------------------------------------

# plot heatmap on clicking 'plot'

@callback(
    Output("heatmap-normalized-gene-expression-00", "figure"), 
    Input("plot-genes-drop-down-button-00", "n_clicks"), 
    Input("plot-genes-text-area-button-00", "n_clicks"),
    State("drop-down-conditions-00", "value"), 
    State("drop-down-genes-00", "value"), 
    State("textarea-genes-00", "value")
)
def update_heatmap(clicks_dd, clicks_ta, list_of_conditions, list_of_genes_dd, list_of_genes_ta):

    global bulk_df_00
    if bulk_df_00 is None:
        return px.imshow(np.array([[]]))
    else:
        trigger_id = ctx.triggered_id

        # gene from drop down
        list_of_genes = [gene for gene in list_of_genes_dd if gene in set(bulk_df_00['gene_id'])]

        gene_df = pd.DataFrame({'gene_id': list_of_genes})
        df_data = gene_df.merge(bulk_df_00, on='gene_id', how='left')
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

        list_of_genes = [gene for gene in list_of_genes_ta if gene in set(bulk_df_00['gene_id'])]

        gene_df = pd.DataFrame({'gene_id': list_of_genes})
        df_data = gene_df.merge(bulk_df_00, on='gene_id', how='left')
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

        if(trigger_id == "plot-genes-drop-down-button-00"): 
            fig = fig_1 
        else:
            fig = fig_2

        return fig

#---------------------------------------------        

# copy genes from drop down menu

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

#---------------------------------------------

# copy genes from text area

@callback(
    Output("gene-list-text-copy-00", "content"),
    Input("gene-list-text-copy-00", "n_clicks"),
    State("textarea-genes-00", "value"),
)
def custom_copy(n_clicks, value):
    return value

#---------------------------------------------
# export table data as csv

@callback(
    Output("grid-gene-expression-00", "exportDataAsCsv"),
    Input("button-download-csv-00", "n_clicks"),
)
def export_data_as_csv(n_clicks):
    if n_clicks:
        return True
    return False


#---------------------------------------------
# copy genes from table

@callback(
    Output("button-copy-genes-00", "content"),
    Input("button-copy-genes-00", "n_clicks"),
    State("grid-gene-expression-00", "virtualRowData"),
)
def get_virtual_data(nclicks, virtual):
    if virtual is None:
        return ""
    result = [d['gene_id'] for d in virtual]
    return str(result).replace("[","").replace("]","").replace("'","")

#---------------------------------------------

# change page size, no. of rows which are displayed

@callback(
    Output("grid-gene-expression-00", "dashGridOptions"),
    Input("input-page-size-00", "value"),
    State("grid-gene-expression-00", "dashGridOptions"),
)
def update_page_size(page_size, grid_options):
    page_size = 1 if page_size is None else page_size
    grid_options["paginationPageSize"] = page_size
    return grid_options

#---------------------------------------------    

# update column dropdown based on condition selected

@callback(
    Output("drop-down-columns-for-table-00", "options"),
    Output("drop-down-columns-for-table-00", "value"),
    Input("drop-down-condition-for-table-00", "value")
)
def update_item_dropdown(condition):

    first = condition.split("_vs_")[0]
    first_columns = [col for col in column_names_00 if col.startswith(first) and col.endswith(('1','2','3','4'))]  

    second = condition.split("_vs_")[1]
    second_columns = [col for col in column_names_00 if col.startswith(second) and col.endswith(('1','2','3','4'))]

    all_columns = ['gene_id'] + first_columns + second_columns + [condition+"_log2FC"] + [condition+"_padj"]

    return all_columns, all_columns

#---------------------------------------------    

# callback to update contents of the table on clicking view

@callback(
    Output("grid-gene-expression-00", "columnDefs"),
    Output("grid-gene-expression-00", "rowData"),
    Input("plot-button-table-00", "n_clicks"),
    State("drop-down-columns-for-table-00", "value"),
    State("grid-gene-expression-00", "rowData")
)
def update_grid(clicks, conditions, rowdata):
    global bulk_df_00, column_names_00

    if bulk_df_00 is None:
        return [],[]

    # Take a copy to round of
    table = bulk_df_00.copy()

    # Select columns that do NOT end with '_padj'
    cols_to_round = [col for col in table.columns if not col.endswith(('_padj','gene_id'))]

    # Round only those columns
    table[cols_to_round] = table[cols_to_round].round(2)

    return [{'field': f} for f in conditions], table.to_dict("records")

#---------------------------------------------

@callback(
    Output("bargraph-normalized-gene-expression-00", "figure"),
    Input("plot-button-boxplot-00", "n_clicks"),
    State("drop-down-conditions-for-bargraph-00","value"),
    State("drop-down-genes-for-bargraph-00", "value"),
    State("radio-item-yaxis-scale-00", "value"),
    State("radio-item-yaxis-metric-00", "value"),
)
def update_box_plot(clicks, conditions, genes, radio_value, metric):
    global bulk_df_T_counts_00, bulk_df_T_tpm_00

    if bulk_df_T_tpm_00 is None or bulk_df_T_counts_00 is None:
        return {}

    if metric=="Normalized counts":
        df_transposed = bulk_df_T_counts_00
    elif metric=="TPM (transcripts per million)":
        df_transposed = bulk_df_T_tpm_00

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

#---------------------------------------------