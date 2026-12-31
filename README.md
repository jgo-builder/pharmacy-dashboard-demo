# Pharmacy Productivity Dashboard Demo

A showcase demo of a pharmacy productivity dashboard: one offline HTML file that turns pharmacy visit, compounding, staffing and research data into menus of pages with KPI tiles, trend and comparison charts, filters, sortable tables and review queues. It shows how to display and organize pharmacy operations data once you have it. It does not include any scripts that pull data from pharmacy, inventory or HR systems; you bring your own data in a simple, documented format.

Everything in the demo is **fictional sample data** made by a repeatable generator: sites such as "North Clinic" and "Downtown Infusion", staff such as "Tech A" and "Pharmacist B", and made-up volumes and timings.

![Executive summary](docs/screenshot-executive-summary.png)

## What it shows

- **Home**: an executive summary (last 28 days against the 28 before, plain-language summary, biggest movers by site, a staff leaderboard adjusted for workflow mix, weekly volume and a two-week forecast), alerts checked against targets, and release notes.
- **Operations**: overview with KPI tiles and weekly trends, a site scorecard, turnaround times with a cycle-time distribution, throughput by weekday, site comparison cards, pharmacy staff workload, providers, the visit table behind every number, and clarifications.
- **Workflows**: workflow (pathway) analysis and incomplete visits.
- **Drugs & payers**: two-person check compliance, check outliers by site, a drug drilldown and visits by payer.
- **Compounding**: compounding overview, staff workload per active day, mix time by month, site and drug, and rework.
- **Research**: research-study doses, studies and verification.
- **People**: staff directory and active staff by site.
- **Review center**: every review queue with counts and owners, and patterns to investigate (clusters instead of single rows).
- **Admin**: data sources and freshness, the data format with a drag-and-drop loader, and targets and rules.
- **Help**: help topics, keyboard shortcuts and an About page.

Other features: a filter bar (dates, site, technician, pharmacist, workflow, drug, payer, provider, status, quick ranges), page search with Ctrl K, sortable tables, CSV download of the filtered visits, a print view, and a layout that works on smaller screens.

| Overview | Scorecard |
|---|---|
| ![Overview](docs/screenshot-overview.png) | ![Scorecard](docs/screenshot-scorecard.png) |

![Compounding mix time](docs/screenshot-mix-time.png)

## How to open it

Download or clone the repo and double-click `pharmacy-dashboard-demo.html`. It opens in any modern browser (Chrome, Edge, Firefox or Safari). It works offline, makes no network calls and needs no install.

## Use your own data

1. Export your data from your pharmacy system, your compounding or inventory system, or your HR export.
2. Convert it to the format in [docs/DATA_FORMAT.md](docs/DATA_FORMAT.md): one `dashboard-data.json` file, or just a `visits.csv`.
3. Open the demo, go to **Admin › Data format** (or click **Load data file…**) and choose or drop your file. The file is read in your browser only and is never uploaded.

To see the format with fresh sample files:

    python tools/make_sample_data.py                 # writes sample-data/
    python tools/make_sample_data.py --days 365      # a full year

Real pharmacy data can include patient and staff information. Keep your real data files and any dashboard loaded with them private. The `.gitignore` keeps data files out of the repo, except the sample data.

## Built with

Built as a single-file offline web app (a SAW, stand-alone website) with [saw-toolkit](https://github.com/jgo-builder/saw-toolkit).

## Files

| Path | What it is |
|---|---|
| `pharmacy-dashboard-demo.html` | The dashboard, with the sample data built in |
| `sample-data/` | Sample `dashboard-data.json` and CSV files |
| `tools/make_sample_data.py` | Makes the sample data (Python 3.8+, standard library only) |
| `docs/DATA_FORMAT.md` | The data format your own loader should write |
| `docs/*.png` | Screenshots of the demo with sample data |

## License

Copyright (C) 2026 the Pharmacy Productivity Dashboard Demo authors.

This project is free software, released under the GNU General Public License v3.0 or later. You may use, copy, change and share it. If you share a changed version, it must also be released under the GPL with its source. See [LICENSE](LICENSE) for the full terms.

Maintained by the Pharmacy Productivity Dashboard Demo authors.
