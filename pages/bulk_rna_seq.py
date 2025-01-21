import dash
from dash import Dash, html, dcc, Input, Output, callback, State
import dash_bootstrap_components as dbc
import pandas as pd
import plotly.express as px
import numpy as np
import plotly.io as pio
import dash_ag_grid as dag

#app = Dash(__name__, external_stylesheets=[dbc.themes.BOOTSTRAP])
dash.register_page(__name__)

#app.title = 'Killiverse' 

df = pd.read_csv('/Users/abhinav_mittal/Desktop/Killiverse/assets/normalized_counts_and_log2fc_and_padj.csv')
df['p_padj'] = -np.log10(df['PreD_D6d_pps_padj'])
df['color'] = df['PreD_D6d_pps_padj'].apply(lambda x: 'red' if x < .05 else 'blue')
df.dropna(inplace=True)
df = df.sort_values(by='gene', ascending=True)

df_transposed = df.set_index('gene').T
df_transposed = df_transposed[df_transposed.index.str.contains('pps', na=False)]
df_transposed = df_transposed.reset_index()
df_transposed.rename(columns={'index': 'condition'}, inplace=True)
df_transposed['condition'] = df_transposed['condition'].str.replace(r'D1m\d_pps', 'D1m_pps', regex=True)
df_transposed['condition'] = df_transposed['condition'].str.replace(r'D3d\d_pps', 'D3d_pps', regex=True)
df_transposed['condition'] = df_transposed['condition'].str.replace(r'D6d\d_pps', 'D6d_pps', regex=True)
df_transposed['condition'] = df_transposed['condition'].str.replace(r'NonD\d_pps', 'NonD_pps', regex=True)
df_transposed['condition'] = df_transposed['condition'].str.replace(r'PreD\d_pps', 'PreD_pps', regex=True)
#print(df_transposed['condition'])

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

df = df_rounded_up
"""
# Define the navigation bar using dbc.Nav
navbar = dbc.Nav(
    [
        dbc.Row(
            [
                dbc.Col(html.Img(src="assets/killifish_stowers.png", height="40px")),
                dbc.Col(dbc.NavbarBrand("Killiverse", className="ms-2")),
            ],
            align="center",
            className="g-0",
        ),
        dbc.NavItem(dbc.NavLink("Home", href="/")),
        dbc.NavItem(dbc.NavLink("About", href="/about")),
        dbc.NavItem(dbc.NavLink("Contact", href="/contact")),
    ],
    pills=True,  # Adds active tab styling
 #   style={'width':'100%'},
    className="bg-dark text-light p-2",
)
"""

