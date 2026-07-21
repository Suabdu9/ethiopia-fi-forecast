# 🇪🇹 Forecasting Financial Inclusion in Ethiopia


## Project Overview

This project develops a forecasting system for Ethiopia's digital financial transformation.

Selam Analytics was engaged by a consortium of:

- Development Finance Institutions (DFIs)
- Mobile Network Operators (MNOs)
- National Bank of Ethiopia (NBE)

to understand the drivers of financial inclusion and forecast future Access and Usage outcomes.

The project answers:

1. What factors drive financial inclusion?
2. How do policies, products and infrastructure affect adoption?
3. What is the expected trajectory for 2025-2027?


---

# Objectives

The system focuses on:

## Access

Account Ownership Rate:

Percentage of adults owning a financial account.

## Usage

Digital payment adoption:

Percentage of adults making or receiving digital payments.


---

# Project Structure

ethiopia-fi-forecast/

├── .github/workflows/

│   └── unittests.yml

├── data/

│   ├── raw/                      # Starter dataset

│   │   ├── ethiopia_fi_unified_data.csv

│   │   └── reference_codes.csv

│   └── processed/                # Analysis-ready data

├── notebooks/

│   └── README.md

├── src/

│   ├── __init__.py

├── dashboard/

│   └── app.py

├── tests/

│   └── __init__.py

├── models/

├── reports/

│   └── figures/

├── requirements.txt

├── README.md

└── .gitignore



---

# Dataset

The dataset combines:

## Observations

Historical measurements from:

- Global Findex
- National Bank of Ethiopia
- Mobile operators
- Infrastructure sources


## Events

Examples:

- Telebirr launch
- Safaricom Ethiopia entry
- M-Pesa launch
- Fayda Digital ID rollout
- EthSwitch developments


## Impact Links

Modeled relationships between events and financial inclusion indicators.


---

# Data Enrichment

Additional records added:

## Observations

Added:

- Digital ID adoption
- Mobile money growth
- Infrastructure indicators
- Gender gap indicators


## Events

Added:

- Mobile money launches
- Regulatory milestones
- Digital identity expansion


## Impact Relationships

Added:

- Event-indicator relationships
- Expected direction
- Magnitude
- Lag assumptions


---

# Analysis Tasks


## Task 1

Data exploration and enrichment.


## Task 2

Exploratory data analysis:

- Indicator trends
- Data quality assessment
- Infrastructure analysis
- Event timeline


## Task 3

Event impact modeling:

- Association matrix
- Event effects
- Lag assumptions


## Task 4

Forecasting:

Methods:

- Trend continuation
- Event-adjusted forecasts
- Scenario analysis


Forecast scenarios:

- Baseline
- Optimistic
- Pessimistic


---

# Dashboard


The Streamlit dashboard provides:


## Overview

- Key metrics
- Growth highlights
- P2P/ATM crossover


## Trends

Interactive time-series exploration.


## Event Impacts

Visualization of events and expected effects.


## Forecasts

- Confidence intervals
- Scenario selection
- Data download


## Inclusion Projection

Progress toward 60% financial inclusion target.


---

# Running Locally


## Clone repository

```bash
git clone <repository-url>

cd ethiopia-fi-forecast

## Create Environment

Create a virtual environment:

```bash
python -m venv venv
```

Activate the environment:

### Windows

```bash
venv\Scripts\activate
```

### Linux / macOS

```bash
source venv/bin/activate
```

Install project dependencies:

```bash
pip install -r requirements.txt
```


---

## Run Dashboard

Start the Streamlit dashboard:

```bash
streamlit run app/dashboard.py
```

The dashboard will be available at:

```
http://localhost:8501
```


---

# Forecast Limitations

The forecasting model has several limitations:

- Only five Global Findex observations are available, resulting in limited historical data for long-term trend estimation.
- Mobile money registrations may not directly represent active usage or meaningful financial engagement.
- Future policy interventions, regulatory changes, and market developments introduce uncertainty.
- Gender and regional access gaps may influence adoption speed and overall financial inclusion progress.

Therefore, forecasts should be interpreted as **scenario-based decision support estimates rather than exact predictions**.


---

# Future Improvements

Potential future improvements include:

- Machine learning forecasting models using additional socioeconomic and infrastructure variables.
- Regional-level financial inclusion forecasting across Ethiopian regions.
- More granular gender and demographic analysis.
- Integration of real-time mobile operator and payment ecosystem data.
- Production deployment with automated data pipelines and monitoring.


---

# Contributors

**Sumeya Abdulsemed**