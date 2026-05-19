import dash
from dash import html, dcc, callback, Output, Input, State, ctx
import dash_bootstrap_components as dbc
import json

dash.register_page(__name__, title="Datasets (human and mouse)", path="/datasets_others")

datasets = None
strain = []
tissue = [] 
sex = []
library = []
condition = []
theme = []

row_heading = html.Div(
    [
        dbc.Row(
            [
                dbc.Col(html.Div(html.B("Strain"))),
                dbc.Col(html.Div(html.B("Tissue"))),
                dbc.Col(html.Div(html.B("Sex"))),
                dbc.Col(html.Div(html.B("Library"))),
                dbc.Col(html.Div(html.B("Condition"))),
                dbc.Col(html.Div(html.B("Theme"))),
            ]
        ),
    ]
)

#------------------------------------------------STUDY_00 SAMPLE---------------------

"""
badge_species_00        = dbc.Badge("GRZ",color="white",text_color="secondary",className="border me-1")
badge_organ_00_0        = dbc.Badge("embryo",color="white",text_color="secondary",className="border me-1")
badge_sex_00            = dbc.Badge("not determined",color="white",text_color="secondary",className="border me-1")
badge_library_prep_00   = dbc.Badge("bulk RNA-seq",color="white",text_color="secondary",className="border me-1")
badge_condition_00_0    = dbc.Badge("without diapause",color="white",text_color="secondary",className="border me-1")
badge_condition_00_1    = dbc.Badge("diapause",color="white",text_color="secondary",className="border me-1")
badge_condition_00_2    = dbc.Badge("pre-diapause",color="white",text_color="secondary",className="border me-1")
badge_theme_00          = dbc.Badge("development",color="white",text_color="secondary",className="border me-1")

row_info_00 = html.Div(
    [
        dbc.Row(
            [
                dbc.Col(html.Div([badge_species_00])),
                dbc.Col(html.Div([badge_organ_00_0])),
                dbc.Col(html.Div([badge_sex_00])),
                dbc.Col(html.Div([badge_library_prep_00])),
                dbc.Col(html.Div([badge_condition_00_0, badge_condition_00_1, badge_condition_00_2])),
                dbc.Col(html.Div([badge_theme_00])),                 
            ]
        ),
    ]
) 

card_content_00 = [
    dbc.CardBody(
        [
            html.H5(dcc.Link("Vertebrate diapause preserves organisms long term through Polycomb complex members", href="bulk-rna-seq-00"), className="card-title"),
            html.P(
                ["RNA-seq datasets from embryos in pre-diapause, diapause (3 days, 6 days and 1 month), and without diapause stages. According to the authors, Polycomb complex members are up-regulated in diapause. Transcriptome analysis indicates dynamic regulation of metabolism and organ development."],
                className="card-text",
            ),
            row_heading,
            row_info_00,
        ],
    )]

row_00 = dbc.Row(
    [
        dbc.Col(dbc.Card(card_content_00, color="primary", outline=True)),
    ],
    className="mb-4",
)
"""

#------------------------------------------------------------------------------------
# Drop downs for tissue, strain, condition, sex, ibrary preparation protocol, theme

dropdown_filters = html.Div([
    html.Span(["Species"]),
    #html.Span(["species/strain"]),
    dcc.Dropdown([], [], placeholder='Select strains', multi=True, id='strain-dropdown-others'),
    html.Br(),
    "Tissue",
    dcc.Dropdown([], [], placeholder='Select tissues', multi=True, id='tissue-dropdown-others'),
    html.Br(),
    "Sex",
    dcc.Dropdown([], [], placeholder='Select sex', multi=True, id='sex-dropdown-others'),
    html.Br(),
    "Library preparation protocol",
    dcc.Dropdown([], [], placeholder='Select library preparation protocol', multi=True, id='library-dropdown-others'),
    html.Br(),
    "Condition",
    dcc.Dropdown([], [], placeholder='Select conditions', multi=True, id='condition-dropdown-others'),
    html.Br(),
    "Theme",
    dcc.Dropdown([], [], placeholder='Select conditions', multi=True, id='theme-dropdown-others'),
    html.Br(),
    dbc.Row([dbc.Col(dbc.Button("Search", id="filter-button-others", className="me-2", n_clicks=0),width="auto"), 
             dbc.Col(dbc.Button("Clear", id="clear-button-others", className="me-2", n_clicks=0), width="auto")]),
    
    html.Div(id='dd-filters-others')
])

#----------------------------accordian-----------------------------------------------

accordion = dbc.Col(dbc.Container([
    dbc.Accordion(
        [
            dbc.AccordionItem(
                dropdown_filters,
                title="Search by filters",
            ),
        ],
        always_open=True,
    )
]))

#-----------------------------list of cards------------------------------------------

list_of_cards = dbc.Col(html.Div(children=[], id="list-of-cards-others"), width=9)

"""
list_of_cards = html.Div([
    html.Br(),
    row_00,
    row_01,
    row_03,
    row_04,
])
"""

#-------------------------------------layout-----------------------------------------

layout = html.Div(
            id="layout-datasets-others",
            children=[
                dcc.Store(id="store-flag-datasets-others", data=[{"completed": False}]), 
                dbc.Row([
                    accordion,
                    list_of_cards
                ])
            ],
            style={'padding-left': '1.5em', 'padding-top': '1.5em', 'padding-right': '1.5em'}
        )

