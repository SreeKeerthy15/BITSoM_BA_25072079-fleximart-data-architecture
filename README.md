# FlexiMart Data Architecture Project

**Student Name:** N.Sreekeerthy
**Student ID:** BITSoM_BA_25072079  
**Email:** sreekeerthyn@gmail.com  
**Date:** 02/01/2026

---

## Project Overview

This project implements a complete data architecture solution for FlexiMart, an e-commerce company. It includes an ETL pipeline for cleaning and loading raw data into a relational database, NoSQL analysis using MongoDB for flexible product catalogs, and a data warehouse with a star schema to support analytical and OLAP queries.

---

## Repository Structure

├── data/
│ ├── customers_raw.csv
│ ├── products_raw.csv
│ └── sales_raw.csv
│
├── part1-database-etl/
│ ├── etl_pipeline.py
│ ├── schema_documentation.md
│ ├── business_queries.sql
│ └── data_quality_report.txt
│
├── part2-nosql/
│ ├── nosql_analysis.md
│ ├── mongodb_operations.js
│ └── products_catalog.json
│
├── part3-datawarehouse/
│ ├── star_schema_design.md
│ ├── warehouse_schema.sql
│ ├── warehouse_data.sql
│ └── analytics_queries.sql
│
└── README.md

---

## Technologies Used

- **Python 3.x** (pandas, mysql-connector-python)
- **MySQL 8.0**
- **MongoDB 6.0**
- **SQL & MongoDB Aggregation Framework**

---

## Setup Instructions

### Database Setup (MySQL)

```bash
# Create databases
CREATE DATABASE fleximart;
CREATE DATABASE fleximart_dw;

# Run Part 1 - ETL Pipeline
python part1-database-etl/etl_pipeline.py

# Run Business Queries
mysql -u root -p fleximart < part1-database-etl/business_queries.sql

# Run Data Warehouse Scripts
mysql -u root -p fleximart_dw < part3-datawarehouse/warehouse_schema.sql
mysql -u root -p fleximart_dw < part3-datawarehouse/warehouse_data.sql
mysql -u root -p fleximart_dw < part3-datawarehouse/analytics_queries.sql

###MongoDB Setup
mongoimport --db fleximart --collection products --file part2-nosql/products_catalog.json --jsonArray
mongosh < part2-nosql/mongodb_operations.js

### Key Learnings
Designed and implemented an end-to-end ETL pipeline with data cleaning and validation.
Gained hands-on experience with relational, NoSQL, and data warehouse architectures.
Learned dimensional modeling, star schema design, and OLAP analytics using SQL.

### Challenges Faced
Handling inconsistent and missing data in raw CSV files, which was resolved using pandas-based cleaning strategies.
Managing foreign key dependencies in the data warehouse, resolved by careful sequencing of dimension and fact table inserts.

