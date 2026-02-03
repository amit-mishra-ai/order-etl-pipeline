# Order ETL Pipeline (Python)

This project demonstrates a simple end-to-end ETL pipeline built using Python,
following real-world data engineering practices.

## Problem Statement
Raw order data contains:
- Invalid amounts
- Missing values
- Cancelled orders

The goal is to clean and transform the data into an analytics-ready format.

## Pipeline Steps
1. Extract raw order data from a CSV file
2. Validate and clean records
3. Apply business rules
4. Write clean data to a new CSV
5. Log pipeline execution details

## Tech Stack
- Python
- csv module
- logging
- modular code structure

## How to Run
```bash
python main.py
