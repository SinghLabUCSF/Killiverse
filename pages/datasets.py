import dash
from dash import html, dcc, callback, Output, Input, State
import dash_bootstrap_components as dbc
import json

dash.register_page(__name__)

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

#------------------------------------------------STUDY_00------------------------------------------------------------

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
                ["""
                 RNA-seq datasets from embryos in pre-diapause, diapause (3 days, 6 days and 1 month), and without diapause stages. 
                 According to the authors, Polycomb complex members are up-regulated in diapause. Transcriptome analysis indicates 
                 dynamic regulation of metabolism and organ development.
                 """],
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

#----------------------------------------------------STUDY_01--------------------------------------------------------

badge_species_01        = dbc.Badge("GRZ",color="white",text_color="secondary",className="border me-1")
badge_tissue_0_01       = dbc.Badge("blood",color="white",text_color="secondary",className="border me-1")
badge_tissue_1_01       = dbc.Badge("kidney",color="white",text_color="secondary",className="border me-1")
badge_tissue_2_01       = dbc.Badge("liver",color="white",text_color="secondary",className="border me-1")
badge_tissue_3_01       = dbc.Badge("spleen",color="white",text_color="secondary",className="border me-1")
badge_sex_0_01          = dbc.Badge("male",color="white",text_color="secondary",className="border me-1")
badge_sex_1_01          = dbc.Badge("female",color="white",text_color="secondary",className="border me-1")
badge_library_prep_01   = dbc.Badge("scRNA-seq",color="white",text_color="secondary",className="border me-1")
badge_condition_01      = dbc.Badge("6 weeks",color="white",text_color="secondary",className="border me-1")
badge_theme_01          = dbc.Badge("aging",color="white",text_color="secondary",className="border me-1")

row_info_01 = html.Div(
    [
        dbc.Row(
            [
                dbc.Col(html.Div([badge_species_01])),
                dbc.Col(html.Div([badge_tissue_0_01,badge_tissue_1_01,badge_tissue_2_01,badge_tissue_3_01])),
                dbc.Col(html.Div([badge_sex_0_01, badge_sex_1_01])),
                dbc.Col(html.Div([badge_library_prep_01])),
                dbc.Col(html.Div([badge_condition_01])),
                dbc.Col(html.Div([badge_theme_01])),                 
            ]
        ),
    ]
) 

card_content_01 = [
    dbc.CardBody(
        [
            html.H5(dcc.Link("Widespread sex dimorphism across single-cell transcriptomes of adult African turquoise killifish tissues", href="sc-rna-seq-01" ), className="card-title"),
            html.P(
                ["""Multitissue, single-cell gene expression atlas of female and male blood, kidney, liver, and spleen. 
                 Authors have annotated 22 cell types. The authors report widespread sex-dimorphic gene expression, 
                 particularly in genes associated with lipid metabolism. """],
                className="card-text",
            ),
            row_heading,
            row_info_01,
        ],
    ),
]

row_01 = dbc.Row(
    [
        dbc.Col(dbc.Card(card_content_01, color="primary", outline=True)),
    ],
    className="mb-4",
)

#----------------------------------------------STUDY_02--------------------------------------------------------------

badge_species_02        = dbc.Badge("MZM 04/10",color="white",text_color="primary",className="border me-1")
badge_tissue_0_02       = dbc.Badge("brain",color="white",text_color="primary",className="border me-1")
badge_sex_0_02          = dbc.Badge("male",color="white",text_color="primary",className="border me-1")
badge_library_prep_02   = dbc.Badge("bulk RNA-seq",color="white",text_color="primary",className="border me-1")
badge_condition_02      = dbc.Badge("normal",color="white",text_color="primary",className="border me-1")
badge_theme_02          = dbc.Badge("aging",color="white",text_color="primary",className="border me-1")

row_info_02 = html.Div(
    [
        dbc.Row(
            [
                dbc.Col(html.Div([badge_species_02])),
                dbc.Col(html.Div([badge_tissue_0_02])),
                dbc.Col(html.Div([badge_sex_0_02])),
                dbc.Col(html.Div([badge_library_prep_02])),
                dbc.Col(html.Div([badge_condition_02])),
                dbc.Col(html.Div([badge_theme_02])),                 
            ]
        ),
    ]
) 

