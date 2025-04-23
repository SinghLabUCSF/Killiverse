import dash
from dash import html, dcc
import dash_bootstrap_components as dbc

dash.register_page(__name__, path='/')

#------------------------------------------------STUDY_00------------------------------------------------------------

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

badge_species_00        = dbc.Badge("GRZ",color="white",text_color="primary",className="border me-1")
badge_organ_00_0        = dbc.Badge("embryo",color="white",text_color="primary",className="border me-1")
badge_sex_00            = dbc.Badge("not determined",color="white",text_color="primary",className="border me-1")
badge_library_prep_00   = dbc.Badge("bulk RNA-seq",color="white",text_color="primary",className="border me-1")
badge_condition_00_0    = dbc.Badge("without diapause",color="white",text_color="primary",className="border me-1")
badge_condition_00_1    = dbc.Badge("diapause",color="white",text_color="primary",className="border me-1")
badge_condition_00_2    = dbc.Badge("pre-diapause",color="white",text_color="primary",className="border me-1")
badge_theme_00          = dbc.Badge("development",color="white",text_color="primary",className="border me-1")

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

row_00 = dbc.Row(
    [
        dbc.Col(dbc.Card(card_content_00, color="primary", outline=True)),
    ],
    className="mb-4",
)

#----------------------------------------------------STUDY_01--------------------------------------------------------

badge_species_01        = dbc.Badge("GRZ",color="white",text_color="primary",className="border me-1")
badge_tissue_0_01       = dbc.Badge("blood",color="white",text_color="primary",className="border me-1")
badge_tissue_1_01       = dbc.Badge("kidney",color="white",text_color="primary",className="border me-1")
badge_tissue_2_01       = dbc.Badge("liver",color="white",text_color="primary",className="border me-1")
badge_tissue_3_01       = dbc.Badge("spleen",color="white",text_color="primary",className="border me-1")
badge_sex_0_01          = dbc.Badge("male",color="white",text_color="primary",className="border me-1")
badge_sex_1_01          = dbc.Badge("female",color="white",text_color="primary",className="border me-1")
badge_library_prep_01   = dbc.Badge("scRNA-seq",color="white",text_color="primary",className="border me-1")
badge_condition_01      = dbc.Badge("6 weeks",color="white",text_color="primary",className="border me-1")
badge_theme_01          = dbc.Badge("aging",color="white",text_color="primary",className="border me-1")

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

badge_species_03        = dbc.Badge("GRZ",color="white",text_color="primary",className="border me-1")

badge_tissue_0_03       = dbc.Badge("brain",color="white",text_color="primary",className="border me-1")
badge_tissue_1_03       = dbc.Badge("heart",color="white",text_color="primary",className="border me-1")
badge_tissue_2_03       = dbc.Badge("muscle",color="white",text_color="primary",className="border me-1")
badge_tissue_3_03       = dbc.Badge("spleen",color="white",text_color="primary",className="border me-1")

badge_sex_0_03          = dbc.Badge("male",color="white",text_color="primary",className="border me-1")
badge_sex_1_03          = dbc.Badge("female",color="white",text_color="primary",className="border me-1")

badge_library_prep_03   = dbc.Badge("bulk RNA-seq",color="white",text_color="primary",className="border me-1")

badge_condition_0_03      = dbc.Badge("6 weeks",color="white",text_color="primary",className="border me-1")
badge_condition_1_03      = dbc.Badge("16 weeks",color="white",text_color="primary",className="border me-1")


badge_theme_03          = dbc.Badge("aging",color="white",text_color="primary",className="border me-1")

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
                ["""The African turquoise killifish is an emerging vertebrate model organism with great potential for aging research due to its naturally short lifespan. 
                 Thus far, turquoise killifish aging ‘omic’ studies have examined a single organ, single sex and/or evaluated samples from non-reference strains. Here, 
                 we describe a resource dataset of ribosomal RNA-depleted RNA-seq libraries generated from the brain, heart, muscle, and spleen from both sexes, as well 
                 as young and old animals, in the reference GRZ turquoise killifish strain. We provide basic quality control steps and demonstrate the utility of our 
                 dataset by performing differential gene expression and gene ontology analyses by age and sex. Importantly, we show that age has a greater impact than sex 
                 on transcriptional landscapes across probed tissues. Finally, we confirm transcription of transposable elements (TEs), which are highly abundant and increase 
                 in expression with age in brain tissue. This dataset will be a useful resource for exploring gene and TE expression as a function of both age and sex in a 
                 powerful naturally short-lived vertebrate model."""],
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

badge_species_04        = dbc.Badge("GRZ",color="white",text_color="primary",className="border me-1")

badge_tissue_0_04       = dbc.Badge("liver",color="white",text_color="primary",className="border me-1")

badge_sex_0_04          = dbc.Badge("male",color="white",text_color="primary",className="border me-1")
badge_sex_1_04          = dbc.Badge("female",color="white",text_color="primary",className="border me-1")

badge_library_prep_04   = dbc.Badge("bulk RNA-seq",color="white",text_color="primary",className="border me-1")

badge_condition_0_04      = dbc.Badge("5 weeks",color="white",text_color="primary",className="border me-1")
badge_condition_1_04      = dbc.Badge("25 weeks",color="white",text_color="primary",className="border me-1")
badge_condition_2_04      = dbc.Badge("dnd1 mutant",color="white",text_color="primary",className="border me-1")

badge_theme_00_04          = dbc.Badge("aging",color="white",text_color="primary",className="border me-1")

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
                ["""Classical evolutionary theories propose tradeoffs among reproduction, damage repair and lifespan. However, the specific role of the
                germline in shaping vertebrate aging remains largely unknown. In this study, we used the turquoise killifish (Nothobranchius furzeri) 
                 to genetically arrest germline development at discrete stages and examine how different modes of infertility impact life history. We 
                 first constructed a comprehensive single-cell gonadal atlas, providing cell-type-specific markers for downstream phenotypic analysis. 
                 We show here that germline depletion—but not arresting germline differentiation—enhances damage repair in female killifish. Conversely, 
                 germline-depleted males instead showed an extension in lifespan and rejuvenated metabolic functions. Through further transcriptomic 
                 nalysis, we highlight enrichment of pro-longevity pathways and genes in germline-depleted male killifish and demonstrate functional 
                 conservation of how these factors may regulate longevity in germline-depleted Caenorhabditis elegans. Our results, therefore, 
                 demonstrate that different germline manipulation paradigms can yield pronounced sexually dimorphic phenotypes, implying alternative 
                 responses to classical evolutionary tradeoffs."""],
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
    row_03,
    row_04,
    #row_02,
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
