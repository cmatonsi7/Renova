# ReNova Circular Tech — source system extracts

These are the CSV exports ReNova's team pulled for you. The company runs on
spreadsheets emailed between the Gauteng and KZN branches, so these are exports
from those spreadsheets rather than from a database.

Reporting window: **1 March 2024 – 30 November 2026**.
South African financial year runs 1 March – end February, so FY2026 = Mar 2025 – Feb 2026.

Nobody has checked these files. Treat them as they arrived.

---

## The files

### `customers_master.csv`
The customer list, maintained by hand by the sales team.
`customer_id`, `customer_name`, `segment`, `province`, `contact_email`, `created_date`

### `sales_orders.csv`
Order headers from the sales spreadsheet. One row per order.
`order_number`, `order_date`, `customer_id`, `customer_name`, `segment`, `province`,
`hub`, `sales_channel`, `order_total_zar`, `order_status`

### `sales_order_lines.csv`
Line items. Joins to `sales_orders` on `order_number`.
`order_line_id`, `order_number`, `sku`, `product_category`, `product_label`,
`quantity`, `unit_price_zar`, `unit_cost_zar`, `revenue_stream`

### `invoices_payments.csv`
The finance workbook. One row per invoice. A blank `payment_date` means unpaid
as at 30 November 2026.
`invoice_id`, `order_number`, `customer_id`, `invoice_date`, `payment_terms`,
`invoice_amount_zar`, `payment_date`, `amount_paid_zar`

### `repair_jobs.csv`
Workshop job cards for the repair and support line.
`job_id`, `job_date`, `customer_id`, `hub`, `job_type`, `device_category`,
`labour_hours`, `parts_cost_zar`, `amount_charged_zar`, `under_warranty`,
`technician_id`, `turnaround_days`

### `device_intake.csv`
The intake log: every device received for refurbishment, and what became of it.
This is the only record behind ReNova's e-waste diversion claims.
`intake_id`, `intake_date`, `hub`, `source_organisation`, `device_type`,
`mass_kg`, `grade_on_arrival`, `outcome`, `diverted_from_landfill`

### `trainees.csv`
HR's register for the youth training programme.
`trainee_id`, `cohort`, `hub`, `programme`, `start_date`, `end_date`,
`completion_status`, `placed_within_6m`, `placement_employer`

### `wc_pipeline.csv`
The Western Cape lead pipeline, kept by the founder. `WC-LEAD-001` through `-003`
are the three leads named in the board paper.
`lead_id`, `lead_name`, `segment`, `province`, `indicative_units`, `stage`,
`probability`, `first_contact_date`, `expected_close_date`,
`indicative_value_zar`, `signed_po`, `owner`

### `hub_costs.csv`
Monthly operating costs per hub. Rows for `Western Cape Hub (BUDGET)` are the
proposed hub's budget, not actuals.
`period_month`, `hub`, `cost_category`, `amount_zar`, `cost_type`

---

## Business context you'll need

- Three revenue streams: refurbished device sales, repair and support, and
  training/partnership contracts.
- Operating provinces today: Gauteng and KwaZulu-Natal. The decision on the table
  is whether to open a third hub in the Western Cape.
- Institutional customers (schools, NGOs, corporate CSI) buy on payment terms.
  Micro-businesses and individual students pay up front.
- Technician labour on repair jobs is a direct cost. The salaries in
  `hub_costs.csv` are non-workshop staff only.

## The question you're answering

Should ReNova open a Western Cape hub, and on what evidence? The board has asked
for growth that does not break financial discipline or rest on impact claims the
company cannot defend.
