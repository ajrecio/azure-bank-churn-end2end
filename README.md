# Azure Bank Churn – End-to-End Data Platform

End-to-end Azure data project focused on analyzing and prioritizing customer churn in the banking sector.

The goal is not a standalone model or a single dashboard, but the design of a reproducible, auditable and business-aligned data platform, with a clear separation between data engineering, analytics and machine learning.

---

## 🧠 Business Problem

In banking, customer churn leads to:
- direct revenue loss,
- increased customer acquisition costs,
- inefficient allocation of commercial resources.

This project answers key questions:
- Which segments concentrate the highest churn?
- Where is the highest balance being lost?
- How can segments and customers be prioritized by risk and economic impact?

---

## 🏗️ Architecture Overview

A hybrid and realistic architecture, designed to avoid data leakage, artificial dependencies and rework.

### Pipeline A – Data Science & ML (Local, Dockerized)
- Executed in a **Docker-based environment**
- Data processing with **Apache Spark**
- Dataset preparation for modeling
- Model training and validation for churn classification
- Generation of churn probabilities (scoring artifacts)

### Pipeline B – Big Data Platform (Azure)
- Azure Data Lake Gen2 (RAW / CURATED / ANALYTICS layers)
- Azure Data Factory (orchestration)
- Azure SQL Database (Data Warehouse)
- Power BI (analytics and reporting)

Machine Learning is not trained in the cloud: only the final scoring artifacts can be integrated into the Azure platform when needed.  
This avoids leakage, unrealistic pipelines and unnecessary coupling between ML and ETL.

---

## 🧱 Data Engineering (Core of the Project)

This project does not rely on fragile approaches such as TRUNCATE + LOAD.

Instead, it implements production-grade patterns:

- Incremental and idempotent ingestion
- File-level ingestion registry
- Pipeline-level watermarks
- Stored Procedures for critical logic
- Clear separation of responsibilities:
  - Azure Data Factory orchestrates
  - SQL executes business and data logic

### Data Layers
- RAW: versioned original data
- STAGING: landed data with full traceability
- CURATED: cleaned and incrementally deduplicated data
- DW: star schema data warehouse
- KPI layer: business metrics computed in SQL

---

## ⭐ Data Model

A star schema with a closed grain is implemented:

- fact_customer_churn_snapshot
  - 1 row per customer
- Dimensions:
  - geography
  - activity
  - number of products
  - customer
  - etc.

The model is designed for efficient queries, consistent KPIs, and Power BI usage without embedding business logic in DAX.

---

## 📊 KPIs & Analytics

Key indicators include:
- Global churn rate
- Churn by geography, age, activity and number of products
- Balance at risk (proxy metric)
- Driver Matrix to prioritize segments by churn rate, economic impact and segment size

All KPIs are computed in SQL, not in Power BI.

---

## 🗂️ Dataset

The raw dataset used in this project comes from Kaggle (Bank Customer Churn Dataset).

Raw data is not included in this repository due to licensing considerations and data engineering best practices.

In production, raw data is ingested and stored in Azure Data Lake Gen2 (RAW layer) as part of the ingestion pipeline.  
This repository focuses on infrastructure, SQL logic and analytics artifacts.

---

## 🧰 Tech Stack

- Azure Data Lake Storage Gen2
- Azure Data Factory
- Azure SQL Database
- Power BI
- SQL (Stored Procedures)
- Docker + Apache Spark (Pipeline A)
- Python (ML pipeline)

---

## 📁 Repository Structure

- arm_template/ -> ARM templates de Azure Data Factory
- sql/ -> Esquemas, tablas y stored procedures
- powerbi/ -> Dashboard Power BI (.pbix)


---

## 🎯 What This Project Demonstrates

- End-to-end data architecture design
- Robust and reproducible pipelines
- Clear separation between ETL, analytics and ML
- Business-oriented thinking, not just technical metrics

---

## 👥 Contributors

See [CONTRIBUTORS.md](CONTRIBUTORS.md) for detailed roles and responsibilities.
