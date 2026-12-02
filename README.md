# Healthcare Claims ETL Pipeline

An end-to-end healthcare claims data engineering project built using Python, Pandas, and Azure Data Lake Storage Gen2.

## Project Overview

This project demonstrates an ETL pipeline that processes healthcare claims data through three data lake layers:

- **Bronze:** Raw healthcare claims, member, and provider CSV files.
- **Silver:** Processed datasets created from Bronze data.
- **Gold:** Analytics-ready claims data and provider-level summary metrics.

The pipeline includes data quality checks, duplicate claim investigation, quarantine handling, data transformations, and Azure Blob Storage uploads.

## Architecture

```text
Source CSV Files
      |
      v
  Bronze Layer
      |
      v
  Silver Layer
      |
      v
  Gold Transformation
      |
      +----> gold_claims.csv
      |
      +----> provider_summary.csv
      |
      v
 Azure Gold Container
```

## Technologies Used

- Python
- Pandas
- NumPy
- Azure Data Lake Storage Gen2
- Azure Blob Storage SDK
- Python dotenv
- Git and GitHub
- Visual Studio Code

## Project Structure

```text
healthcare-claims-etl-pipeline/
|
|-- data/
|   |-- claims.csv
|   |-- members.csv
|   |-- providers.csv
|   |-- silver/
|   |-- gold/
|   |-- quarantine/
|
|-- data_generator/
|   |-- generate_claims.py
|
|-- docs/
|-- notebooks/
|-- sql/
|-- tests/
|
|-- bronze_to_silver.py
|-- transform_to_gold.py
|-- upload_to_bronze.py
|-- upload_to_gold.py
|-- requirements.txt
|-- .gitignore
|-- README.md
```

## Data Quality Checks

The source claims dataset contains intentionally introduced data quality issues.

The pipeline identifies and handles issues including:

- Duplicate claim IDs
- Conflicting claim records
- Missing member references
- Invalid service dates
- Negative payment amounts
- Missing claim identifiers

Conflicting claim records are preserved in a quarantine dataset instead of being silently discarded.

## Gold Layer Outputs

### 1. gold_claims.csv

Contains transformed healthcare claims data enriched with member and provider information.

Additional financial fields include:
- Claim cost
- Claim paid amount

### 2. provider_summary.csv

Contains provider-level aggregated metrics:
- Total claims
- Total billed amount
- Total paid amount

## Gold Layer Validation Results

Latest successful local transformation:

| Metric | Result |
|---|---:|
| Gold Claims | 49,591 |
| Provider Summaries | 300 |
| Duplicate Claim IDs | 0 |
| Missing Claim IDs | 0 |
| Missing Member IDs | 0 |

These results represent the latest local execution and should be revalidated after any code or source-data changes.

## Azure Storage

The transformed Gold datasets were uploaded to the Azure Storage Account.

Container structure:

```text
bronze/
silver/
gold/
```

Uploaded Gold files:

- `gold_claims.csv`
- `provider_summary.csv`

## Setup and Execution

### 1. Clone the repository

```bash
git clone https://github.com/nethajj5/healthcare-claims-etl-pipeline.git
cd healthcare-claims-etl-pipeline
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Azure credentials

Create a `.env` file in the project root:

```env
AZURE_STORAGE_CONNECTION_STRING=your_connection_string
```

Do not commit `.env` or expose Azure credentials publicly.

### 5. Generate source data

```bash
python data_generator/generate_claims.py
```

### 6. Upload source files to Bronze

```bash
python upload_to_bronze.py
```

### 7. Transform Bronze to Silver

```bash
python bronze_to_silver.py
```

### 8. Transform Silver to Gold

```bash
python transform_to_gold.py
```

### 9. Upload Gold datasets to Azure

```bash
python upload_to_gold.py
```

Note: The generated datasets are stored locally and in Azure. They are not included in this GitHub repository.

## Key Learning Outcomes

- Building a multi-layer ETL pipeline
- Working with healthcare claims datasets
- Performing data quality validation
- Handling duplicate and conflicting records
- Implementing quarantine workflows
- Creating analytical datasets using Pandas
- Integrating Python applications with Azure Storage
- Managing project code using Git and GitHub

## Author

Healthcare Claims ETL Pipeline — Data Engineering Portfolio Project.
