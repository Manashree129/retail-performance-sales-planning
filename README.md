# Retail Performance Monitoring & Sales Planning
**Business analysis case study | Power BI | US Superstore, 2019–2020**

## Business problem
Regional managers need to know where sales translate into profit, which states require investigation and how much confidence to place in a short-term sales forecast. A high-sales location can still make a loss.

## Scope and evidence
The supplied dataset contains 5,901 order lines, 3,003 distinct orders and 773 distinct customers, dated 1 January 2019 to 31 December 2020.

| KPI | Result |
|---|---:|
| Sales | 1,565,804.32 |
| Profit | 175,262.11 |
| Profit margin | 11.19% |
| Location labels with a net loss | 10 of 49 |
| Average line-level shipping days | 3.93 |

Amounts are in source units. The 49 location labels include states and the District of Columbia. Order counts are distinct, not row counts.

## Key findings
- Texas generated sales of 116,261.93 but a loss of 14,078.16 (−12.11% margin), the largest absolute location loss.
- California recorded the highest sales (335,190.26) and profit (49,372.18).
- Central region has the lowest margin (8.05%); West has the highest total sales (522,441.05) and profit (67,859.96).
- An independent 15-day historical forecast test has daily absolute error (MAE) of 2,428.26 and weighted absolute percentage error (WAPE) of 42.50%. This simple baseline is too uncertain to treat as a precise daily plan without additional validation.

![Validated regional performance and forecast evaluation](assets/validated_analysis.png)

## Proposed decision process
Prioritise negative-profit locations, drill into their product mix, ask regional and finance managers for cost and pricing context, and monitor the next reporting period. Use a forecast as a planning reference only, especially when forecast error is high. No inventory quantities, cost breakdown or realised business impact are claimed.

## Existing Power BI report and improvements
The original PBIX is retained unchanged, together with its three previews. The independent evidence corrects calculation semantics in the accompanying analysis records. The report configuration was inspected and the following changes are specified for Power BI Desktop:

- “Sales by Category” currently counts sales records rather than summing sales.
- The profit trend visuals count profit records instead of summing profit.
- State map uses minimum profit, not total profit.
- Returns contain 287 flagged lines and 5,614 missing/error values; a valid return-rate definition has not been confirmed.

[Power BI update specification](docs/powerbi_update.md) and [proposed DAX measures](dashboard/validated_measures.dax) show exactly how to address these issues. The native PBIX is **not** represented as already corrected or tested in Desktop.

### Existing report previews
[Retail analytics](assets/retail_analytics.png) · [Sales forecast](assets/sales_forecast.png) · [State drill-through](assets/state_performance.png)

## Repository guide
| File / folder | Purpose |
|---|---|
| `dashboard/` | Original Power BI report and proposed validated DAX measures |
| `data/` | Supplied Excel dataset |
| `analysis/` | Reconciled location, product, monthly and forecasting results; reproducibility script |
| [Business requirements](docs/business_requirements.md) | Proposed stakeholders, requirements and user stories |
| [Process and recommendations](docs/process_and_actions.md) | Proposed reporting process and review actions |
| [Validation and UAT](docs/validation.md) | KPI definitions, data issues, forecast checks and acceptance tests |

## How to use
1. Open the existing PBIX in Power BI Desktop and inspect Retail Analytics, Sales Forecast and State Details.
2. Read the corrected aggregate evidence in `analysis/state_performance.csv`, `region_performance.csv` and `state_product_detail.csv`.
3. Apply the measure and visual changes from the Power BI update specification, then execute the Desktop UAT checks.
4. Optional: regenerate the independent results from the source dataset:
   ```bash
   pip install -r requirements.txt
   python analysis/validate_analysis.py
   ```
   The script is read-only for the source dataset and PBIX. It also tests a simple 28-day average forecast against the last 15 actual calendar days. This is not a validation of the embedded Power BI forecast.

## Source and attribution
The Power BI report, dataset and report previews are preserved from the supplied Retail Sales Analytics Dashboard repository. Its original archive did not include a license or explicit author name; no new license or original-work claim is asserted. Confirm rights to redistribute the source dataset and report before publishing a public repository. This extension is a portfolio case study, not a commissioned implementation.
