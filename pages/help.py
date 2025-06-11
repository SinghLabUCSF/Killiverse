import dash
from dash import html, dcc, callback, Input, Output
import dash_bootstrap_components as dbc


dash.register_page(__name__)

navigation = dbc.Nav(
    [
        dbc.NavItem(dbc.NavLink("Summary", active=True, href="#help-table", external_link=True)),
        dbc.NavItem(dbc.NavLink("Volcano plot", active=True, href="#")),
        dbc.NavItem(dbc.NavLink("Heatmap", active=True, href="#")),
        dbc.NavItem(dbc.NavLink("Table", active=True, href="#")),
        dbc.NavItem(dbc.NavLink("Box plot", active=True, href="#")),
        
        dbc.NavItem(dbc.NavLink("Summary", active=True, href="#")),
        dbc.NavItem(dbc.NavLink("UMAP", active=True, href="#")),
        dbc.NavItem(dbc.NavLink("Bubble plot", active=True, href="#")),
        dbc.NavItem(dbc.NavLink("Proportion plot", active=True, href="#")),
        dbc.NavItem(dbc.NavLink("Table", active=True, href="#")),
        
        dbc.NavItem(dbc.NavLink("", href="#")),
        dbc.NavItem(dbc.NavLink("Another link", href="#")),
        dbc.NavItem(dbc.NavLink("Disabled", disabled=True, href="#")),
        dbc.DropdownMenu(
            [dbc.DropdownMenuItem("Item 1"), dbc.DropdownMenuItem("Item 2")],
            label="Dropdown",
            nav=True,
        ),
    ],
    vertical="md",
    className="sticky-top"
)


# https://plotly.com/chart-studio-help/getting-to-know-the-plotly-modebar/

text = dcc.Markdown("""

## Bulk RNA-seq
Raw reads were processed using nf-core/rnaseq 3.18.0 (_Nat Biotechnol_ **38**, 276-278 (2020)). Read alignment and quantification were performed with STAR (_Bioinformatics_. 2013 Jan 1;29(1):15-21) and RSEM (_BMC Bioinformatics_ 12, 323 (2011)) respectively by providing the --aligner star\_rsem parameter. Differential gene expression analysis was performed using PyDESeq2 package (_Bioinformatics_. 2023 Sep 2;39(9):btad547). Genes were excluded if more than 80% of the samples had counts less than 10.
                    
### Summary
1. The publication abstract is accompanied by links to the raw sequencing data deposited in the Gene Expression Omnibus (GEO) or the Sequence Read Archive (SRA), along with the digital object identifier (DOI) of the original article.

### Volcano plot
1. Select the condition of interest and genes from the respective dropdown menus. They can choose the desired adjusted p-value using radio buttons and set the required log2(fold change) via the slider.
2. Hover over points in the plot to see gene names. Double-clicking a point labels it on the plot and adds the gene to the selected genes list. Removing a gene from the list removes its label from the plot, while adding a gene via the dropdown will also add its label to the plot.
3. Perform 'Box select' on the plot. Expression data for genes within the selected area will be displayed in the table below the volcano plot. Double-clicking on the plot will clear the current selection.          
4. Users can copy list of genes to the clipboard by clicking the icon below the drop down menu.
                                        
### Heatmap
1. Select one or more samples from the dropdown.
2. Select genes from the dropdown or paste them as comma separated list in the textbox.
                
### Table
1. Select a condition from the dropdown.
2. Set the number of records per page via the input field in the upper left corner. 
3. Download the table as a csv file by clicking on 'Download CSV' button.
                    
### Box plot
1. Select the conditions of interest and genes from the respective dropdown menus.
2. Select between linear and logarithmic scales using radio buttons.

---
                    
## Single cell RNA-seq
Plots were generated using Seurat/AnnData objects provided by the authors.
                    
### Summary
1. The publication abstract is accompanied by links to the raw sequencing data deposited in the Gene Expression Omnibus (GEO) or the Sequence Read Archive (SRA), along with the digital object identifier (DOI) of the original article.
                                    
### UMAP
                    
1. Set marker size using slider. 
2. Use the dropdown to pick an annotation for the UMAP visualization.
3. Select color theme from drop down for gene expression in UMAP. Learn more about the themes listed here https://plotly.com/python/builtin-colorscales/#builtin-sequential-color-scales 
4. Select genes from the dropdown or paste them as comma separated list in the textbox.
                    
### Bubble plot
In this plot, the color of each bubble represents the average expression level of the gene among the cells expressing it, while the bubble size reflects the proportion of cells in which the gene is expressed.
                    
1. Select condition from the dropdown by which gene expression data will be grouped.
2. Select genes from the dropdown or paste them as comma separated list in the textbox.
3. Hover over the bubble to see gene name, condition, size (proportion of cells), and average expression.
                    
### Proportionl plot
1. The first dropdown allows selection of a grouping variable (e.g., cell type, tissue, or sex).
2. The second dropdown selects the variable to summarize. 
3. Toggle radio buttons to display values as either counts or percentages.
                    
The resulting bar plot groups data by the first variable and shows the distribution of the second variable.
                    
### Table
1. The first dropdown allows selection of one or more grouping variables (e.g., cell type, tissue, or sex).
2. Select genes of interest from second drop down.

On clicking View, a table is then generated showing gene expression levels. 
                    
* For each combination of grouping variables, total number of cells (Number_of_cells) is reported. 
* Number of cells expressing the gene of interest is reported in column <gene>_count. 
* Percent of cells expressing the gene of interest is reported in column <gene>_positive_percent. This is equal to <gene>_count/Number_of_cells.
* Average level of gene expression among the cells expressing the the gene of interest is reported in column <gene>_positive_avg.  

For example, if only 'sex' is selected, the table displays information about the selected genes, grouped by male and female. If multiple grouping variables are selected (e.g., sex and tissue), the table shows information for each combination (e.g., male-liver, female-brain, etc.).

---

## Interacting with graphs

Killiverse is developed using the Dash framework (https://dash.plotly.com/), which leverages the open-source Plotly.py library to create interactive graphs. 
Every graph features a modebar in the top right corner. 
                    
1. Click on the ![](../assets/other/camera.png " ") icon to download the plot in SVG format.
2. Click on the ![](../assets/other/zoom_mode.png " ") icon to select the Zoom mode. To zoom in on a region, click and hold your mouse and move across the region. Release your mouse. To return to the original view, double-click anywhere on the plot.
3. Click on the ![](../assets/other/pan.png " ") icon to select the Pan mode. Click and hold your mouse to move the graph around. Double-click anywhere to return to the original view.
4. Click on the ![](../assets/other/zoom_in_zoom_out.png " ") icons to zoom in and zoom out. 
5. Click on the ![](../assets/other/reset_home.png " ") icon zooms the plot back to a setting that is optimized to include all the viewable data.
6. Click on the ![](../assets/other/box_select.png " ") icon to select data points on the plot. Click and drag on the plot to draw a rectangular selection box around the data points you want to select. One can draw multiple boxes by holding the Shift key. Double-click anywhere to return to the original view.
                  
--- 
                    
## Interacting with tables
Dash wraps AG Grid (https://www.ag-grid.com/) for tables.
                    
1. Columns can be rearranged by dragging them to a new position in the table.
2. The table can be sorted by double-clicking on a column header.
3. To filter the table, click on ![](../assets/other/filter_table.png " ") in the column headers and enter your filter criteria.
""")