card_content_02 = [
    dbc.CardBody(
        [
            html.H5(dcc.Link("RNA-seq of the aging brain in the short-lived fish N. furzeri – conserved pathways and novel genes associated with neurogenesis", href="/" ), className="card-title"),
            html.P(
                ["""The brains of teleost fish show extensive adult neurogenesis and neuronal regeneration. The patterns of gene regulation during fish brain aging are unknown. 
                 The short-lived teleost fish Nothobranchius furzeri shows markers of brain aging including reduced learning performances, gliosis, and reduced adult neurogenesis. 
                 We used RNA-seq to quantify genome-wide transcript regulation and sampled five different time points to characterize whole-genome transcript regulation during 
                 brain aging of N. furzeri. Comparison with human datasets revealed conserved up-regulation of ribosome, lysosome, and complement activation and conserved 
                 down-regulation of synapse, mitochondrion, proteasome, and spliceosome. Down-regulated genes differ in their temporal profiles: neurogenesis and extracellular 
                 matrix genes showed rapid decay, synaptic and axonal genes a progressive decay. A substantial proportion of differentially expressed genes (~40%) showed inversion 
                 of their temporal profiles in the last time point: spliceosome and proteasome showed initial down-regulation and stress-response genes initial up-regulation. 
                 Extensive regulation was detected for chromatin remodelers of the DNMT and CBX families as well as members of the polycomb complex and was mirrored by an 
                 up-regulation of the H3K27me3 epigenetic mark. Network analysis showed extensive coregulation of cell cycle/DNA synthesis genes with the uncharacterized zinc-finger 
                 protein ZNF367 as central hub. In situ hybridization showed that ZNF367 is expressed in neuronal stem cell niches of both embryonic zebrafish and adult N. furzeri. 
                 Other genes down-regulated with age, not previously associated with adult neurogenesis and with similar patterns of expression are AGR2, DNMT3A, KRCP, MEX3A, 
                 SCML4, and CBX1. CBX7, on the other hand, was up-regulated with age."""],
                className="card-text",
            ),
            row_heading,
            row_info_02,
        ],
    ),
]

row_02 = dbc.Row(
    [
        dbc.Col(dbc.Card(card_content_02, color="primary", outline=True)),
    ],
    className="mb-4",
)

#----------------------------------------------STUDY_03--------------------------------------------------------------

badge_species_03        = dbc.Badge("GRZ",color="white",text_color="secondary",className="border me-1")
badge_tissue_0_03       = dbc.Badge("brain",color="white",text_color="secondary",className="border me-1")
badge_tissue_1_03       = dbc.Badge("heart",color="white",text_color="secondary",className="border me-1")
badge_tissue_2_03       = dbc.Badge("muscle",color="white",text_color="secondary",className="border me-1")
badge_tissue_3_03       = dbc.Badge("spleen",color="white",text_color="secondary",className="border me-1")
badge_sex_0_03          = dbc.Badge("male",color="white",text_color="secondary",className="border me-1")
badge_sex_1_03          = dbc.Badge("female",color="white",text_color="secondary",className="border me-1")
badge_library_prep_03   = dbc.Badge("bulk RNA-seq",color="white",text_color="secondary",className="border me-1")
badge_condition_0_03      = dbc.Badge("6 weeks",color="white",text_color="secondary",className="border me-1")
badge_condition_1_03      = dbc.Badge("16 weeks",color="white",text_color="secondary",className="border me-1")
badge_theme_03          = dbc.Badge("aging",color="white",text_color="secondary",className="border me-1")

row_info_03 = html.Div(
    [
        dbc.Row(
            [
                dbc.Col(html.Div([badge_species_03])),
                dbc.Col(html.Div([badge_tissue_0_03, badge_tissue_1_03, badge_tissue_2_03, badge_tissue_3_03])),
                dbc.Col(html.Div([badge_sex_0_03, badge_sex_1_03])),
                dbc.Col(html.Div([badge_library_prep_03])),
                dbc.Col(html.Div([badge_condition_0_03, badge_condition_1_03])),
                dbc.Col(html.Div([badge_theme_03])),                 
            ]
        ),
    ]
) 

