# Naming Conventions

Fixed before any data was loaded. Renaming a table or column once it has
downstream dependents means chasing references through every model that touches
it, so these are settled first and then not revisited.

---

## 1. General rules

- `snake_case` throughout — lowercase, words separated by underscores
- English for every name
- No SQL reserved words as identifiers
- Table names are plural where the entity is countable (`sales_orders`,
  `repair_jobs`), matching the source filenames

---

## 2. Tables

| Layer | Pattern | Example |
| --- | --- | --- |
| `raw` | Source filename unchanged | `sales_orders`, `device_intake` |
| `staging` | Same name as `raw` | `sales_orders` |
| Marts — dimensions | `dim_<entity>`, singular | `dim_customer`, `dim_hub` |
| Marts — facts | `fact_<event>` | `fact_revenue`, `fact_invoice_settlement` |
| Metrics | `metric_<subject>` | `metric_monthly_pnl` |

**No source-system prefix.** Baraa prefixes his tables `crm_` and `erp_` because
he has two source systems producing tables with colliding names. ReNova has one
source — hand-maintained spreadsheets — and the filenames are already distinct
entities. A `sheet_` prefix on all nine would add characters and no information.

**Raw and staging keep the source's table names.** Reshaping happens in marts,
never before. This preserves the correspondence between a source file and the
table it became, which matters when tracing a number back.

---

## 3. Columns

| Kind | Convention | Example |
| --- | --- | --- |
| Money | `_zar` suffix, numeric type | `order_total_zar`, `unit_cost_zar` |
| Dates and timestamps | `_at` suffix, `DATE` or `TIMESTAMP` type | `order_at`, `dwh_loaded_at` |
| Booleans — state | `is_` prefix, real `BOOLEAN` type | `is_diverted`, `is_under_warranty` |
| Booleans — possession | `has_` prefix, real `BOOLEAN` type | `has_signed_po` |
| Other measures | Unit as suffix | `mass_kg`, `labour_hours`, `turnaround_days` |
| Natural keys | `_id` suffix, as the source names them | `customer_id`, `invoice_id` |
| Surrogate keys | `_key` suffix | `customer_key`, `date_key` |
| Technical metadata | `dwh_` prefix | `dwh_loaded_at`, `dwh_source_file` |

**On the unit suffix.** `_zar` generalises: any measure carries its unit in the
name. `mass_kg` cannot be confused for grams, `turnaround_days` cannot be
confused for hours. The alternative — a bare `mass` column — is how the grams
and kilograms problem gets into a dataset in the first place.

**On `_at` for dates.** Every date column in the nine sources is date-only; the
only true timestamp in the project is `dwh_loaded_at`. The `_at` suffix is
therefore applied uniformly rather than splitting `_date` and `_at`.

---

## 4. Geography

`hub` is canonical for anything **operational** — revenue, costs, throughput,
intake, trainees. It appears on more tables than `province` and it describes
where work was done.

`province` is retained on two tables, where it describes **location** rather
than fulfilment:

- `customers_master` — where the customer is, which is not necessarily which hub
  served them
- `wc_pipeline` — Western Cape leads have a province and no hub, because the hub
  does not exist yet

These two are not interchangeable. "Revenue by customer location" and "revenue
by fulfilling hub" are different questions, and collapsing them would make one
of those unanswerable. Phase 2 tests whether they agree in practice; until then,
both stay.

---

## 5. Technical columns

Added at the `raw` layer on every table.

| Column | Type | Purpose |
| --- | --- | --- |
| `dwh_loaded_at` | TIMESTAMP | When this load ran |
| `dwh_source_file` | VARCHAR | Which CSV the row came from |

No separate batch ID. The pipeline full-loads every time, so `dwh_loaded_at`
already identifies the batch.

---

## 6. Renames from source

Applied in `staging`, never in `raw`. The `raw` layer keeps the source's column
names exactly as the files deliver them.

| Table | Source column | Staging column |
| --- | --- | --- |
| `customers_master` | `created_date` | `created_at` |
| `sales_orders` | `order_date` | `order_at` |
| `invoices_payments` | `invoice_date` | `invoice_at` |
| `invoices_payments` | `payment_date` | `payment_at` |
| `repair_jobs` | `job_date` | `job_at` |
| `repair_jobs` | `under_warranty` | `is_under_warranty` |
| `device_intake` | `intake_date` | `intake_at` |
| `device_intake` | `diverted_from_landfill` | `is_diverted` |
| `trainees` | `start_date` | `started_at` |
| `trainees` | `end_date` | `ended_at` |
| `trainees` | `placed_within_6m` | `is_placed_within_6m` |
| `wc_pipeline` | `first_contact_date` | `first_contact_at` |
| `wc_pipeline` | `expected_close_date` | `expected_close_at` |
| `wc_pipeline` | `signed_po` | `has_signed_po` |
| `hub_costs` | `period_month` | `period_month_at` |

Every other column keeps its source name.

---

## 7. Choosing between `is_` and `has_`

The two prefixes are split by what the column actually asserts.

**`is_` describes a state or condition the row is in.** The job *is* under
warranty. The device *is* diverted. The trainee *is* placed. These read as
properties of the thing itself.

**`has_` describes possession of a separate object.** The lead *has* a signed
purchase order — the PO is a thing that exists apart from the lead.

The test, when a column is ambiguous: can you name the thing being possessed? If
yes, `has_`. If the column is describing what the row *is* rather than what it
*holds*, `is_`.

| Source column | Target | Why |
| --- | --- | --- |
| `under_warranty` | `is_under_warranty` | A state of the job |
| `diverted_from_landfill` | `is_diverted` | A state of the device |
| `placed_within_6m` | `is_placed_within_6m` | A state of the trainee |
| `signed_po` | `has_signed_po` | The lead possesses a document |
