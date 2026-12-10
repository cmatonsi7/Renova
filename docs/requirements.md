# ReNova Circular Tech — Analytics Requirements

**Analyst:** Calvin Matonsi
**Date:** 9 December 2026
**Status:** Phase 0 complete. Data quality section to be completed after Phase 2 profiling.

---

## 1. Objective

Can ReNova Circular Tech open a third hub in the Western Cape without placing
strain on its existing operations, and if so, how should that expansion be
financed?

**Out of scope:** operational process design, HR policy, and any recommendation
about the Eastern Cape.

---

## 2. Specifications

### 2.1 Data sources

Nine CSV extracts from ReNova's spreadsheet-based operating model, exported by
hand and emailed between the Gauteng and KZN branches.

| File | Business process | Owner | Grain |
| --- | --- | --- | --- |
| `customers_master.csv` | Customer record-keeping | Sales team | Intended: one customer |
| `sales_orders.csv` | Order capture | Sales team | One order |
| `sales_order_lines.csv` | Order detail | Sales team | One line item |
| `invoices_payments.csv` | Billing and collections | Finance manager | One invoice |
| `repair_jobs.csv` | Workshop service | Operations lead | One repair or support job |
| `device_intake.csv` | Refurbishment intake | Operations lead | One device received |
| `trainees.csv` | Training programme | HR / training lead | One trainee per cohort |
| `wc_pipeline.csv` | Western Cape business development | Founder | One prospective lead |
| `hub_costs.csv` | Management accounts | Finance manager | Month × hub × cost category |

### 2.2 Data quality

Never audited. No quality guarantees from any source owner. A full profiling
pass runs in Phase 2 and this section is completed from its findings.

Known at the outset: the files originate from hand-maintained spreadsheets
with no validation at entry, so type consistency, duplicate control and
referential integrity are all unverified.

### 2.3 Integration

File extract only. No API, no database connection, no connector of any kind.
Full snapshot on each export — no incremental loads and no change history.
Refresh is ad hoc.

### 2.4 Scope

**Primary comparison basis: trailing twelve months, December 2025 to November 2026.**

A board meeting held in December 2026 cannot sensibly work from FY2026, which
closed nine months earlier. FY2027 is incomplete — nine of twelve months — so
comparing it directly against FY2026 would manufacture a decline that did not
happen.

**Seasonality is the exception.** It uses all available history, March 2024 to
November 2026, and is reported as **indicative, not established**. Two to three
observations per quarter can describe a pattern but cannot prove one.

Historisation is not required. The sources provide a single snapshot and no
slowly-changing dimensions are needed.

### 2.5 Documentation

The following artifacts will be produced and committed:

- [ ] `docs/requirements.md` — this document
- [ ] `docs/naming_conventions.md`
- [ ] `docs/data_dictionary.md` — source-level, column by column
- [ ] `docs/data_integration.png` — which key joins which file
- [ ] `docs/data_flow.png` — raw to staging to marts
- [ ] `semantic/metrics.yml` — metric definitions with owner, grain and exclusions
- [ ] `README.md`

---

## 3. Business questions

| # | Question | Decidable because |
| --- | --- | --- |
| 1 | Does operating profit cover the cash tied up in unpaid receivables? | Proxy for self-sustainability. If no, the business depends on outside cash and a third hub multiplies the strain |
| 2 | Is each hub profitable after its own operating costs, and does either need attention? | Per-hub P&L from orders, repair jobs and the cost ledger |
| 3 | Is revenue growing, and is growth coming from devices or from services? | Mix shift across the trailing year |
| 4 | Which customers are growing, stable, declining or at risk? | Thresholds in section 4 |
| 5 | Which customer segments carry the most revenue risk? | Segment × trajectory against a concentration threshold |
| 6 | Is there a seasonal pattern strong enough to drive stock planning? | Quarterly shape across full history, labelled indicative |
| 7 | Does the Western Cape pipeline, weighted by its own stated probabilities, cover the cost of running a hub there? | Weighted pipeline value against annual hub cost |
| 8 | What device volume does a Western Cape hub need to break even? | Derived: monthly hub cost ÷ gross profit per device |
| 9 | Can the e-waste diversion claim survive an audit of the intake log? | Diversion recomputed from outcomes rather than trusting the logged flag |
| 10 | What are trainee completion and placement outcomes? | Against targets in section 4 |

---

## 4. Thresholds

Provisional. The at-risk window is confirmed against observed order cadence in
Phase 2 before it is relied on.

### 4.1 Customer trajectory (question 4)

Trailing twelve months compared against the prior twelve, per customer, on
total spend.

| Band | Rule |
| --- | --- |
| Growing | Spend up 15% or more |
| Stable | Within ±15% |
| Declining | Down more than 15%, up to 50% |
| At risk | Down more than 50%, or no order in 180 days having ordered in the prior period |

