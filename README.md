# Ethiopia Financial Inclusion Forecasting

10 Academy KAIM Week 11 Challenge. This project builds a forecasting system that tracks
Ethiopia's progress on financial inclusion, using the World Bank's Global Findex definitions
of Access (Account Ownership) and Usage (Digital Payment Adoption).

This README covers what's done so far: Task 1 (Data Exploration and Enrichment) and
Task 2 (Exploratory Data Analysis), for the interim submission.

## Project structure

```
ethiopia-fi-forecast/
├── data/
│   ├── raw/                  starter dataset, reference codes, enrichment guide
│   └── processed/            enriched dataset produced by Task 1
├── notebooks/
│   ├── task1_data_exploration_enrichment.ipynb
│   └── task2_eda.ipynb
├── src/
│   ├── config.py             paths, valid categorical values, indicator codes
│   ├── data_loader.py        loads the raw Excel files
│   ├── validation.py         schema and data quality checks
│   ├── enrichment.py         functions to add new observations/events/impact_links
│   ├── eda.py                summary tables and calculations for Task 2
│   └── visualization.py      plotting functions for Task 2
├── tests/                    unit tests for the src modules
├── reports/
│   ├── figures/               charts saved from the Task 2 notebook
│   ├── data_enrichment_log.md documents every record added in Task 1
│   └── interim_report.md
├── requirements.txt
└── .github/workflows/unittests.yml
```

## How to run this

1. Create a virtual environment and install dependencies:
   ```
   pip install -r requirements.txt
   ```
2. Run the notebooks in order: `task1_data_exploration_enrichment.ipynb` first (it produces
   the enriched dataset in `data/processed/`), then `task2_eda.ipynb`.
3. Run the tests:
   ```
   pytest tests/ -v
   ```

## Data

The starter dataset (`data/raw/ethiopia_fi_unified_data.xlsx`) uses a unified schema where
every row is an `observation`, `event`, `target`, or `impact_link`. See
`data/raw/README.md` for the full schema explanation. The short version: events are never
pre-assigned to a pillar (Access/Usage/etc.) - their effect on a specific indicator is only
captured through `impact_link` rows. This keeps event data unbiased.

## What's done

- **Task 1**: loaded and validated the starter dataset, reviewed the schema and impact_links,
  and added 2 new observations plus 2 new impact_links (see `reports/data_enrichment_log.md`
  for details and sources).
- **Task 2**: explored coverage, confidence, and gaps in the data; analyzed the Access and
  Usage trends; looked at the gender gap; overlaid events on indicator trends; ran a
  correlation check; and documented 6 key insights (see the Task 2 notebook and
  `reports/interim_report.md`).

## What's next

Task 3 (event impact modeling), Task 4 (forecasting), and Task 5 (dashboard) build on this
foundation using the same `src` modules.
