# Ethiopia Financial Inclusion Forecasting

10 Academy KAIM Week 11 Challenge. This project builds a forecasting system that tracks
Ethiopia's progress on financial inclusion, using the World Bank's Global Findex definitions
of Access (Account Ownership) and Usage (Digital Payment Adoption).

All five tasks are complete: data exploration and enrichment, EDA, event impact modeling,
forecasting, and a dashboard.

## Project structure

```
ethiopia-fi-forecast/
├── data/
│   ├── raw/                  starter dataset, reference codes, enrichment guide
│   └── processed/            enriched dataset, association matrix, refined impact
│                              estimates, and forecast tables (outputs of the notebooks)
├── notebooks/
│   ├── task1_data_exploration_enrichment.ipynb
│   ├── task2_eda.ipynb
│   ├── task3_event_impact_modeling.ipynb
│   └── task4_forecasting.ipynb
├── src/
│   ├── config.py             paths, valid categorical values, indicator codes
│   ├── data_loader.py        loads the raw Excel files
│   ├── validation.py         schema and data quality checks
│   ├── enrichment.py         functions to add new observations/events/impact_links
│   ├── eda.py                summary tables and calculations for Task 2
│   ├── visualization.py      matplotlib plotting functions for Tasks 2-3
│   ├── event_model.py        association matrix and impact scoring for Task 3
│   └── forecasting.py        trend and scenario forecasting for Task 4
├── dashboard/
│   └── app.py                Streamlit dashboard for Task 5
├── tests/                    unit tests for the src modules
├── reports/
│   ├── figures/               charts saved from the notebooks
│   ├── data_enrichment_log.md documents every record added in Task 1
│   ├── interim_report.md
│   └── final_report.md
├── requirements.txt
└── .github/workflows/unittests.yml
```

## How to run this

1. Create a virtual environment and install dependencies:
   ```
   pip install -r requirements.txt
   ```
2. Run the notebooks in order: task1 -> task2 -> task3 -> task4. Each one saves outputs to
   `data/processed/` that the next notebook reads back in.
3. Run the dashboard:
   ```
   streamlit run dashboard/app.py
   ```
4. Run the tests:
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
  and added 2 new observations plus 2 new impact_links (see `reports/data_enrichment_log.md`).
- **Task 2**: explored coverage, confidence, and gaps in the data; analyzed Access and Usage
  trends, gender gap, event overlay, and correlations; documented 6 key insights.
- **Task 3**: built the event-indicator association matrix, validated two impact_link
  estimates against real Ethiopian data (one held up well, one didn't), and produced a
  refined set of impact estimates for use in forecasting.
- **Task 4**: forecast Account Ownership (Access) and Digital Payment Adoption (Usage) for
  2025-2027 using a logit-scale trend, a prediction interval, an event-augmented model, and
  optimistic/base/pessimistic scenarios.
- **Task 5**: built a 4-page Streamlit dashboard (Overview, Trends, Forecasts, Inclusion
  Projections) with interactive charts, a date range selector, a model selector, a scenario
  selector, and a data download button.

## Note on the interim report

The interim report's roadmap section mentioned a "60% NFIS-II target" for Account Ownership.
The actual target in the dataset is **70% by end of 2025** (`REC_0031`). The dashboard and
final report use the correct figure - worth updating the interim report if you're resubmitting
it anywhere.

