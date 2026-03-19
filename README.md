# Network Threat Intelligence Dashboard (CIC-IDS2017)

## Project Overview
This project involves building an automated ETL pipeline and a Power BI dashboard to analyze network traffic patterns using the **CIC-IDS2017** dataset. It identifies malicious activities like DDoS, Botnets, and Brute Force attacks.

## Tech Stack
* **Language:** Python (Pandas, OS)
* **Visualization:** Power BI (Star Schema, DAX)
* **Dataset:** CIC-IDS2017 (Network Traffic)

## Features
- **Automated Data Cleaning:** A Python script to merge multi-day CSVs and handle 'Infinity' values.
- **Star Schema Model:** Optimized data architecture for high-performance reporting.
- **Risk Scoring:** Custom DAX measures to calculate real-time threat rates.

## How to Run
1. Clone the repo.
2. Place raw CIC-IDS2017 CSVs in `data/raw/`.
3. Run `python scripts/clean_data.py`.
4. Open `reports/network_dashboard.pbix` in Power BI.