layout = html.Div([
 #       navbar,
        html.Br(),
        html.Div([
        dcc.Tabs([
            ###### Volcano plot ##### 
            dcc.Tab(label='Volcano plot', children=[    
            html.Br(),     
            dcc.Dropdown(
                df.columns[df.columns.str.match('.*_pps_log2fc')],
                'PreD_D6d_pps_log2fc',
                style={'width': '40%'},
                placeholder="Select an option...",
                clearable=False, 
                id='drop-down-condition'
            ),
            html.Br(),
            dbc.RadioItems(
            options=[
                {"label": "p < 0.05", "value": 0.05},
                {"label": "p < 0.01", "value": 0.01},
                {"label": "p < 0.001", "value": 0.001}
            ],
            inline=True,
            value=0.01,
            id="radio-p-value",
            ),
            dcc.Graph(
                id='volcano-plot',
                style={'width': '75%', 
                       'height': '70vh'}
            )],
            ),

            ###### MA plot ##### START
            dcc.Tab(label='MA plot', children=[
            html.Br(),
            dcc.Dropdown(
                df.columns[df.columns.str.match('.*_pps_log2fc')],
                'PreD_D6d_pps_log2fc',
                id='drop-down-condition-ma-plot'
            ),
            html.Br(),
            dcc.RadioItems(
                ['0.05', '0.01','0.001'],
                '0.05',
                id='radio-p-value-ma-plot'
            ),
            dcc.Graph(
                id='ma-plot'
            )
        ]),

            ###### Heatmap ##### START
            dcc.Tab(label='Heatmap', children=[
            html.Br(),
            dcc.Dropdown(
                df['gene'],
                ['adm','hmox1'],
                id='drop-down-genes',
                multi=True,  
                placeholder="Select genes"
            ),
            html.Br(),
            dcc.Dropdown(
                df.columns[df.columns.str.match('.*_pps$')],
                ['D1m2_pps', 'PreD1_pps'],
                id='drop-down-conditions',
                multi=True,  
                placeholder="Select conditions"
            ),
            html.Br(),
            dcc.Graph(id="heatmap-normalized-gene-expression")
        ]),

            ###### Table ##### 
            dcc.Tab(label='Table', children=[
            html.Br(),
            dcc.Dropdown(
                df.columns[df.columns.str.match('.*_pps_log2fc')],
                'PreD_D1m_pps_log2fc',
                id='drop-down-condition-for-table'
            ),
            html.Br(),
            dcc.Dropdown(
                df.columns,
                ['PreD1_pps'],
                id='drop-down-columns-for-table',
                multi=True
            ),
            html.Br(),
            dcc.Input(id="input-page-size", type="number", min=1, max=len(df), value=10, debounce=True),
            dag.AgGrid(
                id="grid-gene-expression",
                rowData=df.to_dict("records"),
                columnDefs=[{"field": i} for i in df.columns],
                defaultColDef={"resizable": True, "sortable": True, "filter": True, "minWidth":125},
                columnSize="sizeToFit",
                csvExportParams={"fileName": "Killiverse_gene_expression.csv", },
                dashGridOptions={"pagination": True, 
                                 "paginationPageSizeSelector": False, 
                                 "animateRows": False,
                                 "rowSelection":"multiple"},
            ),
            html.Button("Download CSV", id="button-download-csv", n_clicks=0),
        ]),

            ###### Box plot #####
            dcc.Tab(label='Box plot', children=[
            html.Br(),
            dcc.Dropdown(
                df.columns[df.columns.str.match('.*_pps_log2fc')],
                'PreD_D1m_pps_log2fc',
                id='drop-down-conditions-for-bargraph',
            ),
            html.Br(),
            dcc.Dropdown(
                df['gene'],
                'adm',
                multi=True,
                id='drop-down-genes-for-bargraph',
            ),
            html.Br(),
            dcc.Graph(id="bargraph-normalized-gene-expression"),
        ])
        ])
    ], 
 #   style={ 'width': '100%', 
 #           'display': 'inline-block', 
 #           'padding-left': '50px',
 #           'padding-right': '50px', # Right padding for the plot container
 #           'padding-top': '20px',   # Optional: Add top padding
 #           'padding-bottom': '20px' # Optional: Add bottom padding
 #          }
    ),
    html.Br(),
    html.Br(),
    html.Footer(
            "© Param Singh Lab @ UCSF",
            className="bg-dark text-white text-center py-3",
            style={
                'position': 'fixed',
                'left': '0',
                'bottom': '0',
                'width': '100%',
                'height': '50px',  # Adjust height if needed
                'zIndex': '1000',  # Ensure it stays on top
            }
        )
])
    
@callback(
    Output('ma-plot','figure'),
    [Input('drop-down-condition-ma-plot','value'),
    Input('radio-p-value-ma-plot','value')]
)
def update_ma_plot(value_drop_down, value_radio):
    m = value_drop_down.replace("log2fc","padj")
    df['p_padj'] = -np.log10(df[m])
    df['color'] = df[m].apply(lambda x: 'red' if float(x) < float(value_radio) else 'blue')
    col1 = value_drop_down.split('_')[0]+'_pps'
    col2 = value_drop_down.split('_')[1]+'_pps'
    df['mean'] = df[[value_drop_down.split('_')[0]+'1_pps', 
                     value_drop_down.split('_')[0]+'2_pps', 
                     value_drop_down.split('_')[0]+'3_pps', 
                     value_drop_down.split('_')[1]+'1_pps', 
                     value_drop_down.split('_')[1]+'2_pps', 
                     value_drop_down.split('_')[1]+'3_pps']].mean(axis=1)
   # print(df['mean'])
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
    return figure

