import dash
from dash import html, dcc, callback, Input, Output
import dash_bootstrap_components as dbc


dash.register_page(__name__)

navigation = html.Div(dbc.Nav(
    [   
        
        dbc.NavItem(dbc.NavLink(html.B("Bulk RNA-seq (differential gene expression analysis)"), active=True, href="#help-bulk-rnaseq-intro-dge", external_link=True)),
        dbc.NavItem(dbc.NavLink("Summary", active=True, href="#help-bulk-rnaseq-summary-dge", external_link=True)),
        dbc.NavItem(dbc.NavLink("Volcano plot", active=True, href="#help-bulk-rnaseq-volcano-dge", external_link=True)),
        dbc.NavItem(dbc.NavLink("Heatmap", active=True, href="#help-bulk-rnaseq-heatmap-dge", external_link=True)),
        dbc.NavItem(dbc.NavLink("Table", active=True, href="#help-bulk-rnaseq-table-dge", external_link=True)),
        dbc.NavItem(dbc.NavLink("Box plot", active=True, href="#help-bulk-rnaseq-box-dge", external_link=True)),

        dbc.NavItem(dbc.NavLink(dcc.Markdown(''' --- '''), active=False, href="")),
 
        dbc.NavItem(dbc.NavLink(html.B("Bulk RNA-seq (longitudinal gene expression analysis)"), active=True, href="#help-bulk-rnaseq-intro", external_link=True)),
        dbc.NavItem(dbc.NavLink("Summary", active=True, href="#help-bulk-rnaseq-summary", external_link=True)),
        dbc.NavItem(dbc.NavLink("Volcano plot", active=True, href="#help-bulk-rnaseq-linegraph", external_link=True)),
        dbc.NavItem(dbc.NavLink("Heatmap", active=True, href="#help-bulk-rnaseq-heatmap", external_link=True)),
        dbc.NavItem(dbc.NavLink("Table", active=True, href="#help-bulk-rnaseq-table", external_link=True)),
        dbc.NavItem(dbc.NavLink("Box plot", active=True, href="#help-bulk-rnaseq-box", external_link=True)),

        dbc.NavItem(dbc.NavLink(dcc.Markdown(''' --- '''), active=False, href="")),
 
        dbc.NavItem(dbc.NavLink(html.B("Single cell RNA-seq"), active=True, href="#help-sc-rnaseq-intro", external_link=True)),
        dbc.NavItem(dbc.NavLink(" Summary", active=True, href="#help-sc-rnaseq-summary", external_link=True)),
        dbc.NavItem(dbc.NavLink(" UMAP", active=True, href="#help-sc-rnaseq-umap", external_link=True)),
        dbc.NavItem(dbc.NavLink(" Bubble plot", active=True, href="#help-sc-rnaseq-bubble", external_link=True)),
        dbc.NavItem(dbc.NavLink(" Proportion plot", active=True, href="#help-sc-rnaseq-proportion", external_link=True)),
        dbc.NavItem(dbc.NavLink(" Table", active=True, href="#help-sc-rnaseq-proportion-table", external_link=True)),

        dbc.NavItem(dbc.NavLink(dcc.Markdown(''' --- '''), active=False, href="")),


        dbc.NavItem(dbc.NavLink(html.B("Interacting with graphs"), active=True, href="#help-graphs", external_link=True)),

        dbc.NavItem(dbc.NavLink(dcc.Markdown(''' --- '''), active=False, href="")),


        dbc.NavItem(dbc.NavLink(html.B("Interacting with tables"), active=True, href="#help-table", external_link=True)),
    ],
    vertical="md",
    
), style={"overflow-y": "auto", "height": "80vh"}, className="sticky-top")

a_1 = dcc.Markdown('''
    ### Bulk RNA-seq (differential gene expression analysis)
    Raw reads were processed using [nf-core/rnaseq 3.18.0](https://nf-co.re/rnaseq/3.18.0/) (_Nat Biotechnol_ **38**, 276-278 (2020)) pipeline. They were processed against [GCF_001465895.1_Nfu_20140520](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_001465895.1/) _N.furzeri_ genome assembly. Read alignment and quantification were performed with STAR (_Bioinformatics_. 2013 Jan 1;29(1):15-21) and RSEM (_BMC Bioinformatics_ 12, 323 (2011)) respectively. Differential gene expression analysis was performed using PyDESeq2 package (_Bioinformatics_. 2023 Sep 2;39(9):btad547). Genes with counts less than 10 in more than 80% of the samples were excluded from the analysis.  
    ''', id="help-bulk-rnaseq-intro-dge")                

a_2 = dcc.Markdown('''
    #### Summary
    1. The publication abstract is accompanied by links to the raw sequencing data deposited in the Gene Expression Omnibus (GEO) or the Sequence Read Archive (SRA), along with the digital object identifier (DOI) of the original article.
    ''', id="help-bulk-rnaseq-summary-dge")

