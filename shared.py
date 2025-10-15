import json

gene_list = []
with open('../assets/genes_ncbi_grz_refseq_2014.json', 'r') as f:
    gene_list = json.load(f)