@callback(
    Output('volcano-plot','figure'),
    [Input('drop-down-condition','value'),
    Input('radio-p-value','value')]
)
def update_volcano_plot(value_drop_down, value_radio):
    m = value_drop_down.replace("log2fc","padj")
    df['p_padj'] = -np.log10(df[m])
    df['color'] = df[m].apply(lambda x: 'red' if float(x) < float(value_radio) else 'blue')
    figure=px.scatter(
                    df,
                    x=value_drop_down, 
                    y="p_padj",
                    labels={value_drop_down:"log2(foldchange)","p_padj":"-log10(p)"}, 
                    opacity=0.35,
                    color="color",
                    hover_name='gene',
                    hover_data={
                        'color':False,
                        value_drop_down:False,
                        'p_padj':False
                    }
            )
    figure.update_layout(
    #plot_bgcolor='#f0f0f0',
    legend={
        'x': 0.5,  # Horizontal position (0 to 1)
        'y': 1,  # Vertical position (0 to 1)
        'xanchor': 'left',  # Horizontal anchor ('left', 'center', 'right')
        'yanchor': 'bottom',    # Vertical anchor ('top', 'middle', 'bottom')
        'orientation': 'h' 
    },
    autosize=True,
    plot_bgcolor='white',  # White background
    xaxis=dict(
        linecolor='black',  # Black x-axis
        gridcolor='lightgray'  # Light gray grid lines
    ),
    yaxis=dict(
        linecolor='black',  # Black y-axis
        gridcolor='lightgray'  # Light gray grid lines
    ))

    return figure

@callback(
        Output("heatmap-normalized-gene-expression", "figure"), 
        [Input("drop-down-conditions", "value"),
         Input("drop-down-genes", "value")]
)
def update_heatmap(list_of_conditions,list_of_genes):
    df_data = df.loc[df['gene'].isin(list_of_genes), list_of_conditions]

    # Compute row-wise mean and std, then apply z-score formula
    zscores_df = df_data.sub(df_data.mean(axis=1), axis=0).div(df_data.std(axis=1), axis=0)

    fig = px.imshow(zscores_df, 
                    y=list_of_genes,
                    labels=dict(x="Conditions", y="Genes", color="z-score"))
    return fig

@callback(
    Output("grid-gene-expression", "exportDataAsCsv"),
    Input("button-download-csv", "n_clicks"),
)
def export_data_as_csv(n_clicks):
    if n_clicks:
        return True
    return False

@callback(
    Output("grid-gene-expression", "dashGridOptions"),
    Input("input-page-size", "value"),
    State("grid-gene-expression", "dashGridOptions"),
)
def update_page_size(page_size, grid_options):
    page_size = 1 if page_size is None else page_size
    grid_options["paginationPageSize"] = page_size
    return grid_options

@callback(
    Output('drop-down-columns-for-table', 'options'),
    Output('drop-down-columns-for-table', 'value'),
    Input('drop-down-condition-for-table', 'value')
)
def update_item_dropdown(condition):
    first = condition.split("_")[0]
    first_columns = [col for col in df.columns if col.startswith(first) and col.endswith('_pps')]
    second = condition.split("_")[1]
    second_columns = [col for col in df.columns if col.startswith(second) and col.endswith('_pps')]
    padj = [condition.replace("log2fc","padj")]
    all_columns = ['gene'] + first_columns + second_columns + [condition] + padj
    return all_columns, all_columns  

@callback(
    Output('grid-gene-expression', 'columnDefs'),
    Input('drop-down-columns-for-table', 'value')
)
def update_grid(conditions):
    return [{"field": i} for i in conditions]

@callback(
    Output('bargraph-normalized-gene-expression', 'figure'),
    [Input('drop-down-conditions-for-bargraph','value'),
     Input('drop-down-genes-for-bargraph', 'value')]
)
def update_grid(contrast, genes):
    condition_1 = contrast.split("_")[0] + '_pps'
    condition_2 = contrast.split("_")[1] + '_pps'
    if type(genes)==str:
        cols = [genes] + ['condition']
    else:
        cols = genes + ['condition']
    df_tmp = df_transposed[cols].copy()
    df_tmp = df_tmp[df_tmp['condition'].isin([condition_1, condition_2])]
    #print(df_tmp)
    figure = px.box(df_tmp,color='condition')
    return figure


#if __name__ == '__main__':
#    app.run(debug=True)
