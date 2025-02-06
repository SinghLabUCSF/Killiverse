import dash
from dash import html, dcc
import dash_bootstrap_components as dbc

dash.register_page(__name__, path='/')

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

badge_species_0 = html.I(dbc.Badge("Nothobranchius furzeri",color="white",text_color="primary",className="border me-1"))
badge_organ_0_0 = dbc.Badge("Brain",color="white",text_color="primary",className="border me-1")
badge_organ_0_1 = dbc.Badge("Liver",color="white",text_color="primary",className="border me-1")
badge_sex_0     = dbc.Badge("Male",color="white",text_color="primary",className="border me-1")
badge_library_prep_0 = dbc.Badge("Bulk RNA-seq",color="white",text_color="primary",className="border me-1")
badge_condition_0 = dbc.Badge("normal",color="white",text_color="primary",className="border me-1")
badge_theme_0 = dbc.Badge("Aging",color="white",text_color="primary",className="border me-1")

row_info_1 = html.Div(
    [
        dbc.Row(
            [
                dbc.Col(html.Div([badge_species_0])),
                dbc.Col(html.Div([badge_organ_0_0, badge_organ_0_1, badge_organ_0_0, badge_organ_0_1, badge_organ_0_0, badge_organ_0_1, badge_organ_0_0, badge_organ_0_1])),
                dbc.Col(html.Div([badge_sex_0])),
                dbc.Col(html.Div([badge_library_prep_0])),
                dbc.Col(html.Div([badge_condition_0])),
                dbc.Col(html.Div([badge_theme_0])),                 
            ]
        ),
    ]
) 

card_content_1 = [
    dbc.CardBody(
        [
            html.H5(dcc.Link("Vertebrate diapause preserves organisms long term through Polycomb complex members", href="bulk-rna-seq"), className="card-title"),
            html.P(
                ["""Diapause is a state of suspended development that helps organisms survive extreme environments.
                How diapause protects living organisms is largely unknown. Using the African turquoise killifish """,
                html.Em("Nothobranchius furzeri"),""" we show that diapause preserves complex organisms for extremely long
                periods of time without trade-offs for subsequent adult growth, fertility, and life span. Transcriptome
                analyses indicate that diapause is an active state, with dynamic regulation of metabolism and
                organ development genes. The most up-regulated genes in diapause include Polycomb complex members.
                The chromatin mark regulated by Polycomb, H3K27me3, is maintained at key developmental genes in
                diapause, and the Polycomb member CBX7 mediates repression of metabolism and muscle genes in diapause.
                CBX7 is functionally required for muscle preservation and diapause maintenance.
                Thus, vertebrate diapause is a state of suspended life that is actively maintained by specific chromatin
                regulators, and this has implications for long-term organism preservation."""],
                className="card-text",
            ),
            row_heading,
            row_info_1,
        ],
    )]

card_content_2 = [
    dbc.CardBody(
        [
            html.H5("Widespread sex-dimorphism in aging and age-related diseases", className="card-title"),
            html.P(
                ["""Although aging is a conserved phenomenon across evolutionary distant species, aspects of the aging 
                 process have been found to differ between males and females of the same species. Indeed, observations 
                 across mammalian studies have revealed the existence of longevity and health disparities between sexes, 
                 including in humans (i.e. with a female or male advantage). However, the underlying mechanisms for these 
                 sex differences in health and lifespan remain poorly understood, and it is unclear which aspects of this 
                 dimorphism stem from hormonal differences (i.e. predominance of estrogens vs. androgens) or from karyotypic 
                 differences (i.e. XX vs. XY sex chromosome complement). In this review, we discuss the state of the knowledge 
                 in terms of sex-dimorphism in various aspects of aging, and in human age-related diseases. Where the interplay 
                 between sex differences and age-related differences has not been explored fully, we present the state of the 
                 field, to highlight important future research directions. We also discuss various dietary, drug or genetic 
                 interventions that were shown to improve longevity in a sex-dimorphic fashion. Finally, emerging tools and 
                 models that can be leveraged to decipher the mechanisms underlying sex differences in aging are also briefly 
                 discussed."""],
                className="card-text",
            ),
        ],
    ),
]

row_1 = dbc.Row(
    [
        dbc.Col(dbc.Card(card_content_1, color="primary", outline=True)),
    ],
    className="mb-4",
)

row_2 = dbc.Row(
    [
        dbc.Col(dbc.Card(card_content_2, color="primary", outline=True)),
    ],
    className="mb-4",
)

# Drop downs for organ, strain, disease, cell type, sex, 
# library preparation protocol, age

dropdown_filters = html.Div([
    "Tissue",
    dcc.Dropdown(['kidney', 'liver', 'brain', 'heart', 'blood', 'bone marrow'], [], placeholder='Select tissues', multi=True, id='tissue-dropdown'),
    html.Br(),
    "Strain",
    dcc.Dropdown(['MZM0403', 'MZM0410', 'Wild'], [], placeholder='Select strains', multi=True, id='strain-dropdown'),
    html.Br(),
    "Condition",
    dcc.Dropdown(['rapamycin treatment', 'calorie restriction', 'diapause', 'pre-diapause'], [], placeholder='Select conditions', multi=True, id='condition-dropdown'),
    html.Br(),
    "Cell type",
    dcc.Dropdown(['microglia', 'monocyte', 'lymphocite', 'platelet'], [], placeholder='Select cell types', multi=True, id='cell-type-dropdown'),
    html.Br(),
    "Sex",
    dcc.Dropdown(['male', 'female', 'other'], [], placeholder='Select sex', multi=True, id='sex-dropdown'),
    html.Br(),
    "Library preparation protocol",
    dcc.Dropdown(['bulk RNA-seq', 'scRNA-seq', 'ATAC-seq'], [], placeholder='Select library preparation protocol', multi=True, id='library-preparation-protocol-dropdown'),
    html.Br(),
    "Age or development stage",
    dcc.Dropdown(['diapause', '4 months', '1 month', 'pre-diapause', '2 months'], [], placeholder='Select age/development stage', multi=True, id='age-dropdown'),

    html.Div(id='dd-filters')
])

accordion = dbc.Container([
    html.Br(),
    dbc.Accordion(
        [
            dbc.AccordionItem(
                dropdown_filters,
                title="Search by filters",
            ),
            dbc.AccordionItem(
                #"This is the content of the second section",
                html.Div([dcc.Input(id="search-metadata", 
                                    type="text", 
                                    placeholder="Enter keyword to search", 
                                    size='40', 
                                    style={'marginRight':'10px'}), 
                        dbc.Button("Click me", 
                                   id="example-button", className="me-2", n_clicks=0)]),
                title="Search by text",
            ),
        ],
        always_open=True,
    #    style={
        #    'position': 'fixed',
         #   "width": "40%"
     #   }
    )
])

list_of_cards = html.Div([
    html.Br(),
    row_1,
    row_2,
    row_1,
    row_2,
    row_1,
    row_2,
    html.Br(),
    html.Br()
])

layout = html.Div([
    dbc.Row([
        dbc.Col(accordion),
        dbc.Col(list_of_cards, width=9)
    ]
      #justify='start'
        )
])