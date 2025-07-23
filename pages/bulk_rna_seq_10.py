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

pd.set_option('future.no_silent_downcasting', True) 

dash.register_page(__name__, title="Multi-tissue transcriptomic aging atlas reveals predictive aging biomarkers in the killifish")

bulk_df_10 = None

column_names_10 = []
with open('./assets/study_10/column_names.json', 'r') as f:
    column_names_10 = json.load(f)

gene_list_10 = shared.gene_list

#--------------------------------------------------------------------------------

summary = dbc.Tab(label='Summary', children=[
    html.Div([
        html.Br(),
        dcc.Markdown(
            '''
            Aging is associated with progressive tissue dysfunction, leading to frailty and mortality. 
            Characterizing aging features, such as changes in gene expression and dynamics, shared 
            across tissues or specific to each tissue, is crucial for understanding systemic and local factors 
            contributing to the aging process. We performed RNA-sequencing on 13 tissues at 6 different 
            ages in the African turquoise killifish, the shortest-lived vertebrate that can be raised in captivity. 
            This comprehensive, sex-balanced 'atlas' dataset reveals the varying strength of sex-age 
            interactions across killifish tissues and identifies age-altered biological pathways that are 
            evolutionarily conserved. Demonstrating the utility of this resource, we discovered that the 
            killifish head kidney exhibits a myeloid bias during aging, a phenomenon more pronounced in 
            females than in males. In addition, we developed tissue-specific 'transcriptomic clocks' and 
            identified biomarkers predictive of chronological age. We show the importance of sex-specific 
            clocks for selected tissues and use the tissue clocks to evaluate a dietary intervention in the 
            killifish. Our work provides a comprehensive resource for studying aging dynamics across 
            tissues in the killifish, a powerful vertebrate aging model.
            '''),
        html.A("DOI: https://doi.org/10.1101/2025.01.28.635350", 
               href="https://doi.org/10.1101/2025.01.28.635350", 
               target="_blank"),
        html.Br(),
        html.A("GEO: ", 
               href="", 
               target="_blank"),
    ])
])

#--------------------------------------------------------------------------------

