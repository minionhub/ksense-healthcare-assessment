# KSense Healthcare API Assessment

This project implements a patient risk scoring system using the DemoMed Healthcare API. It collects patient data, processes it for risk scoring based on specific criteria, and generates categorized alert lists.

## Features

- Connects to a paginated, intermittently failing healthcare API
- Implements retry logic and data validation
- Scores patients on:
  - Blood Pressure
  - Temperature
  - Age
- Flags:
  - High-risk patients (score ≥ 4)
  - Fever patients (temperature ≥ 99.6°F)
  - Patients with data quality issues

## Technologies

- Python 3
- `requests` for API interaction

## How to Run

```bash
pip install requests
python main.py
