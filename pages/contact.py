import dash
from dash import html, dcc, callback, Input, Output

dash.register_page(__name__)

layout = html.Div(
  [   
    dcc.Markdown(
    '''             
      Prof. Param Priya Singh  
      [Department of Anatomy](https://anatomy.ucsf.edu/) and [Bakar Aging Research Institute](https://geroscience.ucsf.edu/)  
      University of California, San Francisco  
      https://www.singhlabucsf.org/                                     
      Email: [param.singh@ucsf.edu] (mailto:param.singh@ucsf.edu)   
      513 Parnassus Ave, MSB, S1364   
      San Francisco, CA 94143 
    ''')
  ],
  style={'padding-left': '1.5em','padding-top': '1.5em'}
)