card_content_03 = [
    dbc.CardBody(
        [
            html.H5(dcc.Link("Transcriptomes of aging brain, heart, muscle, and spleen from female and male African turquoise killifish", href="bulk-rna-seq-02" ), className="card-title"),
            html.P(
                 ["""RNA-seq datasets were generated from brain, heart, muscle, and spleen tissues of the African turquoise killifish (GRZ strain). 
                  Samples were collected from both young (6-week-old) and old (16-week-old) male and female fish. Each age and sex group included 
                  4-5 biological replicates The authors observed pronounced age-related changes in gene expression across all tissues, with 
                  relatively modest differences between sexes."""],
                className="card-text",
            ),
            row_heading,
            row_info_03,
        ],
    ),
]

row_03 = dbc.Row(
    [
        dbc.Col(dbc.Card(card_content_03, color="primary", outline=True)),
    ],
    className="mb-4",
)

#----------------------------------------------STUDY_04------------------------------------------------------

badge_species_04        = dbc.Badge("GRZ",color="white",text_color="secondary",className="border me-1")
badge_tissue_0_04       = dbc.Badge("liver",color="white",text_color="secondary",className="border me-1")
badge_sex_0_04          = dbc.Badge("male",color="white",text_color="secondary",className="border me-1")
badge_sex_1_04          = dbc.Badge("female",color="white",text_color="secondary",className="border me-1")
badge_library_prep_04   = dbc.Badge("bulk RNA-seq",color="white",text_color="secondary",className="border me-1")
badge_condition_0_04      = dbc.Badge("5 weeks",color="white",text_color="secondary",className="border me-1")
badge_condition_1_04      = dbc.Badge("25 weeks",color="white",text_color="secondary",className="border me-1")
badge_condition_2_04      = dbc.Badge("dnd1 mutant",color="white",text_color="secondary",className="border me-1")
badge_theme_00_04          = dbc.Badge("aging",color="white",text_color="secondary",className="border me-1")

row_info_04 = html.Div(
    [
        dbc.Row(
            [
                dbc.Col(html.Div([badge_species_04])),
                dbc.Col(html.Div([badge_tissue_0_04])),
                dbc.Col(html.Div([badge_sex_0_04, badge_sex_1_04])),
                dbc.Col(html.Div([badge_library_prep_04])),
                dbc.Col(html.Div([badge_condition_0_04, badge_condition_1_04, badge_condition_2_04])),
                dbc.Col(html.Div([badge_theme_00_04])),                 
            ]
        ),
    ]
) 

card_content_04 = [
    dbc.CardBody(
        [
            html.H5(dcc.Link("The killifish germline regulates longevity and somatic repair in a sex-specific manner", href="bulk-rna-seq-03" ), className="card-title"),
            html.P(
                ["""RNA-seq datasets were generated from livers of fish grouped by sex (male or female), genotype (WT or dnd1 Δ4/Δ4), and age (5 or 25 weeks). 
                 Each experimental group included 3-4 individual fish. Authors highlight sexually dimorphic phenotypes in response to germline manipulation. """],
                className="card-text",
            ),
            row_heading,
            row_info_04,
        ],
    ),
]

row_04 = dbc.Row(
    [
        dbc.Col(dbc.Card(card_content_04, color="primary", outline=True)),
    ],
    className="mb-4",
)

#------------------------------------------------------------------------------------------------------------

# Drop downs for tissue, strain, condition, sex, ibrary preparation protocol, theme

