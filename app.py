from dash import Dash, html, dcc, Input, Output, callback, State
import dash_bootstrap_components as dbc
import pandas as pd
import plotly.express as px
import numpy as np
import dash_ag_grid as dag




#app = Dash(external_stylesheets=[dbc.themes.FLATLY])
app = Dash(__name__)
app.title = 'Killiverse' 

df = pd.read_csv('/Users/abhinav_mittal/Desktop/Killiverse/assets/normalized_counts_and_log2fc_and_padj.csv')
df['p_padj'] = -np.log10(df['PreD_D6d_pps_padj'])
df['color'] = df['PreD_D6d_pps_padj'].apply(lambda x: 'red' if x < .05 else 'blue')
df.dropna(inplace=True)
df = df.sort_values(by='gene', ascending=True)


app.layout = html.Div([
        html.Div([
            dcc.Dropdown(
                df.columns[df.columns.str.match('.*_pps_log2fc')],
                'PreD_D6d_pps_log2fc',
                id='drop-down-condition'
            ),
            html.Br(),
            dcc.RadioItems(
                ['0.05', '0.01','0.001'],
                '0.05',
                id='radio-p-value'
            ),
            dcc.Graph(
                id='volcano-plot'
            ),
            dcc.Graph(
                id='ma-plot'
            ),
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
            dcc.Graph(id="heatmap-normalized-gene-expression"),
            dcc.Input(id="input-page-size", type="number", min=1, max=len(df), value=10, debounce=True),
            dag.AgGrid(
                id="grid-gene-expression",
                rowData=df.to_dict("records"),
                columnDefs=[{"field": i} for i in df.columns],
                defaultColDef={"resizable": True, "sortable": True, "filter": True, "minWidth":125},
                columnSize="sizeToFit",
                csvExportParams={"fileName": "Killiverse_gene_expression.csv", },
                dashGridOptions={"pagination": True, "paginationPageSizeSelector": False, "animateRows": False},
            ),
            html.Button("Download CSV", id="button-download-csv", n_clicks=0),
            html.Br()
    ], 
    style={'width': '50%', 'display': 'inline-block', 'padding-left': '80'}
    ),
])
    
@callback(
    Output('ma-plot','figure'),
    [Input('drop-down-condition','value'),
    Input('radio-p-value','value')]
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
    return figure


@app.callback(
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

if __name__ == '__main__':
    app.run(debug=True)