a_3 = dcc.Markdown('''
    #### Volcano plot
    1. Select the condition of interest and genes from the respective dropdown menus. One can choose the desired adjusted p-value using radio buttons and set the required log2(fold change) via the slider.
    2. Hover over points in the plot to see gene names. Clicking a point labels it on the plot and adds the gene to the selected genes list. Removing a gene from the list removes its label from the plot, while adding a gene via the dropdown also adds its label to the plot.
    3. Perform 'Box select' on the plot by clicking ![](../assets/other/box_select.png " ") icon in the modebar on upper right corner. Expression data for genes within the selected area will be displayed in the table below the volcano plot. Double-clicking on the plot will clear the current selection.       
    4. Users can copy list of genes to the clipboard by clicking the icon below the drop down menu.
    5. Zoom in and out using the scroll wheel on the mouse and/or a two-finger scroll.
    ''', id="help-bulk-rnaseq-volcano-dge")

a_4 = dcc.Markdown('''
    #### Heatmap
    1. Select one or more samples from the dropdown.
    2. Select genes from the dropdown or paste them as comma separated list in the textbox.
    ''', id="help-bulk-rnaseq-heatmap-dge")

a_5 = dcc.Markdown('''                
    #### Table
    1. Select a condition from the dropdown.
    2. Set the number of records per page via the input field in the upper left corner. 
    3. Download the table as a csv file by clicking on 'Download CSV' button.
    ''', id="help-bulk-rnaseq-table-dge")

a_6 = dcc.Markdown('''                
    #### Box plot
    1. Select the conditions of interest and genes from the respective dropdown menus.
    2. Select between linear and logarithmic scales using radio buttons.
    ---
    ''', id="help-bulk-rnaseq-box-dge")

#-----------------------------------------------------------

e_1 = dcc.Markdown('''
    ### Bulk RNA-seq (longitudinal gene expression analysis)
    Raw reads were processed using [nf-core/rnaseq 3.18.0](https://nf-co.re/rnaseq/3.18.0/) (_Nat Biotechnol_ **38**, 276-278 (2020)) pipeline. They were processed against [GCF_001465895.1_Nfu_20140520](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_001465895.1/) _N.furzeri_ genome assembly. Read alignment and quantification were performed with STAR (_Bioinformatics_. 2013 Jan 1;29(1):15-21) and RSEM (_BMC Bioinformatics_ 12, 323 (2011)) respectively. Normalized counts were generated using PyDESeq2 package (_Bioinformatics_. 2023 Sep 2;39(9):btad547).
    #### Summary
    1. The publication abstract is accompanied by links to the raw sequencing data deposited in the Gene Expression Omnibus (GEO) or the Sequence Read Archive (SRA), along with the digital object identifier (DOI) of the original article.
    ''', id="help-bulk-rnaseq-summary")

e_2 = dcc.Markdown('''
    #### Line Graph
    1. Select one or more conditions from the dropdown. 
    2. Select genes from the dropdown.
    3. Users can copy list of genes to the clipboard by clicking the icon below the drop down menu.
    ''', id="help-bulk-rnaseq-linegraph")

e_3 = dcc.Markdown('''
    #### Heatmap
    1. Select one or more samples from the dropdown.
    2. Select genes from the dropdown or paste them as comma separated list in the textbox.
    ''', id="help-bulk-rnaseq-heatmap")

e_4 = dcc.Markdown('''                
    #### Table
    1. Select a tissue/condition from the dropdown.
    2. Set the number of records per page via the input field in the upper left corner. 
    3. Download the table as a csv file by clicking on 'Download CSV' button.
    4. Copy the list of genes to the clipboard by clicking the icon below the table.
    ''', id="help-bulk-rnaseq-table")

e_5 = dcc.Markdown('''                
    #### Box plot
    1. Select the conditions of interest and genes from the respective dropdown menus.
    2. Select between linear and logarithmic scales using radio buttons.
    ---
    ''', id="help-bulk-rnaseq-box")

#-----------------------------------------------------------

b_1 = dcc.Markdown('''
    ### Single cell RNA-seq
    Plots were generated using Seurat/AnnData objects provided by the authors.
    ''', id="help-sc-rnaseq-intro")

b_2 = dcc.Markdown('''
    #### Summary
    1. The publication abstract is accompanied by links to the raw sequencing data deposited in the Gene Expression Omnibus (GEO) or the Sequence Read Archive (SRA), along with the digital object identifier (DOI) of the original article.
    ''', id="help-sc-rnaseq-summary")

