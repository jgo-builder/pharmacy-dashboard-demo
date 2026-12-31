# Data format

The dashboard reads one JSON file, `dashboard-data.json`. You can also load a `visits.csv` file on its own. Write a small script that turns exports from your pharmacy system, your compounding or inventory system, or your HR export into this format, and the dashboard will display it.

Rules for every table:

- Dates are text in `YYYY-MM-DD` form.
- Times are numbers of minutes (decimals allowed).
- Yes/no fields accept `yes`/`no`, `y`/`n`, `true`/`false` or `1`/`0`.
- Names (sites, staff, drugs, payers, providers) are matched as text, so spell each one the same way everywhere.
- Rows in `visits` must have a valid `date`; other rows without one are skipped.
- Do not include patient names, medical record numbers or other patient identifiers. The dashboard does not need them.

## dashboard-data.json

```json
{
  "meta":   { "format": "pharmacy-dashboard-demo/1", "period_start": "2026-05-02", "period_end": "2026-10-30" },
  "sites":  [ { "site_id": "north", "name": "North Clinic" } ],
  "staff":  [ { "staff_id": "T01", "name": "Tech A", "role": "Pharmacy technician", "home_site": "North Clinic" } ],
  "visits": [ { "visit_id": "V00001", "date": "2026-05-04", "site": "North Clinic" } ],
  "compounding": [ { "dose_id": "D00001", "visit_id": "V00001" } ],
  "research": [ { "research_dose_id": "R0001" } ]
}
```

Only `visits` is required. If `sites` or `staff` is missing, the dashboard builds those lists from the visits.

## visits (required)

One row per pharmacy visit. This is the main table; most pages are built from it.

| Column | Type | Required | Meaning |
|---|---|---|---|
| `visit_id` | text | yes | Unique id for the visit. Links to `compounding.visit_id`. |
| `date` | date | yes | Day of the visit. |
| `site` | text | yes | Site name, matching `sites.name`. |
| `workflow` | text | no | Pathway, for example `Standard infusion`, `Short infusion`, `Injection`, `Same-day add-on`. Any values work. |
| `drug` | text | no | Drug or product name (or a generic label). |
| `payer` | text | no | Payer or plan. |
| `provider` | text | no | Ordering provider. |
| `technician` | text | no | Technician who handled the visit. |
| `pharmacist` | text | no | Pharmacist who checked the visit. |
| `status` | text | no | `complete`, `incomplete` or `cancelled`. Empty means `complete`. |
| `response_min` | minutes | no | Order received to first pharmacy action. |
| `cycle_min` | minutes | no | Order received to visit complete. Leave empty if not complete. |
| `two_person_check` | yes/no | no | Whether the dose check was documented by two people. |
| `clarification` | yes/no | no | Whether the order needed a question back to the provider. |

`visits.csv` uses the same columns as a header row.

## compounding (optional)

One row per compounded dose. Used by the Compounding pages.

| Column | Type | Required | Meaning |
|---|---|---|---|
| `dose_id` | text | yes | Unique id for the dose. |
| `visit_id` | text | no | The visit the dose belongs to. Lets the filter bar filter doses. |
| `date` | date | yes | Day the dose was prepared. |
| `site` | text | yes | Site name. |
| `drug` | text | no | Drug name. |
| `prepared_by` | text | no | Person who prepared the dose. |
| `checked_by` | text | no | Person who checked the dose. |
| `mix_min` | minutes | no | Hands-on compounding time. |
| `rework` | yes/no | no | Whether the dose had to be remade or re-checked. |

## research (optional)

One row per research-study dose.

| Column | Type | Required | Meaning |
|---|---|---|---|
| `research_dose_id` | text | yes | Unique id. |
| `date` | date | yes | Day of the dose. |
| `site` | text | yes | Site name. |
| `study` | text | no | Study name or code. |
| `verified_by_two` | yes/no | no | Whether two people verified the dose. |
| `prep_min` | minutes | no | Preparation time. |

## staff (optional)

| Column | Type | Meaning |
|---|---|---|
| `staff_id` | text | Unique id. |
| `name` | text | Display name, matching `visits.technician`, `visits.pharmacist` or `compounding.prepared_by`. |
| `role` | text | For example `Pharmacy technician` or `Pharmacist`. |
| `home_site` | text | Main site. |

## sites (optional)

| Column | Type | Meaning |
|---|---|---|
| `site_id` | text | Short id. |
| `name` | text | Site name used in the other tables. Also sets the order of sites. |

## meta (optional)

Free-form details such as `format`, `period_start`, `period_end` and `note`. A `note` is shown on the Data sources page.

## Sample files

`sample-data/` holds fictional sample files. Make new ones with:

    python tools/make_sample_data.py --out sample-data --seed 20261030 --days 182