a_1 = dcc.Markdown('''
    ## Bulk RNA-seq
    Raw reads were processed using nf-core/rnaseq 3.18.0 (_Nat Biotechnol_ **38**, 276-278 (2020)). Read alignment and quantification were performed with STAR (_Bioinformatics_. 2013 Jan 1;29(1):15-21) and RSEM (_BMC Bioinformatics_ 12, 323 (2011)) respectively by providing the --aligner star\_rsem parameter. Differential gene expression analysis was performed using PyDESeq2 package (_Bioinformatics_. 2023 Sep 2;39(9):btad547). Genes were excluded if more than 80% of the samples had counts less than 10.
    ''', id="help-bulk-rnaseq-intro")                

a_2 = dcc.Markdown('''
    ### Summary
    1. The publication abstract is accompanied by links to the raw sequencing data deposited in the Gene Expression Omnibus (GEO) or the Sequence Read Archive (SRA), along with the digital object identifier (DOI) of the original article.
    ''', id="help-bulk-rnaseq-summary")

a_3 = dcc.Markdown('''
    ### Volcano plot
    1. Select the condition of interest and genes from the respective dropdown menus. They can choose the desired adjusted p-value using radio buttons and set the required log2(fold change) via the slider.
    2. Hover over points in the plot to see gene names. Double-clicking a point labels it on the plot and adds the gene to the selected genes list. Removing a gene from the list removes its label from the plot, while adding a gene via the dropdown will also add its label to the plot.
    3. Perform 'Box select' on the plot. Expression data for genes within the selected area will be displayed in the table below the volcano plot. Double-clicking on the plot will clear the current selection.          
    4. Users can copy list of genes to the clipboard by clicking the icon below the drop down menu.
    ''', id="help-bulk-rnaseq-volcano-plot")

a_4 = dcc.Markdown('''
    ### Heatmap
    1. Select one or more samples from the dropdown.
    2. Select genes from the dropdown or paste them as comma separated list in the textbox.
    ''', id="help-bulk-rnaseq-heatmap-plot")