heatmap = dbc.Tab(label='Heatmap', children=[
            html.Div([
                dbc.Row([
                    dbc.Col([
                        dcc.Graph(id="heatmap-normalized-gene-expression-10",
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
                           # [col for col in column_names_10 if col.endswith('_pps')],
                            [item for item in column_names_10 if re.search(r'[^0-9]\d$', item)],
                            ["Gut_F_1_1", "Gut_F_1_2", "Gut_F_1_3", "Gut_F_1_4", "Gut_F_1_5", "Gut_F_1_6", "Gut_F_2_1", "Gut_F_2_2", "Gut_F_2_3", "Gut_F_2_4", "Gut_F_2_5", "Gut_F_2_6", "Gut_F_3_1", "Gut_F_3_2", "Gut_F_3_3", "Gut_F_4_1", "Gut_F_4_2", "Gut_F_4_3", "Gut_F_4_4","Gut_F_5_1", "Gut_F_5_2", "Gut_F_5_3", "Gut_F_5_4", ],
                            id="drop-down-conditions-10",
                            multi=True,  
                            placeholder="Select conditions"),
                        html.Br(),
                        "Select genes",
                        dcc.Dropdown(
                            gene_list_10,
                            ['LOC107373777','LOC107383282'],
                            id="drop-down-genes-10",
                            multi=True,
                            placeholder="Select genes"),
                        html.Div(style={"height": "10px"}),
                        dbc.Row([
                            dbc.Col(dcc.Clipboard(
                                id="gene-list-dd-copy-10", 
                                style={"fontSize":20}), width=1),
                            dbc.Col(html.Button("Plot", 
                                id="plot-genes-drop-down-button-10", 
                                n_clicks=0)),
                        ]),
                 
                        html.H3(html.Center("or")),
                
                        "Paste genes as CSV",
                        dcc.Textarea(
                            id="textarea-genes-10",
                            value='',
                            style={'width': '100%', 'height': 200}),
                        dbc.Row([
                            dbc.Col(dcc.Clipboard(
                                id="gene-list-text-copy-10", 
                                style={"fontSize":20}), width=1),
                            dbc.Col(html.Button("Plot", 
                                   id="plot-genes-text-area-button-10", 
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
                        dcc.Graph(id="lg-normalized-gene-expression-10",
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
                            sorted(set(['_'.join(item.split('_')[:2]) for item in column_names_10])),
                            ["Gut_F"],
                            id="lg-drop-down-conditions-10",
                            multi=True,  
                            placeholder="Select conditions"),
                        html.Br(),
                        "Select genes",
                        dcc.Dropdown(
                            gene_list_10,
                            ['LOC107383282'],
                            id="lg-drop-down-genes-10",
                            multi=True,
                            placeholder="Select genes"),
                        html.Div(style={"height": "10px"}),
                        dbc.Row([
                            dbc.Col(dcc.Clipboard(
                                id="lg-gene-list-dd-copy-10", 
                                style={"fontSize":20}), width=1),
                            dbc.Col(html.Button("Plot", 
                                id="lg-plot-genes-drop-down-button-10", 
                                n_clicks=0)),
                        ]),
                    ])
                ])
            ])
        ])

#--------------------------------------------------------------------------------

box_plot = dbc.Tab(label='Box plot', children=[
    html.Div([
        dbc.Row([
            dbc.Col([
                dcc.Graph(id="bargraph-normalized-gene-expression-10",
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
                    sorted(set(['_'.join(item.split('_')[:3]) for item in column_names_10])),
                    ["Gut_F_1","Gut_F_2"],
                    clearable=False, 
                    multi=True,
                    id="drop-down-conditions-for-bargraph-10",
                ),
                html.Br(),
                "Select genes",
                dcc.Dropdown(
                    gene_list_10,
                    ["isyna1", "purg"],
                    multi=True,
                    id="drop-down-genes-for-bargraph-10",
                ),
                dcc.Clipboard(
                    id="gene-list-dd-copy-boxplot-10", 
                    style={"fontSize":20}
                ),
                html.Br(),
                "Scale",
                dcc.RadioItems(
                    ['Linear', 'Log'], 
                    'Linear', 
                    id="radio-item-yaxis-scale-10",
                ),
                html.Br(),
                "Gene expression metric",
                dcc.RadioItems(
                    ['Raw counts', 'TPM (transcripts per million)'], 
                    'Raw counts', 
                    id="radio-item-yaxis-metric-10",
                ),
                html.Br(),
                html.Button("Plot", 
                        id="plot-button-boxplot-10", 
                        n_clicks=0)
            ])
        ])
    ])
]) 

#--------------------------------------------------------------------------------

layout = html.Div(id="layout-10", children=[
            dcc.Store(id="store-flag-10", data=[{"completed": False}]),    
            html.Br(style={"margin": "0", "padding": "0"}),
            dbc.Tabs([
                summary,
                heatmap,
                linegraph,
                box_plot
            ]),
            html.Br(),
            html.Br()
        ])

#--------------------------------------------------------------------------------

@callback(
    [Output("store-flag-10", "data")],
    Input("layout-10", "id"), 
    [State("store-flag-10", "data")]
)
def load_file(layout_id, flag_data):
    global bulk_df_10
#    if not flag["running"] and bulk_df_10 is None:
    if bulk_df_10 is None:
            
            df = pd.read_csv('./assets/study_10/stanford_data_results.csv')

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

            bulk_df_10 = df_rounded_up.copy()

            

            # Remove rows with NaN values
            # df.dropna(subset=['5w_WT_female_vs_25w_WT_female_padj'], inplace=True)

            # Find the smallest non-zero value
            # min_nonzero = df['5w_WT_female_vs_25w_WT_female_padj'][df['5w_WT_female_vs_25w_WT_female_padj'] != 0].min()

            # Replace zeros with the smallest non-zero value
            # df['5w_WT_female_vs_25w_WT_female_padj'] = df['5w_WT_female_vs_25w_WT_female_padj'].replace(0, min_nonzero)

            # df['p_padj'] = -np.log10(df['5w_WT_female_vs_25w_WT_female_padj'])

            # df['color'] = 'magenta'
            # df.loc[(df['5w_WT_female_vs_25w_WT_female_log2FC'] > 0) & (df['5w_WT_female_vs_25w_WT_female_padj'] < 0.05), 'color'] = 'upregulated'
            # df.loc[(df['5w_WT_female_vs_25w_WT_female_log2FC'] < 0) & (df['5w_WT_female_vs_25w_WT_female_padj'] < 0.05), 'color'] = 'downregulated'
            # df.loc[(df['5w_WT_female_vs_25w_WT_female_padj'] > 0.05), 'color'] = 'not significant'

            
            #df = df.sort_values(by='gene', ascending=True)
            df = df.sort_values('gene_id', key=lambda x: x.str.lower())

            """
            gene_list = df['gene_id'].tolist()
            with open('gene_list.json', 'w') as f:
                 json.dump(gene_list, f)
                     
            column_names = bulk_df_10.columns.tolist()
            with open('column_names.json', 'w') as f:
                json.dump(column_names, f)
            """

            flag_data=[{"completed":True}]
            return flag_data
    return flag_data

#--------------------------------------------------------------------------------

@callback(
        Output("heatmap-normalized-gene-expression-10", "figure"), 
        [Input("plot-genes-drop-down-button-10", "n_clicks"), Input("plot-genes-text-area-button-10", "n_clicks")],
        [State("drop-down-conditions-10", "value"), State("drop-down-genes-10", "value"), State("textarea-genes-10", "value")]
)
def update_heatmap(clicks_dd, clicks_ta, list_of_conditions, list_of_genes_dd, list_of_genes_ta):
   
    global bulk_df_10
    if bulk_df_10 is None:
        return px.imshow(np.array([[]]))
    else:
        trigger_id = ctx.triggered_id
        
        # gene from drop down
        list_of_genes = [gene for gene in list_of_genes_dd if gene in set(bulk_df_10['gene_id'])]

        gene_df = pd.DataFrame({'gene_id': list_of_genes})
        df_data = gene_df.merge(bulk_df_10, on='gene_id', how='left')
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
            if list_of_genes_ta[i] not in gene_list_10:
                elements_to_remove.append(list_of_genes_ta[i])
        for i in elements_to_remove:
            list_of_genes_ta.remove(i)

        list_of_genes = [gene for gene in list_of_genes_ta if gene in set(bulk_df_10['gene_id'])]
      
        gene_df = pd.DataFrame({'gene_id': list_of_genes})
        df_data = gene_df.merge(bulk_df_10, on='gene_id', how='left')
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
        
        if(trigger_id == "plot-genes-drop-down-button-10"): 
            fig = fig_1 
        else:
            fig = fig_2

        return fig
    
@callback(
    Output("gene-list-dd-copy-10", "content"),
    Input("gene-list-dd-copy-10", "n_clicks"),
    State("drop-down-genes-10", "value"),
)
def custom_copy(n_clicks, value):
    str_to_return = ""    
    for i in value:
        str_to_return = str_to_return + i + ","
    str_to_return = str_to_return[:-1]
    return str_to_return

@callback(
    Output("gene-list-text-copy-10", "content"),
    Input("gene-list-text-copy-10", "n_clicks"),
    State("textarea-genes-10", "value"),
)
def custom_copy(n_clicks, value):
    return value

#--------------------------------------------------------------------------------
 
@callback(
        Output("lg-normalized-gene-expression-10", "figure"), 
        [Input("lg-plot-genes-drop-down-button-10", "n_clicks")],
        [State("lg-drop-down-conditions-10", "value"), State("lg-drop-down-genes-10", "value")]
)
def update_lg(clicks_dd, list_of_conditions, list_of_genes_dd):
   
    #global bulk_df_10
    df_transposed = pd.read_json('./assets/study_10/counts_transposed.json', orient='columns')
    age = pd.read_csv('./assets/study_10/age.tsv', sep='\t')
    df_transposed['dph']=age['dph']
    

    if df_transposed is None:
        return px.imshow(np.array([[]]))
    
    else:

        columns_to_keep = list_of_genes_dd + ['condition','dph']
        
        df_transposed = df_transposed[columns_to_keep]

        pattern = '^' + '|^'.join(list_of_conditions)

        df_transposed = df_transposed[df_transposed['condition'].str.contains(pattern, regex=True)]

        #print(df_transposed)    

        fig = go.Figure()

        if len(list_of_genes_dd) > 0 and len(list_of_conditions) > 0:
            for i in list_of_genes_dd:
                fig.add_trace(go.Scatter(x=df_transposed["dph"], y=df_transposed[i], mode='markers'))

        if len(list_of_genes_dd) > 0 and len(list_of_conditions) > 0:
            for i in list_of_genes_dd:
                x = df_transposed['dph']
                y = df_transposed[i]
                coeffs = np.polyfit(x, y, 1)  # Linear fit (degree=1)
                y_fit = coeffs[0] * x + coeffs[1]

                fig.add_trace(go.Scatter(
                    x=x,
                    y=y_fit,
                    mode='lines',
                    name='Regression A~B',
                    line=dict(color='blue', dash='dash')
                ))
      
        return fig
    
#--------------------------------------------------------------------------------

@callback(
    Output("bargraph-normalized-gene-expression-10", "figure"),
    Input("plot-button-boxplot-10", "n_clicks"),
    [
        State("drop-down-conditions-for-bargraph-10","value"),
        State("drop-down-genes-for-bargraph-10", "value"),
        State("radio-item-yaxis-scale-10", "value"),
        State("radio-item-yaxis-metric-10", "value"),
    ]
)
def update_box_plot(clicks, conditions, genes, radio_value, metric):
    global bulk_df_10
    if bulk_df_10 is None:
        return {}

    if metric=="Raw counts":
        df_transposed = pd.read_json('./assets/study_10/counts_transposed.json', orient='columns')
    elif metric=="TPM (transcripts per million)":
        df_transposed = pd.read_json('./assets/study_10/tpm_transposed.json', orient='columns')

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

   # print(df_tmp)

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
    Output("gene-list-dd-copy-boxplot-10", "content"),
    Input("gene-list-dd-copy-boxplot-10", "n_clicks"),
    State("drop-down-genes-for-bargraph-10", "value"),
)
def custom_copy_list(n_clicks, value):
    str_to_return = ""    
    for i in value:
        str_to_return = str_to_return + i + ","
    str_to_return = str_to_return[:-1]
    return str_to_return

#--------------------------------------------------------------------------------
