# GitHub Data Warehouse (ETL / ELT Example)

This project demonstrates a **modern data engineering pipeline** that extracts data from the GitHub API, loads it into a PostgreSQL data warehouse, and transforms it using **dbt** to produce analytics-ready tables.

The project is designed as a **learning example of an ELT architecture** commonly used in real-world analytics platforms.

---

# Architecture

The pipeline follows a standard **ELT workflow**:

```
GitHub API
     ↓
Python Extractor
     ↓
Raw Tables (PostgreSQL)
     ↓
dbt Staging Models
     ↓
dbt Mart / Analytics Models
```

Data layers:

| Layer   | Description                                |
| ------- | ------------------------------------------ |
| Raw     | Raw data ingested directly from GitHub API |
| Staging | Cleaned and standardized data              |
| Marts   | Analytics-ready tables for reporting       |

---

# Project Structure

```
github-data-warehouse
│
├ extractor
│   Python scripts for extracting data from GitHub API
│
├ warehouse
│   SQL definitions for raw database tables
│
├ github_data_warehouse
│   dbt project
│   └ models
│        ├ staging
│        └ marts
│
├ README.md
```

---

# Data Models

### Raw tables

```
raw_repositories
raw_commits
raw_pull_requests
```

These tables store unprocessed GitHub data.

---

### Staging models

```
stg_repositories
```

Staging models clean and standardize raw data.

---

### Analytics models

```
dim_repositories
repo_metrics
```

These tables provide aggregated analytics data.

Example metrics:

* repository count by language
* total stars by language

---

# Requirements

* Python 3.10+
* PostgreSQL
* dbt
* GitHub API access

Python dependencies:

```
pip install -r requirements.txt
```

dbt adapter:

```
pip install dbt-postgres
```

---

# Setup

## 1. Start PostgreSQL

Ensure PostgreSQL is running locally.

Example database:

```
database: github_dw
```

---

## 2. Create raw tables

Run:

```
psql github_dw < warehouse/schema.sql
```

This creates raw ingestion tables.

---

## 3. Configure dbt

Navigate to the dbt project:

```
cd github_data_warehouse
```

Verify connection:

```
dbt debug
```

---

# Running the Pipeline

## Step 1 — Extract data from GitHub

Run the extractor:

```
python extractor/load_repos.py
```

This loads repository data into:

```
public.raw_repositories
```

---

## Step 2 — Run dbt transformations

Inside the dbt project folder:

```
dbt run
```

This creates:

```
analytics_staging.stg_repositories
analytics_analytics.dim_repositories
analytics_analytics.repo_metrics
```

---

# Example Query

```
SELECT *
FROM analytics_analytics.repo_metrics;
```

Example output:

```
language   repo_count   total_stars
Python     120          54000
Java       80           22000
Go         40           10000
```

---

# Optional: Run dbt tests

```
dbt test
```

This validates data quality rules defined in `schema.yml`.

---

# Future Improvements

Possible extensions to this project:

* Incremental loading for GitHub commits
* Pull request analytics
* Contributor activity metrics
* Workflow orchestration (Airflow / Prefect)
* Data visualization dashboards
* Containerized environment (Docker)

---

# Learning Goals

This project demonstrates:

* Building a **data ingestion pipeline**
* Designing a **data warehouse schema**
* Implementing **ELT transformations with dbt**
* Structuring data into **raw, staging, and analytics layers**
* Creating a reproducible analytics workflow

---

# License

MIT License
