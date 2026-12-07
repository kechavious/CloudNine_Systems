# CloudNine Systems

## Brightspace final submission

| Required item | Submission |
| --- | --- |
| Group presentation slides (PDF) | [Download the presentation](submissions/final/Group4_Final_Presentation.pdf) |
| Final ERD diagram | [Download the final ERD](submissions/final/Group4_Final_ERD.pdf) |
| GitHub repository link | [kechavious/CloudNine_Systems](https://github.com/kechavious/CloudNine_Systems) |
| EdStem repository link | [CloudNine Systems EdStem workspace](https://edstem.org/us/courses/105050/workspaces/p1WLiU83OWHcmzL3CnNzyHbgZmEZtgV7) |

CloudNine Systems is a SQLite database and a read-only dashboard for a simulated cloud infrastructure provider. It follows a customer's request for compute, block storage or network capacity through reservations, resource assignments, measured usage, charges and payer invoices.

The dataset contains **20 tables** and **24,459 synthetic records** covering **May–October 2026**. Nine SQL queries support two dashboard views.

| View | What it shows |
| --- | --- |
| **Operations (Q1–Q5)** | Available capacity by location, allocation ratios, reservation shortfalls, resource-hours lost and replacement assignments. |
| **Billing (Q6–Q9)** | Estimated versus actual usage, posted fees and credits by consuming client, payer invoices and charges that need reconciliation. |

## Run the dashboard

From the repository root, run the following with **Python 3.10+** and **SQLite 3.38+**. The dashboard uses Python's standard library.

```sh
python3 app.py
```

Open [the local dashboard](http://127.0.0.1:8000). The app loads the checked-in [SQL export](database/export/Group4_Initial_Export.sql) into an in-memory SQLite database and runs the dashboard queries against it.

For the [Ed workspace](https://edstem.org/us/courses/105050/workspaces/p1WLiU83OWHcmzL3CnNzyHbgZmEZtgV7), run `python3 app.py --host 0.0.0.0 --port 8000` and preview port 8000.

## How the data fits together

1. **Clients and reservations.** A reservation item captures the requested resource type, quantity and location requirements.
2. **Infrastructure.** Regions, availability zones and data centers organize assets. Resource types define the capacity measures used when comparing assets.
3. **Deployments and usage.** A deployment's allocations tie the workload to physical assets. State intervals and replacement links explain capacity loss and recovery. Usage records capture estimates, actuals and corrections.
4. **Services and billing.** Effective service rates price usage. A posted charge is attributed to the consuming client through the reservation. Charge shares assign amounts to payer invoices, including cases where a sponsor pays part of the charge.

The Atlas Labs example connects both dashboard views. A failed Ashburn asset leaves a reservation short on September 10. A replacement clears the shortfall at midnight UTC on September 11. A corrected compute reading produces a $60.00 charge before credit, split between Atlas Labs and Northstar Research Foundation.

## Project documentation

### Milestone 1 · Data model and team plan

- [Milestone 1 report (PDF)](submissions/milestone1/Group4_Milestone1.pdf)
- [Four-domain ERD (PDF)](submissions/milestone1/Group4_ERD.pdf) and [connected overview (PDF)](submissions/milestone1/Group4_ERD_Overview.pdf)
- [Design analysis](docs/milestone1/Group4_Analysis_Draft.md) and [website and query plan](docs/milestone1/Group4_Website_Plan.md)
- [Editable ERD and design sources](docs/milestone1/)

### Milestone 2 · SQLite implementation and query evidence

- [Milestone 2 report (PDF)](submissions/milestone2/Group4_Milestone2.pdf)
- [Implementation notes and restore instructions](docs/milestone2/Group4_Milestone2.md)
- [Schema](database/sql/01_schema.sql), [seed data](database/sql/02_seed.sql), [nine queries](database/sql/03_queries.sql) and [integrity audit](database/sql/04_validate.sql)
- [Populated database export (SQL)](database/export/Group4_Initial_Export.sql) and [executed query evidence](docs/milestone2/Group4_Query_Evidence.md)
- [Offline dashboard mockup (HTML)](docs/milestone2/Group4_Wireframe.html). Download and open it in a browser.

### Final · Database-backed dashboard and analysis

- [Final analysis report (PDF)](submissions/final/Group4_Final_Analysis.pdf)
- [Final ERD (PDF)](submissions/final/Group4_Final_ERD.pdf) and [presentation (PDF)](submissions/final/Group4_Final_Presentation.pdf)
- [Dashboard entry point](app.py) and [editable analysis source](docs/final/Group4_Final_Analysis.md)
- [Five-minute presentation plan](docs/final/Presentation_Run_of_Show.md)

## Verify the database

```sh
python3 scripts/build_milestone2.py
```

The build seeds a fresh database, restores its SQL dump, checks integrity and compares all nine query results across both databases. It also verifies selected scenarios for availability, usage corrections, rate selection, split charges and invoice issuance. The script regenerates the SQL dump, query evidence and offline mockup.

## Repository layout

| Path | Contents |
| --- | --- |
| `app.py` | Dashboard launcher |
| `cloudnine/` | Python dashboard application and HTTP server |
| `database/sql/` | Schema, seed data, queries and integrity audit |
| `database/export/` | Restorable SQLite database snapshot |
| `docs/` | Design sources, ERD diagrams, query evidence and offline mockup |
| `scripts/` | Data generation, validation and report builders |
| `submissions/` | PDFs organized by Milestone 1, Milestone 2 and Final |

The checked-in PDFs are the submitted versions. To rerun the report builders, use a scratch checkout with ReportLab, svglib, Node.js and `@viz-js/viz` installed. Run `python3 scripts/build_milestone1.py` or `python3 scripts/build_final.py` from that checkout. The builders write PDFs to the submission directories and can replace checked-in copies.

**Group 4** · Gordon Chau, Lujun Lyu, Haochen Zhang and Yi Wang