dropdown_filters = html.Div([
    "Strain",
    dcc.Dropdown([], [], placeholder='Select strains', multi=True, id='strain-dropdown'),
    html.Br(),
    "Tissue",
    dcc.Dropdown([], [], placeholder='Select tissues', multi=True, id='tissue-dropdown'),
    html.Br(),
    "Sex",
    dcc.Dropdown([], [], placeholder='Select sex', multi=True, id='sex-dropdown'),
    html.Br(),
    "Library preparation protocol",
    dcc.Dropdown([], [], placeholder='Select library preparation protocol', multi=True, id='library-dropdown'),
    html.Br(),
    "Condition",
    dcc.Dropdown([], [], placeholder='Select conditions', multi=True, id='condition-dropdown'),
    html.Br(),
    "Theme",
    dcc.Dropdown([], [], placeholder='Select conditions', multi=True, id='theme-dropdown'),
    html.Br(),
    dbc.Button("Search", id="filter-button", className="me-2", n_clicks=0),
    html.Div(id='dd-filters')
])

#----------------------------accordian--------------------------------------------------------------------

accordion = dbc.Col(dbc.Container([
    html.Br(),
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

#-----------------------------list of cards-------------------------------------------------------------------

list_of_cards = dbc.Col(html.Div(children=[], id="list-of-cards"), width=9)

"""
list_of_cards = html.Div([
    html.Br(),
    row_00,
    row_01,
    row_03,
    row_04,
    #row_02,
    html.Br(),
    html.Br()
])
"""

#-------------------------------------layout-----------------------------------------------------------

layout = html.Div(
            id="layout-datasets",
            children=[
                dcc.Store(id="store-flag-datasets", data=[{"completed": False}]), 
                dbc.Row([
                    accordion,
                    list_of_cards
                ])
            ]
        )

#--------------------------------------render dict to card----------------------------------------------------------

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
    
#--------------------------------------callback----------------------------------------------------------

@callback(
    [
        Output("store-flag-datasets","data"),
        Output("strain-dropdown","options"),
        Output("tissue-dropdown","options"),
        Output("sex-dropdown","options"),
        Output("library-dropdown","options"),
        Output("condition-dropdown","options"),
        Output("theme-dropdown","options"),
        Output("filter-button","n_clicks"),
     ],
        Input("layout-datasets","id"), 
     [   
        State("store-flag-datasets","data"),
        State("list-of-cards","children"),
        State("filter-button","n_clicks")
     ]
)
def load_file(layout_id, flag_data, cards, filter_clicks):
    global datasets, strain, tissue, sex, library, condition, theme 
    cards.append(html.Br())
    if datasets is None:
            # Open and load the JSON data
            with open('./assets/datasets.json', 'r') as f:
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

#------------------------------------------------------------------------------------------------

def filter(datasets_dict, criteria_dict):
    #print(criteria_dict)
    list_of_datasets = []
    for i in criteria_dict:
        #print("i",i)
        for j in criteria_dict[i]:
            #print("j",j)
            for k in datasets_dict:
                #print("k",k[i])
                if j in k[i]:
                    if k not in list_of_datasets:
                        list_of_datasets.append(k)
    return list_of_datasets

#--------------------------------show datasets on button click-----------------------------------------------------

@callback(
    Output("list-of-cards","children"),
    Input("filter-button","n_clicks"),
    [
        State("list-of-cards","children"),
        State("strain-dropdown","value"),
        State("tissue-dropdown","value"),
        State("sex-dropdown","value"),
        State("library-dropdown","value"),
        State("condition-dropdown","value"),
        State("theme-dropdown","value"),
    ]
)
def filter_datasets(clicks, cards, strain, tissue, sex, library, condition, theme):
    global datasets

    if datasets is None:
         return cards
         
    elif datasets is not None:
        
        all_datasets_cards = [html.Br()]
        for i in datasets:
            all_datasets_cards.append(render_dict_to_card(i))

        if clicks == 0:
            return all_datasets_cards
        elif clicks > 0:
            criteria= {"Strain":strain, "Tissue":tissue, "Sex":sex, "Library":library, "Condition":condition, "Theme":theme}
            # if no criteria selected from drop down menus
            all_empty = all(value == [] for value in criteria.values())
            if(all_empty): 
                return all_datasets_cards
            else:
                tmp_cards = [html.Br()]
                datasets_to_render = filter(datasets, criteria)
                for i in datasets_to_render:
                    tmp_cards.append(render_dict_to_card(i))
                return tmp_cards
    

    
          
           