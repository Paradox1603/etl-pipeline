# ETL Pipeline (Python)

## Overview
This project implements a simple ETL pipeline:
- Extract: Read CSV data
- Transform: Clean and validate records
- Load: Save filtered results

## Features
- Streaming using generators (memory efficient)
- Context managers for safe file handling
- Logging (console + file)
- Type hints and TypedDict schema

## Architecture
read → clean → filter → save

## Logging
- Console + file logging
- Tracks invalid records and metrics

## Data Validation
- Missing values
- Type checks
- Business rules

## How to run
python main_script.py

## Sample Input
(input.csv)

## Output
(output.csv)