#--------------------------------------render dict to card---------------------------

def render_dict_to_card(info_dict):
    x = []
    for i in info_dict:
        y = []
        if i  in ["Strain", "Tissue", "Sex", "Library", "Condition", "Theme"]:
            for j in info_dict[i]:
                y.append(dbc.Badge(j, color="white", text_color="secondary", className="border me-1"))
            x.append(dbc.Col(html.Div(y)))
    z = html.Div([dbc.Row(x)])
        
    card_content = [dbc.CardBody([
         html.H5(dcc.Link(info_dict["title"][0], href=info_dict["href"][0]), className="card-title"),
         html.P(info_dict["description"], className="card-text"),
         row_heading,
         z
    ])]
    
    row = dbc.Row([
            dbc.Col(dbc.Card(card_content, color="primary", outline=True)),
        ],
        className="mb-4",
    )
    return row
    
#--------------------------------------callback--------------------------------------

@callback(
    [
        Output("store-flag-datasets-others","data"),
        Output("strain-dropdown-others","options"),
        Output("tissue-dropdown-others","options"),
        Output("sex-dropdown-others","options"),
        Output("library-dropdown-others","options"),
        Output("condition-dropdown-others","options"),
        Output("theme-dropdown-others","options"),
        Output("filter-button-others","n_clicks"),
     ],
        Input("layout-datasets-others","id"), 
     [   
        State("store-flag-datasets-others","data"),
        State("list-of-cards-others","children"),
        State("filter-button-others","n_clicks")
     ]
)
def load_file(layout_id, flag_data, cards, filter_clicks):
    global datasets, strain, tissue, sex, library, condition, theme 
    cards.append(html.Br())
    if datasets is None:
            # Open and load the JSON data
            with open('./assets/datasets_others.json', 'r') as f:
                 datasets = json.load(f)
            for i in datasets:
                 strain = strain + i["Strain"]
                 tissue = tissue + i["Tissue"]
                 sex = sex + i["Sex"]
                 library = library + i["Library"]
                 condition = condition + i["Condition"]
                 theme = theme + i["Theme"]
            flag_data=[{"completed":True}]
            return flag_data, sorted(set(strain)), sorted(set(tissue)), sorted(set(sex)), sorted(set(library)), sorted(set(condition)), sorted(set(theme)), 1
    return flag_data, sorted(set(strain)), sorted(set(tissue)), sorted(set(sex)), sorted(set(library)), sorted(set(condition)), sorted(set(theme)), filter_clicks 

#------------------------------------------------------------------------------------

def filter(datasets_dict, criteria_dict):
    filter_datasets_dict = datasets_dict.copy()
    to_remove = []
    for i in datasets_dict: 
        f_i = 1       
        for j in criteria_dict:
            f_j = 0
            for k in criteria_dict[j]:
                if k in i[j]:
                    f_j = 1
            if f_j == 0 and criteria_dict[j]!=[]:
                f_i = 0
        if (f_i == 0):
            if(i not in to_remove):
                to_remove.append(i)
            
    for i in to_remove:
        filter_datasets_dict.remove(i)
    return filter_datasets_dict

#--------------------------------show datasets on button click-----------------------

@callback(
    [
        Output("list-of-cards-others","children"),
        Output("strain-dropdown-others","value"),
        Output("tissue-dropdown-others","value"),
        Output("sex-dropdown-others","value"),
        Output("library-dropdown-others","value"),
        Output("condition-dropdown-others","value"),
        Output("theme-dropdown-others","value")
    ],
    [   
        Input("filter-button-others","n_clicks"),
        Input("clear-button-others","n_clicks")
    ],
    [
        State("list-of-cards-others","children"),
        State("strain-dropdown-others","value"),
        State("tissue-dropdown-others","value"),
        State("sex-dropdown-others","value"),
        State("library-dropdown-others","value"),
        State("condition-dropdown-others","value"),
        State("theme-dropdown-others","value"),
    ]
)
def filter_datasets(filter_clicks, clear_clicks, cards, strain, tissue, sex, library, condition, theme):
    global datasets

    if datasets is None:
         return cards, [], [], [], [], [], []
    
    if datasets is not None:
        
        all_datasets_cards = []

        for i in datasets:
            all_datasets_cards.append(render_dict_to_card(i))

        if ctx.triggered_id == "clear-button-others":
            return all_datasets_cards, [], [], [], [], [], []

        if filter_clicks == 0:
            return all_datasets_cards, [], [], [], [], [], []
       # elif filter_clicks > 0:
        elif filter_clicks > 0:
            criteria= {"Strain":strain, "Tissue":tissue, "Sex":sex, "Library":library, "Condition":condition, "Theme":theme}
            # if no criteria selected from drop down menus
            all_empty = all(value == [] for value in criteria.values())
            if(all_empty): 
                return all_datasets_cards, strain, tissue, sex, library, condition, theme
            else:
                tmp_cards = [html.Br()]
                datasets_to_render = filter(datasets, criteria)
                for i in datasets_to_render:
                    tmp_cards.append(render_dict_to_card(i))
                return tmp_cards, strain, tissue, sex, library, condition, theme
    
#------------------------------------------------------------------------------------         