# Forecasting Financial Inclusion in Ethiopia

10 Academy KAIM Week 11 Challenge - Final Report

## Executive summary

Ethiopia's digital financial sector is moving fast: Telebirr has over 54 million users,
M-Pesa passed 10 million users within two years of launch, and P2P transfers have overtaken
ATM withdrawals for the first time. Despite this, the 2024 Global Findex survey found only
49% of Ethiopian adults have a financial account, just 3 percentage points higher than in
2021. This project builds a forecasting system to help a consortium of stakeholders
(development finance institutions, mobile money operators, and the National Bank of Ethiopia)
understand why that gap exists and where it's headed.

The short version of what we found: Usage is growing fast, Access is not, and most of the
mobile money growth of the last few years looks like it came from people who already had a
bank account rather than newly included ones. Our base-case forecast has Account Ownership
reaching about 52% by 2027, well short of the 70% NFIS-II target, while Digital Payment
Adoption grows faster, from 35% to roughly 47%.

## Data and methodology

The starter dataset uses a unified schema: every row is an `observation`, `event`, `target`,
or `impact_link`. Events are never pre-assigned to a pillar (Access/Usage/etc.) since a single
event, like Telebirr's launch, can affect several outcomes at once. Their actual effects are
captured separately through `impact_link` records, which connect an event to the specific
indicator it's expected to move.

We validated the starter dataset (43 records, 14 impact_links) and found it clean: no missing
columns, no duplicate IDs, no invalid categorical values. We added two new observations,
Digital Payment Adoption (35%, 2024) and Wage Account Usage (15%, 2024), both quoted in the
challenge brief but missing as actual rows in the starter data, plus two new impact_links
connecting Telebirr and Fayda Digital ID to those new indicators.

For forecasting, we followed a limited-data approach: fit a trend on the logit scale (keeps
percentage forecasts between 0 and 100), use a statistical prediction interval where the data
supports it, and build optimistic/base/pessimistic scenarios everywhere else.

## Key insights from exploratory analysis

**Account ownership growth is slowing down.** It nearly doubled from 2014 to 2021 (22% to
46%) but only grew 3 percentage points from 2021 to 2024, despite Telebirr and M-Pesa both
launching in that window.

**Mobile money growth didn't translate one-to-one into new account holders.** Mobile Money
Account Rate doubled (4.7% to 9.45%) over the same period Account Ownership barely moved.
Mobile-money-only users are rare in Ethiopia (about 0.5%), so most of that growth likely came
from people who already had a bank account.

**There's a real gap between registered and active mobile money users.** Only about 66% of
registered accounts were active in the last 90 days. Registration counts alone overstate real
usage.

**The gender gap in account ownership is large and closing slowly.** 20 percentage points in
2021, 18 points in 2024.

**P2P transfers now exceed ATM withdrawals, and usage is growing fast.** P2P transaction
volume grew 158% in a single year, a very different story from the slowing Access trend.

**Data gaps limit the analysis.** No urban/rural breakdown exists anywhere in the dataset,
most indicators have only 1-3 data points, and both new Usage indicators added in Task 1
have just one year of data each.

## Event impact model methodology and results

We built an event-indicator association matrix using the `impact_link` records: events as
rows, indicators as columns, with a signed score based on direction and magnitude. Telebirr's
launch touches the most indicators (5), consistent with the schema's premise that one event
can affect several outcomes.

We tested two of the model's estimates against real Ethiopian data:

- **Telebirr -> Account Ownership**: estimated +15pp, actual +3pp. A big miss. The estimate
  was borrowed from Kenya's comparable-country experience, but likely didn't account for how
  many Telebirr users in Ethiopia were already banked.
- **M-Pesa -> Mobile Money Account Rate**: estimated +5pp, actual +4.75pp. A close match. This
  indicator is narrower and more directly comparable across countries than overall account
  ownership.

Based on the Telebirr mismatch, we applied a 0.25 shrinkage factor to other untested
literature/comparable-country estimates (empirical, Ethiopia-measured estimates were left
unshrunk), producing a refined set of impact estimates used in the forecast.

## Forecasts for Access and Usage

**Account Ownership**: fitting one trend across all 4 historical points would suggest 55-61%
by 2025-2027, but that's pulled up by the faster 2014-2021 growth phase. Using only the
2021-2024 pace as the base case, the forecast reaches about 52% by 2027 (range: 50% pessimistic
to 54% with the Fayda Digital ID effect added once its 24-month lag matures around 2026).

**Digital Payment Adoption**: with only one historical data point (35%, 2024), we anchored a
scenario forecast on it rather than fitting a trend, using pp/year growth assumptions informed
by faster-growing related indicators (P2P transactions, mobile money activity). Base case
reaches about 47% by 2027, with a wide optimistic-to-pessimistic range (39-56%) reflecting how
little data supports this one.

Both forecasts fall short of the NFIS-II target of 70% Account Ownership by end of 2025.

## Dashboard description

The Streamlit dashboard (`dashboard/app.py`) has four pages:

- **Overview**: key metrics (Account Ownership, Digital Payment Adoption, Mobile Money Active
  Rate, P2P growth), dataset composition, and growth rate highlights.
- **Trends**: an indicator multi-select, a date range slider, and an event timeline.
- **Forecasts**: a model selector (recency-weighted vs. naive full-history trend) for Access,
  and the Usage scenario chart.
- **Inclusion Projections**: a scenario selector showing progress toward the NFIS-II target,
  plus written answers to the consortium's three key questions.

All charts are interactive (Plotly), and the Trends page includes a CSV download button.

## Limitations and future work

- Most indicators have too few data points to support a real trend line; several forecasts
  here (especially Digital Payment Adoption) rest on a single historical value.
- No urban/rural breakdown exists in the dataset, only national and gender-level splits.
- Only two impact_link estimates could be validated against real Ethiopian data; the 0.25
  shrinkage factor applied to the rest is a simplification, not something tested individually
  for each link.
- The next Global Findex survey (likely 2027) will be the real test of these forecasts -
  particularly whether the 2021-2024 Access slowdown was temporary or a new normal.
- Future work: bring in the External Drivers approach more rigorously (for example, using 4G
  coverage growth as a leading indicator for Access), and re-validate the shrinkage factor as
  more Ethiopian pre/post event data becomes available.
