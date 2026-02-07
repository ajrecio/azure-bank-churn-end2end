# Azure Bank Churn – End-to-End Data Platform

End-to-end **Azure data project** focused on analyzing and prioritizing customer churn in the banking sector.

The goal is not a standalone model or a single dashboard, but the design of a **reproducible, auditable and business-aligned data platform**, with a clear separation between **data engineering, analytics and machine learning**.

---

## 🧠 Business Problem

In banking, customer churn leads to:
- direct revenue loss,
- increased customer acquisition costs,
- inefficient allocation of commercial resources.

This project addresses key business questions:
- Which segments concentrate the highest churn?
- Where is the highest balance being lost?
- How can segments and customers be prioritized by **risk and economic impact**?

---

## 🏗️ Architecture Overview

A **hybrid and realistic architecture**, designed to avoid data leakage, artificial dependencies and rework.

### Pipeline A – Data Science & ML (Local)
- Dataset preparation for modeling
- Training and validation of churn models
- Generation of churn probabilities
- Export of artifacts (model and scoring results)

### Pipeline B – Big Data Platform (Azure)
- Azure Data Lake Gen2 (RAW / CURATED / ANALYTICS layers)
- Azure Data Factory (orchestration)
- Azure SQL Database (Data Warehouse)
- Power BI (analytics and reporting)

Machine Learning **is not trained in the cloud**: only the final scoring results are integrated.  
This avoids leakage, unrealistic pipelines and unnecessary coupling between ML and ETL.

---

## 🧱 Data Engineering (Core of the Project)

This project **does not rely on fragile approaches** such as `TRUNCATE + LOAD`.

Instead, it implements production-grade patterns:

- **Incremental and idempotent ingestion**
- File-level ingestion registry
- Pipeline-level watermarks
- Stored Procedures for critical logic
- Clear separation of responsibilities:
  - Azure Data Factory orchestrates
  - SQL executes business and data logic

### Data Layers
- **RAW**: versioned original data
- **STAGING**: landed data with full traceability
- **CURATED**: cleaned and incrementally deduplicated data
- **DW**: star schema data warehouse
- **KPI layer**: business metrics computed in SQL

---

## ⭐ Data Model

A **star schema** with a closed grain is implemented:

- **fact_customer_churn_snapshot**
  - 1 row per customer
- Dimensions:
  - geography
  - activity
  - number of products
  - customer
  - etc.

The model is designed for:
- efficient queries,
- consistent KPIs,
- Power BI usage without embedding business logic in DAX.

---

## 📊 KPIs & Analytics

Key indicators include:

- Global churn rate
- Churn by country, age, activity and number of products
- Balance at risk (proxy metric)
- **Driver Matrix** to prioritize segments by:
  - churn rate
  - economic impact
  - segment size

All KPIs are computed **in SQL**, not in Power BI.

---

## 🗂️ Dataset

The raw dataset used in this project comes from **Kaggle**:

- Source: Bank Customer Churn Dataset
- Format: CSV
- Size: ~10,000 rows
- Domain: Retail banking customers

Raw data is **not included in this repository** due to licensing considerations and data engineering best practices.

In a real production scenario, raw data is ingested and stored in **Azure Data Lake Gen2 (RAW layer)** as part of the ingestion pipeline.  
This repository focuses on **infrastructure, data modeling, SQL logic and analytics artifacts**, not on raw data storage.

(Optional) A small synthetic or sample dataset can be used locally to understand the schema without redistributing the original data.

---

## 🧰 Tech Stack

- Azure Data Lake Storage Gen2
- Azure Data Factory
- Azure SQL Database
- Power BI
- SQL (Stored Procedures)
- Python (Pipeline A – Machine Learning)

---

## 📁 Repository Structure

- arm_template/ -> ARM templates de Azure Data Factory
- sql/ -> Esquemas, tablas y stored procedures
- powerbi/ -> Dashboard Power BI (.pbix)

---

## 🎯 What This Project Demonstrates

- End-to-end data architecture design
- Robust and reproducible data pipelines
- Clear separation between ETL, analytics and ML
- Strong business-oriented data thinking

This project is designed as a **professional portfolio piece**, not as a standalone academic exercise.

---

## 👥 Contributors

- Antonio Jiménez – Data Engineering & Architecture  
- Other contributors (see CONTRIBUTORS.md)


