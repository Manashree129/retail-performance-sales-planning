# Business requirements — regional performance and sales planning

## Objective
Enable a proposed retail management team to review performance by region and state, distinguish sales from profit, identify exceptions and evaluate whether short-term forecast evidence is useful for planning. The project is a historical portfolio case study. Stakeholder roles and reporting routines are proposed.

## Stakeholders
| Proposed stakeholder | Business need | Role |
|---|---|---|
| Regional sales manager | Identify high-sales but loss-making locations | Review exceptions and explain context |
| Finance manager | Accurate sales, profit and margin | Confirm metric definitions and cost information |
| Planning analyst | Historical sales and forecast error | Evaluate demand expectations without overstating precision |
| Business analyst | Requirements, usability and data checks | Align reporting, decisions and acceptance tests |

**In scope:** sales/profit at location, product and month level; drill-through requirements; KPI definitions and correction specification; forecast holdout test; proposed review workflow.  
**Out of scope:** actual pricing changes, inventory orders, staff scheduling, customer returns rates without confirmed semantics, or claims of savings/improved performance.

## Functional and business requirements
| ID | Priority | Requirement and acceptance criterion | Status/evidence |
|---|---|---|---|
| RP-01 | Must | Provide total sales, total profit, distinct orders and weighted profit margin, reconciled to source. | Validated independent CSV/control; Desktop change pending |
| RP-02 | Must | Compare total profit and sales by state/region; flag location when total profit < 0. | state_performance.csv, region_performance.csv |
| RP-03 | Must | Allow a user to drill from a state into its category and product performance without changing KPI meaning. | Existing drill-through; proposed correction and Desktop UAT pending |
| RP-04 | Must | Plot monthly sales and profit as sums, with time filter and consistent date model. | monthly_performance.csv; DAX/visual change pending |
| RP-05 | Must | Show a 15-day historical forecast evaluation using a training cutoff and unused actual period. Report MAE and WAPE. | forecast_holdout.csv, forecast_metrics.json; executed |
| RP-06 | Must | Log missing returns and conflicting dates; do not publish an unverified return rate. | source_checks.json |
| RP-07 | Should | Provide management review workflow, documented actions and success measures. | Process and recommendations |

## User stories and acceptance criteria
- **US-01:** As a regional manager, I want sales, profit and margin side by side for every location, so I can investigate locations with negative profit. Acceptance: Texas displays 116,261.93 sales and −14,078.16 total profit for the full dataset.
- **US-02:** As a finance manager, I want report totals to reconcile to the same records used for the chart, so a row count cannot be mistaken for sales. Acceptance: total sales 1,565,804.32 and total profit 175,262.11 match source amounts; selected filters are respected.
- **US-03:** As a planning analyst, I want forecast error measured on actual dates not used for training, so I can judge whether the forecast helps planning. Acceptance: training ends 16 Dec 2020; holdout contains 15 days ending 31 Dec; MAE and WAPE are provided.
- **US-04:** As a business analyst, I want missing or ambiguous data visible, so decisions are not based on unsupported assumptions. Acceptance: returns data is flagged as unresolved, and the one inconsistent order date is retained and reported.

## Non-functional needs
Readable labels with units, consistent filters, documented definitions, reproducibility from the attached dataset, and no unexplained aggregation. The original dashboard is a starting artifact; corrected PBIX functionality must be tested in Power BI Desktop before it is presented as implemented.
