# Interim Report: Ethiopia Financial Inclusion Forecasting

10 Academy KAIM Week 11 Challenge - Task 1 and Task 2

## What this covers

This report summarizes the work done for the interim submission: exploring and enriching
the starter dataset (Task 1), and running an exploratory analysis on it (Task 2). The full
code and outputs are in `notebooks/task1_data_exploration_enrichment.ipynb` and
`notebooks/task2_eda.ipynb`.

## Data enrichment summary

The starter dataset came with 43 records in the main sheet (30 observations, 10 events, 3
targets) and 14 impact_link records. Everything checked out clean during validation: no
missing required columns, no duplicate IDs, and no invalid categorical values.

Going back through the challenge brief itself, two Findex 2024 figures are quoted directly in
the "Usage (Digital Payments)" section but weren't included as rows in the starter dataset:

- Made or received a digital payment: ~35%
- Used account to receive wages: ~15%

The first one matters a lot, since it's actually the closest match to the brief's own
definition of Usage ("Digital Payment Adoption Rate"). Without it, there wasn't a clean Usage
indicator that lines up with what we're actually supposed to forecast. Both were added as new
observations (`USG_DIGITAL_PAYMENT`, `USG_WAGE_ACCOUNT`), sourced from Global Findex 2024,
marked medium confidence since they're approximate figures rather than exact numbers.

Two new impact_links were also added:

- Telebirr's launch (EVT_0001) linked to `USG_DIGITAL_PAYMENT`, since Telebirr is Ethiopia's
  largest digital payment rail. No Ethiopian pre/post data exists to measure this directly,
  so it's marked as theoretical evidence, not empirical.
- Fayda Digital ID's rollout (EVT_0004) linked to `USG_WAGE_ACCOUNT`, using India's Aadhaar
  rollout as comparable-country evidence, the same pattern already used elsewhere in the
  dataset (IMP_0008).

Full details and sources are in `reports/data_enrichment_log.md`.

## Key insights from the EDA

**1. Account ownership growth is slowing down.** It nearly doubled from 2014 to 2021 (22% to
46%) but only grew 3 percentage points from 2021 to 2024, even though Telebirr and M-Pesa both
launched in that window. See `reports/figures/access_trend.png`.

**2. Mobile money growth didn't translate one-to-one into new account holders.** Mobile Money
Account Rate doubled (4.7% to 9.45%) over the same period Account Ownership barely moved. The
Market Nuances guide notes that mobile-money-only users are rare in Ethiopia (~0.5%), which
suggests most mobile money growth came from people who already had a bank account, not new
entrants to the financial system.

**3. There's a real gap between registered and active mobile money users.** Only about 66% of
registered mobile money accounts were active in the last 90 days. M-Pesa specifically had 10.8
million registered users but only 7.1 million active ones. Registration numbers alone
overstate how many people are actually using these services.

**4. The gender gap in account ownership is large and closing slowly.** 20 percentage points in
2021, 18 points in 2024 (see `reports/figures/gender_gap_2021.png`). At that pace it will take
a long time to close without a more targeted effort.

**5. P2P transfers now exceed ATM withdrawals, and usage is growing fast.** P2P transaction
volume grew 158% in a single year (2024 to 2025). This tells a different story than the Access
numbers, growth here is fast even while Access growth has slowed down, which is a good
reminder that Access and Usage need to be tracked separately (a point the Global Findex
framework makes directly).

**6. Data gaps limit how far we can take this analysis.** There's no urban/rural breakdown
anywhere in the dataset, only national and gender-level splits. Most indicators only have 1-3
data points total, and the two indicators added in Task 1 only have a single year each.
Correlation results should be read as exploratory, not conclusive, given how few overlapping
years most indicator pairs actually have.

## Preliminary observations on event-indicator relationships

Looking at the event timeline against the indicator trends (`reports/figures/event_timeline.png`):

- Telebirr's launch (May 2021) clearly drove Usage indicators (its own registered users, P2P
  transaction count) but the Access-level impact is harder to see given the flattening
  Account Ownership trend.
- M-Pesa's launch (Aug 2023) lines up with the Mobile Money Account Rate roughly doubling by
  2024, though Telebirr's continued growth over the same period makes it hard to separate out
  how much of that growth belongs to each product using Access-level data alone. This is
  exactly the kind of question the impact_link records and Task 3's event modeling are meant
  to help untangle.
- 4G coverage nearly doubled in two years (37.5% to 70.8%). Since this is a leading indicator,
  it's worth watching whether the next Findex survey shows a bigger Access or Usage jump as a
  result.

## Data limitations

- Sparse coverage across most indicators (1-3 points), aside from Account Ownership Rate
  (6 points, 2014-2024).
- No urban/rural disaggregation in the dataset at all.
- The two Usage indicators added in Task 1 only have a single year of data, which will limit
  how confidently they can be forecast in Task 4.
- Some impact_link estimates rely on comparable-country evidence (Kenya, India, Rwanda,
  Tanzania) rather than direct Ethiopian data, since Ethiopia doesn't have enough history yet
  to measure some of these effects empirically.