a_5 = dcc.Markdown('''                
    ### Table
    1. Select a condition from the dropdown.
    2. Set the number of records per page via the input field in the upper left corner. 
    3. Download the table as a csv file by clicking on 'Download CSV' button.
    ''', id="help-bulk-rnaseq-heatmap-table")

a_6 = dcc.Markdown('''                
    ### Box plot
    1. Select the conditions of interest and genes from the respective dropdown menus.
    2. Select between linear and logarithmic scales using radio buttons.
    ---
    ''', id="help-bulk-rnaseq-heatmap-box")

b_1 = dcc.Markdown('''
    ## Single cell RNA-seq
    Plots were generated using Seurat/AnnData objects provided by the authors.
    ''', id="help-sc-rnaseq-intro")

b_2 = dcc.Markdown('''
    ### Summary
    1. The publication abstract is accompanied by links to the raw sequencing data deposited in the Gene Expression Omnibus (GEO) or the Sequence Read Archive (SRA), along with the digital object identifier (DOI) of the original article.
    ''', id="help-sc-rnaseq-summary")

b_3 = html.Div(dcc.Markdown('''                                
    ### UMAP
    1. Set marker size using slider. 
    2. Use the dropdown to pick an annotation for the UMAP visualization.
    3. Select color theme from drop down for gene expression in UMAP. Learn more about the themes listed here https://plotly.com/python/builtin-colorscales/#builtin-sequential-color-scales 
    4. Select genes from the dropdown or paste them as comma separated list in the textbox.
    '''), id="help-sc-rnaseq-umap")    

b_4 = dcc.Markdown('''                                
    ### Bubble plot
    In this plot, the color of each bubble represents the average expression level of the gene among the cells expressing it, while the bubble size reflects the proportion of cells in which the gene is expressed.
                        
    1. Select condition from the dropdown by which gene expression data will be grouped.
    2. Select genes from the dropdown or paste them as comma separated list in the textbox.
    3. Hover over the bubble to see gene name, condition, size (proportion of cells), and average expression.
    ''', id="help-sc-rnaseq-bubble")

b_5 = dcc.Markdown('''
    ### Proportionl plot
    1. The first dropdown allows selection of a grouping variable (e.g., cell type, tissue, or sex).
    2. The second dropdown selects the variable to summarize. 
    3. Toggle radio buttons to display values as either counts or percentages.
                        
    The resulting bar plot groups data by the first variable and shows the distribution of the second variable.
    ''', id="help-sc-rnaseq-proportion-plot")                    

b_6 = dcc.Markdown('''
    ### Table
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

c_1 = dcc.Markdown('''
    ## Interacting with graphs

    Killiverse is developed using the Dash framework (https://dash.plotly.com/), which leverages the open-source Plotly.py library to create interactive graphs. 
    Every graph features a modebar in the top right corner. 
                        
    1. Click on the ![](../assets/other/camera.png " ") icon to download the plot in SVG format.
    2. Click on the ![](../assets/other/zoom_mode.png " ") icon to select the Zoom mode. To zoom in on a region, click and hold your mouse and move across the region. Release your mouse. To return to the original view, double-click anywhere on the plot.
    3. Click on the ![](../assets/other/pan.png " ") icon to select the Pan mode. Click and hold your mouse to move the graph around. Double-click anywhere to return to the original view.
    4. Click on the ![](../assets/other/zoom_in_zoom_out.png " ") icons to zoom in and zoom out. 
    5. Click on the ![](../assets/other/reset_home.png " ") icon zooms the plot back to a setting that is optimized to include all the viewable data.
    6. Click on the ![](../assets/other/box_select.png " ") icon to select data points on the plot. Click and drag on the plot to draw a rectangular selection box around the data points you want to select. One can draw multiple boxes by holding the Shift key. Double-click anywhere to return to the original view.  
    --- 
    ''', id="help-graphs")

d_1 = dcc.Markdown('''
    ## Interacting with tables
    Dash wraps AG Grid (https://www.ag-grid.com/) for tables.
                    
    1. Columns can be rearranged by dragging them to a new position in the table.
    2. The table can be sorted by double-clicking on a column header.
    3. To filter the table, click on ![](../assets/other/filter_table.png " ") in the column headers and enter your filter criteria.
    ''', id="help-table")

text_new = [a_1, a_2, a_3, a_4, a_5, a_6, b_1, b_2, b_3, b_4, b_5, b_6, c_1, d_1]

layout = html.Div([
    html.Div([ 
        dbc.Row([dbc.Col([navigation], md=2), dbc.Col(text_new, md=10)])
    ])
])