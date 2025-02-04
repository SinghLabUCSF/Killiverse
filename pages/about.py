import dash
from dash import html
import dash_bootstrap_components as dbc

dash.register_page(__name__, path='/')

card_content_1 = [
#    dbc.CardHeader([html.H5("Vertebrate diapause preserves organisms long term through Polycomb complex members", className="card-title")]),
    dbc.CardBody(
        [
            html.H5("Vertebrate diapause preserves organisms long term through Polycomb complex members", className="card-title"),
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
            dbc.Button("Explore", color="primary",href='bulk-rna-seq'),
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
            dbc.Button("Explore", color="primary",href='bulk-rna-seq'),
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



layout = html.Div([
    html.Br(),
    row_1,
    row_2
])