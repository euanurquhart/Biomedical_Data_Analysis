# Reproducible Analysis of Human Skin and Palate Wound Healing Gene Expression

## Project Overview

This project involves the computational reanalysis of publicly available gene expression data from a human wound-healing study, investigating transcriptional differences between skin and palate tissue following injury.

Using the dataset published by Leonardo et al. (2023), the analysis examines tissue-specific gene expression patterns over the first seven days of wound healing, with the aim of identifying differentially expressed genes and the biological processes associated with these differences.

The work is underpinned by a reproducible computational framework combining Python-based data analysis with planned SQL and R integration. Particular emphasis is placed on appropriate statistical methodology, robust data handling and transparent documentation to support the reliability and reproducibility of the findings.

## Research Background and Data Source

This analysis is based on the study:

**Leonardo, T. R., Chen, L., Schrementi, M. E., Shi, J., Marucha, P. T., Glass, K., & DiPietro, L. A. (2023).** Transcriptional changes in human palate and skin healing. *Wound Repair and Regeneration*, 31(2), 156–170.

[Read the original publication](https://doi.org/10.1111/wrr.13068)

The original study investigated transcriptional responses to injury in human palate and skin tissue over the first seven days following wounding.

The associated gene expression dataset is publicly available through the NCBI Gene Expression Omnibus:

- **GEO accession:** [GSE209609](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE209609)
- **Organism:** *Homo sapiens*
- **Experimental platform:** [GPL29499](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GPL29499)
- **Data type:** Microarray gene expression

The dataset contains 96 samples from 18 participants (9 female and 9 male), covering two tissue types and five time points:

- Unwounded baseline (0 hours)
- 6 hours
- Day 1
- Day 3
- Day 7

The processed expression data contain log2 RMA-normalised values.

## Project Objectives

The project is structured into stages:

1. **Data acquisition and exploratory analysis:** Extract and structure the GEO data, validate sample metadata and expression values, investigate sample composition and assess gene annotation coverage.
2. **Differential expression analysis:** Investigate changes in gene expression over time and differences between tissue types.
3. **Statistical modelling:** Develop appropriate models that account for the repeated-measures structure of the dataset and address multiple testing.
4. **Biological interpretation:** Investigate enriched biological pathways and processes associated with wound healing.
5. **Comparison with the original study:** Compare findings with the published analysis and investigate methodological differences.

The project is ongoing, with the initial data processing and exploratory analysis completed.

### Tools and Technologies

| Tool | Application | Status |
|---|---|---|
| Python | Data processing and analysis | In use |
| pandas | Data extraction, manipulation and validation | In use |
| NumPy | Numerical operations | In use |
| Matplotlib | Data visualisation | In use |
| Jupyter Notebook | Reproducible analysis and documentation | In use |
| SQL / SQLite | Structured data storage, querying and manipulation | Planned |
| R | Statistical analysis and differential gene expression | Planned |
| Bioconductor / limma | Microarray analysis and differential expression | Planned |
| Git and GitHub | Version control and project management | In use |

The project will incorporate Python-based data processing, SQL-based data management and R-based statistical analysis. Additional tools will be introduced as the project progresses.

The analysis includes:

- Extraction and organisation of sample-level metadata from GEO Series Matrix files.
- Loading and validation of the processed gene expression matrix.
- Verification of sample identifiers and consistency between metadata and expression data.
- Exploratory analysis of expression distributions and sample composition.
- Integration of gene annotation information.
- Assessment of annotation coverage and comparison with the original publication.

## Repository Structure

```text
Biomedical_Data_Analysis/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── notebooks/
│   ├── 01_dataset_exploration.ipynb
│   └── 02_sqlite_database_design_and_management.ipynb
│
├── SRC/
│   ├── __init__.py
│   └── data_loader.py
│
├── scripts/
│
├── R/
│
├── results/
│   ├── figures/
│   └── tables/
│
├── .gitignore
├── environment.yml
├── requirements.txt
└── README.md

Raw data files are excluded from version control. They can be obtained from the GEO accession and platform links above.

## Getting Started

### Prerequisites

- Git
- Miniconda or Anaconda

### 1. Clone the repository

```bash
git clone https://github.com/euanurquhart/Biomedical_Data_Analysis.git
cd Biomedical_Data_Analysis
```

### 2. Obtain the data

Download the following files:

- GEO Series Matrix: `GSE209609_series_matrix.txt`
- Platform annotation: `GPL29499_annotation.txt`

Place both files in the `data/raw/` directory, retaining these filenames.

### 3. Set up the Python environment

Create the Conda environment from the provided configuration file:

```bash
conda env create -f environment.yml
```

Activate the environment:

```bash
conda activate wound-healing
```

### 4. Run the analysis

Open the project in Jupyter Notebook or Visual Studio Code and run:

`notebooks/01_dataset_exploration.ipynb`

Run the notebook sequentially from the first cell to reproduce the Stage 1 data processing and exploratory analysis.

## Current Project Status

**Stage 1 – Data processing and exploratory analysis: Completed**

The initial analysis established a reproducible workflow and validated the processed expression dataset.

Key findings from this stage:

- 20,056 expression features across 96 samples.
- 18 participants represented in the dataset.
- 45 skin samples and 51 palate samples.
- Five sampling time points spanning the first seven days after injury.
- Sample identifiers and expression matrix structure successfully validated.
- Gene annotation information integrated and annotation coverage assessed.

### Annotation Coverage and Comparison with the Original Study

During annotation validation, a discrepancy was identified between the number of features with an HGNC gene symbol in the downloaded platform annotation file (18,083) and the number of annotated genes reported in the original publication (18,117). The difference of 34 features has not yet been resolved. All 20,056 expression features have therefore been retained at this stage, with the discrepancy documented for further investigation during subsequent analysis.

Subsequent stages will build on this validated dataset to investigate differential expression, statistical relationships and biological pathways.

## Author

**Euan Douglas Urquhart**

Biomedical Engineering | Computational Biology | Data Analysis

[GitHub](https://github.com/euanurquhart) · [LinkedIn](https://linkedin.com/in/euanurquhart)