import dash
from dash import html, dcc, callback, Input, Output

dash.register_page(__name__)
"""
layout = html.Div([
    html.Div([ 
        html.Br(),
        html.H4('Email: Param.Singh@ucsf.edu'),
        html.H4('513 Parnassus Ave, MSB, S1364'),
        html.H4('San Francisco, CA 94143')
    ])
])
"""

layout = html.Div(
  [   
    html.Br(),
    dcc.Markdown('''             
      ##### Prof. Param Priya Singh  
      ##### [Department of Anatomy](https://anatomy.ucsf.edu/) and [Bakar Aging Research Institute](https://geroscience.ucsf.edu/)
      ##### University of California, San Francisco  
      ##### https://www.singhlabucsf.org/                                     
      ##### Email: [Param.Singh@ucsf.edu] (mailto:Param.Singh@ucsf.edu) 
      ##### 513 Parnassus Ave, MSB, S1364   
      ##### San Francisco, CA 94143 
    ''')
  ]
)