Two qualifiers, both of which matter more than the percentages:

- Applies to **institutional** customers only — schools, NGOs, corporate.
  Individuals buy one device and leave, so classifying a student as churned
  measures nothing.
- Applies only to customers with at least two orders in each period. On a base
  of one order, every change computes as 100%.

### 4.2 Concentration (question 5)

- Top five customers above **35%** of trailing revenue — flag
- Any single customer above **15%** — flag
- Any single segment above **50%** of revenue — dependency

### 4.3 Trainee outcomes (question 10)

- Completion above **80%**
- Placement above **70% of completers**, reported alongside placement against
  intake, which will be lower and is the figure a funder calculates for themselves

These are programme-level targets, not verified South African sector benchmarks.
Published SETA or YES programme rates would be a stronger basis if grounding is
needed.

---

## 5. Assumptions to test

None of these are taken on faith. Each is verified in Phase 2.

- [ ] **The Western Cape is an untapped market.** Test: does any existing
      customer already hold a Western Cape address? If so, this is a logistics
      question rather than a market-entry one, and the analysis changes shape.
- [ ] **The two existing hubs are not already resource-strained.** Test: repair
      turnaround times and throughput as volume rises.
- [ ] **The Western Cape hub budget in `hub_costs.csv` is credible.**
- [ ] **The probabilities in `wc_pipeline.csv` reflect genuine assessment**
      rather than optimism.

---

## 6. Declared gaps

Questions the data cannot answer. Listed rather than silently omitted, because a
report that quietly drops an indicator implies a completeness it does not have.

| Gap | Why | What would be needed |
| --- | --- | --- |
| Customer satisfaction | No survey, NPS, complaints or review data exists | A feedback mechanism. Repeat purchase and warranty rates are behavioural proxies and are labelled as such wherever used |
| True cash position | No bank balance, payables, inventory value or owner capital records | A cash ledger. Only an operating-profit-against-receivables proxy is available |
| Staff turnover | No HR data beyond the trainee register | A permanent-staff register with start and end dates |
| Post-sale fault rate by cohort | No device serial number on sales, repairs or intake | Serial captured at sale and at job intake |

---

## 7. Structural facts about the sources

Established in the source interview. These constrain the model and are not
defects to be cleaned.

**No device serial number exists anywhere.** Not on a sale, a repair job, or an
intake record. A repair cannot be traced to the sale that produced the device,
so fault rate by sales cohort is not computable. Only a crude ratio of warranty
jobs in a month over devices sold in that month is available, and it mixes
populations.

**Technician labour is a direct cost and is not in `hub_costs.csv`.** The
salaries line there covers non-workshop staff only — admin, sales, management.
Workshop technician time belongs in cost of goods sold. Treating hub salaries as
the only labour cost understates COGS and overstates gross margin.

**The `Western Cape Hub (BUDGET)` rows in `hub_costs.csv` are a plan, not
actuals.** The hub does not exist. These rows are excluded from anything
describing actual performance.

**Impact data does not join to commercial data.** `device_intake` and `trainees`
link to a hub and nothing else. A device cannot be traced from intake through
refurbishment to its sale, and a trainee cannot be attributed to the jobs they
worked on. Impact and commercial analysis run in parallel, not connected.

**Revenue lives at two grains in two tables.** `sales_order_lines` carries
device and training revenue; `repair_jobs` carries service revenue. Neither is a
superset of the other, so total revenue requires unioning two differently-shaped
tables. Customer lifetime value likewise requires both — computing it from
orders alone understates every customer who repairs more than they buy.

---

## 8. Known modelling traps

Identified before build. Each has a validation query written in Phase 3.4.

| # | Trap | Mitigation |
| --- | --- | --- |
| 1 | Joining `sales_orders` to `sales_order_lines` repeats the header once per line, multiplying any order-level measure | Revenue fact built at line grain. Order count as `COUNT(DISTINCT order_number)`. Header total carried as non-additive, or not at all |
| 2 | Two paths to the customer — invoices carry their own `customer_id` and also join to an order carrying one | Resolve once in staging via `order_number`. Keep the raw value for comparison. Test that they agree |
| 3 | `hub_costs` is already aggregated to month × hub and cannot join to transactions | Aggregate revenue to month × hub first, then join. Grain stated in the model description |
| 4 | `hub` is a free-text field with nothing enforcing consistency across files | Normalise in staging, build a hub dimension, left join plus a not-null test. Non-matching values quarantined, never dropped silently |

**General rule adopted:** prefer a left join plus a test over an inner join. An
inner join drops non-matching rows silently; a left join with a test makes the
failure loud.

---

## 9. Open items

- [ ] Confirm the 180-day at-risk window against observed order cadence (Phase 2)
- [ ] Complete section 2.2 from profiling findings (Phase 2)
- [ ] Decide: one revenue fact with a stream column, or three separate facts (Phase 5)
