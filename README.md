# Group 4 - CloudNine Systems

A 20-table database design for a cloud infrastructure information system, organized around a practical two-page Operations and Billing website. Milestone 2 implements the database in SQLite with six months of synthetic data, nine analytical queries, and an Operations and Billing wireframe.

## Final submission

- [Group presentation (PDF)](output/final/Group4_Final_Presentation.pdf)
- [Final ERD (PDF)](output/final/Group4_Final_ERD.pdf), with an overview and four domain views generated from the SQLite DDL
- [Final analysis (PDF)](output/final/Group4_Final_Analysis.pdf)
- [SQLite database export](output/db/Group4_Initial_Export.sql)
- [Ed workspace](https://edstem.org/us/courses/105050/workspaces/p1WLiU83OWHcmzL3CnNzyHbgZmEZtgV7)

Run `python3 app.py` from the repository root and open `http://127.0.0.1:8000`.
For an Ed web preview, run `python3 app.py --host 0.0.0.0 --port 8000` and preview port 8000.
The dashboard uses Python 3.10+ and SQLite 3.38+ with no third-party runtime dependencies.
Use `python3 scripts/build_milestone2.py` to rebuild and validate the SQLite export.
The final PDF sources are in `scripts/build_final.py` and `docs/Group4_Final_Analysis.md`.

## Milestone 2

- [Group 4 submission package (ZIP)](output/Group4_Milestone2_Submission.zip)
- [Milestone 2 report and interface screenshots (PDF)](output/pdf/Group4_Milestone2.pdf)
- [Start here: Milestone 2 deliverables and restore instructions](docs/milestone2/Group4_Milestone2.md)
- [DDL, seed DML, proposed queries and validation](sql/milestone2/)
- [Initial populated SQLite export](output/db/Group4_Initial_Export.sql)
- [Executed query results and interpretation](docs/milestone2/Group4_Query_Evidence.md)
- [Operations and Billing wireframe](docs/milestone2/Group4_Wireframe.html). Open the local HTML in a browser to preview both pages.

Rebuild and verify the Milestone 2 database export, results and wireframe with `python3 scripts/build_milestone2.py`.

## Current documents

- [ERD PDF](output/pdf/Group4_ERD.pdf): four domain diagrams, five owned tables each; complete attributes, PK/FK markers, named relationships and cardinalities.
- [Draft analysis PDF](output/pdf/Group4_Analysis_Draft.pdf): scope, simplifications, 3NF reasoning, integrity rules and scenario coverage.
- [Team statement PDF](output/pdf/Group4_Team_Statement.pdf): five tables per member, query/page responsibilities and review duties.
- [Website and query plan](docs/milestone1/Group4_Website_Plan.md): two pages, eight meaningful queries, data requirements and build sequence.

Repository URL for submission: https://github.com/kechavious/CloudNine_Systems

## What the website will demonstrate

**Operations:** capacity by region/zone/data center, utilization by resource type, reservation shortages, downtime and resource substitutions.

**Billing:** estimated versus actual consumption, client charges and credits, payer splits and invoice totals.

Location tables support filters, joins and capacity comparisons; they do not require separate website pages. Data is synthetic. The demonstration does not need real servers, provisioning, live monitoring, authentication or twenty CRUD screens.

## Twenty-table core and ownership

| Owner | Five tables | Main implementation responsibility | Reviewed by |
|---|---|---|---|
| Gordon Chau (A) | client, user_account, reservation, reservation_item, billing_account | Clients, requests, payer contacts; Q3 and reservation sections | Lujun Lyu (B) |
| Lujun Lyu (B) | region, availability_zone, data_center, resource_type, resource | Infrastructure; Q1-Q2 and Operations location/capacity sections | Haochen Zhang (C) |
| Haochen Zhang (C) | deployment, resource_allocation, resource_state, deployment_service, usage_record | Assignment, availability and metering; Q4-Q5 and Q6 with D | Yi Wang (D) |
| Yi Wang (D) | service, service_rate, charge, charge_share, invoice | Rates, charges, draft invoices and splits; Q7-Q8, Q6 display, Billing page | Gordon Chau (A) |

Table counts are balanced, and documentation/integration tasks offset the heavier temporal and billing logic. Gordon Chau (A) assembles the report, Lujun Lyu (B) integrates the schema/shared layout, Haochen Zhang (C) coordinates generated documents, and Yi Wang (D) coordinates submission checks. A: Gordon Chau; B: Lujun Lyu; C: Haochen Zhang; D: Yi Wang. Individual member acceptance remains pending.

## Simplification decisions

The previous 23-table version is reduced to 20:

- Remove `project`: group named deployments by client and reservation.
- Remove `client_membership`: a user has at most one current client through `user_account.clientId`; many-to-many affiliation and affiliation history are outside scope.
- Remove `invoice_line`: `charge_share` itself is the invoice line and references `invoice`; derive its payer from the invoice instead of duplicating billingAccountId. Create a draft invoice before allocating shares.

Keep `region`, `availability_zone` and `data_center`: the scenario distinguishes these locations, reservation restrictions can target them, and the website compares their capacity. Keep allocation/state/rate/usage history because it supports meaningful queries. Detailed tradeoffs and deferred scenario features are in analysis sections 3-5.

The 20-table count meets the assignment's table threshold for A-level consideration; it does not guarantee a grade. Normalization, realistic activity, correct queries, interpretation and the final interface still matter.

## Editable sources and diagrams

- [Analysis source](docs/milestone1/Group4_Analysis_Draft.md)
- [Team statement source](docs/milestone1/Group4_Team_Statement.md)
- [Connected overview SVG](output/svg/Group4_ERD_Overview.svg): all 20 entities and 37 relationships, including links between work packages.
- [Zoomable overview PDF](output/pdf/Group4_ERD_Overview.pdf)
- Individual SVG diagrams: [A](output/svg/Group4_ERD_A.svg), [B](output/svg/Group4_ERD_B.svg), [C](output/svg/Group4_ERD_C.svg), [D](output/svg/Group4_ERD_D.svg)
- [Domain views and editable Mermaid](docs/milestone1/Group4_ERD_Views.md)
- [Full Mermaid source](docs/milestone1/Group4_ERD.mmd)
- [Field inventory](docs/milestone1/Group4_ERD_Fields.csv)
- [Generator and canonical table definitions](scripts/build_milestone1.py)

The diagrams follow the supplied visual references: rounded white table boxes, three divided columns, thin black orthogonal connectors and crow-foot cardinalities. They retain singular lower_case table names, camelCase attributes, headings and clear PK/FK markers. Additional uniqueness rules belong in analysis R9. Shaded reference boxes repeat existing entities rather than adding tables. GitHub views and the PDF use the same SVGs; the overview connects all 20 entities in one diagram, with each table appearing once and every cross-domain foreign key shown.

## Regeneration and checks

Run `python scripts/build_milestone1.py` with reportlab and svglib installed. Graphviz rendering uses Node.js and @viz-js/viz; the bundled runtime paths in the generator may need adjustment on another computer. Edit the generator for schema changes and Markdown sources for document text. The three submission PDFs, standalone overview PDF, four domain SVGs, connected overview SVG, Mermaid sources and CSV are regenerated together. PDF output is deterministic for unchanged source. Temporary renders are ignored by Git.

## Milestones and remaining work

Milestone 1 includes the ERD, analysis and team plan. Milestone 2 includes the populated 20-table database, nine queries and the wireframe. The final project includes the database-backed Operations and Billing dashboard, the final analysis and ERD, and the presentation. The [website plan](docs/milestone1/Group4_Website_Plan.md) specifies responsibilities and verification rules.

Before submission, add member GitHub accounts, obtain acceptance of assignments, confirm shared access and ensure the instructor can open the repository. The final Brightspace deadline is December 8, 2026 at 11:00 a.m. New York time.

The original [project requirements](Group%20Project%20-%20DB.pdf) and [CloudNine scenario](Group%20Project_%20CloudNine%20Systems.pdf) are retained unchanged. Earlier designs remain in Git history.