b_3 = html.Div(dcc.Markdown('''                                
    #### UMAP
    1. Set marker size using slider. 
    2. Use the dropdown to pick an annotation for the UMAP visualization.
    3. Select color theme from drop down for gene expression in UMAP. Learn more about the themes listed [here](https://plotly.com/python/builtin-colorscales/#builtin-sequential-color-scales). 
    4. Select genes from the dropdown or paste them as comma separated list in the textbox.
    5. Zoom in and out using the scroll wheel on the mouse and/or a two-finger scroll.
    '''), id="help-sc-rnaseq-umap")    

b_4 = dcc.Markdown('''                                
    #### Bubble plot
    In this plot, the color of each bubble represents the average expression level of the gene among the cells expressing it, while the bubble size reflects the proportion of cells in which the gene is expressed.
                        
    1. Select condition from the dropdown by which gene expression data will be grouped.
    2. Select genes from the dropdown or paste them as comma separated list in the textbox.
    3. Hover over the bubble to see gene name, condition, size (proportion of cells), and average expression.
    ''', id="help-sc-rnaseq-bubble")

b_5 = dcc.Markdown('''
    #### Proportionl plot
    1. The first dropdown allows selection of a grouping variable (e.g., cell type, tissue, or sex).
    2. The second dropdown selects the variable to summarize. 
    3. Toggle radio buttons to display values as either counts or percentages.
                        
    The resulting bar plot groups data by the first variable and shows the distribution of the second variable.
    ''', id="help-sc-rnaseq-proportion")                    

b_6 = dcc.Markdown('''
    #### Table
    1. The first dropdown allows selection of one or more grouping variables (e.g., cell type, tissue, or sex).
    2. Select genes of interest from second drop down.

    On clicking View, a table is then generated showing gene expression levels. 
                        
    * For each combination of grouping variables, total number of cells (Number_of_cells) is reported. 
    * Number of cells expressing the gene of interest is reported in column <gene>_count. 
    * Percent of cells expressing the gene of interest is reported in column <gene>_positive_percent. This is equal to <gene>_count/Number_of_cells.
    * Average level of gene expression among the cells expressing the the gene of interest is reported in column <gene>_positive_avg.  

    For example, if only 'sex' is selected, the table displays information about the selected genes, grouped by male and female. If multiple grouping variables are selected (e.g., sex and tissue), the table shows information for each combination (e.g., male-liver, female-brain, etc.).
    ----         
    ''', id="help-sc-rnaseq-proportion-table")

#-----------------------------------------------------------

f_1 = dcc.Markdown('''
    ### Orthologs
    This section provides information on orthologous genes between _Nothobranchius furzeri_ and other model organisms.
    These orthologs have been identified through bidirectional best BLAST hits using the following databases:
    --- 
    ''', id="help-orthologs")

#-----------------------------------------------------------

c_1 = dcc.Markdown('''
    ### Interacting with graphs

    Killiverse is developed using the [Dash framework](https://dash.plotly.com/), which leverages the open-source Plotly.py library to create interactive graphs. 
    Every graph features a modebar in the top right corner. 
                        
    1. Click on the ![](../assets/other/camera.png " ") icon to download the plot in SVG format.
    2. Click on the ![](../assets/other/zoom_mode.png " ") icon to select the Zoom mode. To zoom in on a region, click and hold your mouse and move across the region. Release your mouse. To return to the original view, double-click anywhere on the plot.
    3. Click on the ![](../assets/other/pan.png " ") icon to select the Pan mode. Click and hold your mouse to move the graph around. Double-click anywhere to return to the original view.
    4. Click on the ![](../assets/other/zoom_in_zoom_out.png " ") icons to zoom in and zoom out. 
    5. Click on the ![](../assets/other/reset_home_2.png " ") icon to zoom the plot back to original setting that is optimized to include all the viewable data.
    6. Click on the ![](../assets/other/box_select.png " ") icon to select data points on the plot. Click and drag on the plot to draw a rectangular selection box around the data points you want to select. One can draw multiple boxes by holding the Shift key. Double-click anywhere to return to the original view.  
    --- 
    ''', id="help-graphs")

d_1 = dcc.Markdown('''
    ### Interacting with tables
    Dash wraps [AG Grid](https://www.ag-grid.com/) for tables.
                    
    1. Columns can be rearranged by dragging them to a new position in the table.
    2. The table can be sorted by double-clicking on a column header.
    3. To filter the table, click on ![](../assets/other/filter_table.png " ") in the column headers and enter your filter criteria.
    ---
    ''', id="help-table")

#vspace = html.Div(style={"height":"5vh"})

text_new = [html.Br(),a_1, a_2, a_3, a_4, a_5, a_6, e_1, e_2, e_3, e_4, e_5, b_1, b_2, b_3, b_4, b_5, b_6, c_1, d_1]

layout = html.Div([
    html.Div([ 
        dbc.Row([dbc.Col([html.Br(), navigation], md=2), dbc.Col(text_new, md=10)])
    ])
])