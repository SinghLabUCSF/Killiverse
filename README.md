# Killiverse

Killiverse is a no-code, browser-based platform for exploring published omics datasets from killifish. It brings together bulk RNA-seq, single-cell and single-nucleus RNA-seq, proteomics and lipidomics data, with ortholog mapping across 22 vertebrate species.

## Contents of version 1.0

| | |
|---|---|
| Datasets | 50 datasets from 38 studies |
| Killifish species | *N. furzeri*, *N. guentheri*, *A. limnaeus*, *A. striatum*, *F. heteroclitus*, *K. marmoratus* |
| Comparison datasets | Multi-tissue aging data from human (GTEx) and mouse |
| Modalities | 37 bulk RNA-seq, 8 single-cell or single-nucleus RNA-seq, 3 proteomic, 2 lipidomic |
| Orthologs | OrthoFinder v3.2 across 22 vertebrate species |


## Repository structure

```
Killiverse/
├── app.py              # Dash application, navigation and layout
├── pages/              # One module per dataset page, plus help, orthologs and dataset lists
├── assets/             # Dataset metadata, gene lists, styles and per-study data
├── requirements.txt    # Python dependencies
└── Dockerfile          # Container used for deployment on Google Cloud Run
```

## Running locally

```bash
git clone https://github.com/SinghLabUCSF/Killiverse.git
cd Killiverse
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python app.py
```

Then open http://127.0.0.1:8050 in a browser. Some larger datasets are read from Google Cloud Storage and may require access to the `killiverse_data` bucket.

To run with Docker:

```bash
docker build -t killiverse .
docker run -p 8080:8080 killiverse
```

## Data availability

Processed data, count tables, processing scripts and ortholog analyses for version 1.0 are archived on Zenodo. 

## Citation

Killiverse is developed by the [Singh Lab](https://singhlabucsf.org/) at the University of California, San Francisco.
If you use Killiverse in your research, please cite:

> Mittal A, He CA, Singh PP. Killiverse: an interactive multi-omics web resource for killifish. *bioRxiv* (2026). [https://doi.org/10.64898/2026.06.16.731504](https://doi.org/10.64898/2026.06.16.731504)

## Contact

Questions, dataset suggestions and bug reports are welcome through [Killiverse contact page](https://killiverse.org/contact).
