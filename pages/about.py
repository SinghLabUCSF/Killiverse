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

badge_species_00 = dbc.Badge("GRZ",color="white",text_color="primary",className="border me-1")
badge_organ_00_0 = dbc.Badge("embryo",color="white",text_color="primary",className="border me-1")
badge_sex_00     = dbc.Badge("not determined",color="white",text_color="primary",className="border me-1")
badge_library_prep_00 = dbc.Badge("bulk RNA-seq",color="white",text_color="primary",className="border me-1")
badge_condition_00_0 = dbc.Badge("normal",color="white",text_color="primary",className="border me-1")
badge_condition_00_1 = dbc.Badge("diapause",color="white",text_color="primary",className="border me-1")
badge_condition_00_2 = dbc.Badge("pre-diapause",color="white",text_color="primary",className="border me-1")

badge_theme_00 = dbc.Badge("development",color="white",text_color="primary",className="border me-1")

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

badge_species_01 = dbc.Badge("GRZ",color="white",text_color="primary",className="border me-1")
badge_tissue_0_01 = dbc.Badge("kidney",color="white",text_color="primary",className="border me-1")
badge_tissue_1_01 = dbc.Badge("liver",color="white",text_color="primary",className="border me-1")
badge_tissue_2_01 = dbc.Badge("spleen",color="white",text_color="primary",className="border me-1")
badge_tissue_3_01 = dbc.Badge("blood",color="white",text_color="primary",className="border me-1")
badge_sex_0_01     = dbc.Badge("male",color="white",text_color="primary",className="border me-1")
badge_sex_1_01     = dbc.Badge("female",color="white",text_color="primary",className="border me-1")
badge_library_prep_01 = dbc.Badge("scRNA-seq",color="white",text_color="primary",className="border me-1")
badge_condition_01 = dbc.Badge("normal",color="white",text_color="primary",className="border me-1")
badge_theme_01 = dbc.Badge("aging",color="white",text_color="primary",className="border me-1")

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

card_content_00 = [
    dbc.CardBody(
        [
            html.H5(dcc.Link("Vertebrate diapause preserves organisms long term through Polycomb complex members", href="bulk-rna-seq-00"), className="card-title"),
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
            row_info_00,
        ],
    )]

card_content_01 = [
    dbc.CardBody(
        [
            html.H5(dcc.Link("Widespread sex dimorphism across single-cell transcriptomes of adult African turquoise killifish tissues", href="sc-rna-seq-01" ), className="card-title"),
            html.P(
                ["""The African turquoise killifish (Nothobranchius furzeri), the shortest-lived vertebrate that can be bred in captivity, 
                 is an emerging model organism for aging research. Here, we describe a multitissue, single-cell gene expression atlas of 
                 female and male blood, kidney, liver, and spleen. We annotate 22 cell types, define marker genes, and infer differentiation 
                 trajectories. We find pervasive sex-dimorphic gene expression across cell types. Sex-dimorphic genes tend to be linked to 
                 lipid metabolism, consistent with clear differences in lipid storage in female vs. male turquoise killifish livers. We use 
                 machine learning to predict sex using single-cell gene expression and identify potential markers for molecular sex identity. 
                 As a proof of principle, we show that our atlas can be used to deconvolute existing bulk RNA sequencing (RNA-seq) data to 
                 obtain accurate estimates of cell type proportions. This atlas can be a resource to the community that could be leveraged to 
                 develop cell-type-specific expression in transgenic animals."""],
                className="card-text",
            ),
            row_heading,
            row_info_01,
        ],
    ),
]

row_00 = dbc.Row(
    [
        dbc.Col(dbc.Card(card_content_00, color="primary", outline=True)),
    ],
    className="mb-4",
)

row_01 = dbc.Row(
    [
        dbc.Col(dbc.Card(card_content_01, color="primary", outline=True)),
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
                                    size='30', 
                                    style={'marginRight':'10px'}), 
                        dbc.Button("Search", 
                                   id="example-button", className="me-2", n_clicks=0)]),
                title="Search by text",
            ),
        ],
        always_open=True,
    )
])

list_of_cards = html.Div([
    html.Br(),
    row_00,
    row_01,
    html.Br(),
    html.Br()
])


layout = html.Div(
            children=[
                dbc.Row([
                    dbc.Col(accordion),
                    dbc.Col(list_of_cards, width=9)
                ])
            ]
        )
