"""Render the Operations and Billing dashboard from query results."""

from collections import Counter, defaultdict
from html import escape
from pathlib import Path
import re


def value(raw):
    if raw is None:
        return "—"
    if isinstance(raw, float):
        return f"{raw:,.2f}"
    return str(raw)


def html_table(rows, columns):
    head = "".join(f"<th scope='col'>{escape(label)}</th>" for _, label in columns)
    body = "".join("<tr>" + "".join(f"<td>{escape(value(row[key]))}</td>" for key, _ in columns) + "</tr>"
                   for row in rows)
    return f"<div class='scroll' tabindex='0'><table><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div>"


def stat(label, number, note):
    return f"<div class='stat'><span>{label}</span><strong>{number}</strong><small>{note}</small></div>"


def bars(rows, first, second, unit):
    maximum = max(a + b for _, a, b in rows)
    return "".join(
        f"<div class='bar-row'><span>{escape(label)}</span>"
        f"<div class='track' aria-hidden='true'><i style='width:{100 * a / maximum:.3f}%'></i>"
        f"<i style='width:{100 * b / maximum:.3f}%'></i></div>"
        f"<small aria-label='{a:g} {unit} {first}, {b:g} {unit} {second}'>{a:g} / {b:g}</small></div>"
        for label, a, b in rows
    )


def render_dashboard(results, focal, shares):
    compute_capacity = [r for r in results["Q1"] if r["resource_type"] == "Compute"]
    capacity_map = sorted(((r["data_center"], r["allocated_vcpu"], r["free_vcpu"])
                          for r in compute_capacity), key=lambda row: -row[2])
    downtime = defaultdict(Counter)
    for row in results["Q4"]:
        downtime[row["month"]][row["event"]] += row["resource_hours"]
    posting = defaultdict(Counter)
    for row in results["Q7"]:
        for key in ("fees_usd", "credits_usd", "net_usd"):
            posting[row["posting_month"]][key] += round(row[key] * 100)
    invoice_total = defaultdict(list)
    for row in results["Q8"]:
        invoice_total[row["status"]].append(row)
    compute_usage = [r for r in results["Q6"] if r["service"] == "Compute"]
    variance_scale = max((abs(r["variance_pct"]) for r in compute_usage if r["variance_pct"] is not None),
                         default=0) or 1
    variance_rows = []
    for row in compute_usage:
        percent = row["variance_pct"]
        if percent is None:
            bar, label = "", "—"
        else:
            direction = "below" if percent < 0 else "above"
            bar = f"<i class='{direction}' style='width:{50 * abs(percent) / variance_scale:.3f}%'></i>"
            label = f"{percent:+.2f}%"
        variance_rows.append(f"<div class='bar-row'><span>{escape(row['month'])}</span>"
                             f"<div class='track variance' aria-hidden='true'>{bar}</div><small>{label}</small></div>")
    replacements = [r for r in results["Q5"] if r["client"] == "Atlas Labs"]
    total_vcpu = sum(r["free_vcpu"] for r in compute_capacity)
    failure_hours = sum(month["failed"] for month in downtime.values())
    net = sum(month["net_usd"] for month in posting.values()) / 100
    credits = sum(month["credits_usd"] for month in posting.values()) / 100
    month_totals = [{"month": month, **{k: v / 100 for k, v in totals.items()}}
                    for month, totals in sorted(posting.items())]

    sections = {
        "OPS_STATS": "".join((
            stat("Free compute capacity", f"{total_vcpu:,.0f}", "vCPUs · 9 data centers"),
            stat("Unfulfilled reservation items", str(len(results["Q3"])), "At the selected snapshot"),
            stat("Failure impact", f"{failure_hours:,.0f} h", "Resource-hours · May–October"),
        )),
        "CAPACITY": bars(capacity_map, "allocated", "free", "vCPU"),
        "DOWNTIME": bars([(month, counts["failed"], counts["maintenance"]) for month, counts in downtime.items()],
                         "failure", "maintenance", "h"),
        "RATIOS": html_table(results["Q2"], (("region", "Region"), ("resource_type", "Resource"),
                                           ("usable_assets", "Usable assets"), ("unavailable_assets", "Unavailable"),
                                           ("allocation_pct", "Allocated (%)"))),
        "SHORTFALLS": html_table(results["Q3"], (("client", "Client"), ("requested_location", "Location"),
                                                ("resource_type", "Resource"), ("requested", "Requested"),
                                                ("fulfilled", "Fulfilled"), ("shortfall", "Shortfall"))),
        "REPLACEMENTS": html_table(replacements, (("deployment", "Deployment"), ("resource_pairs", "Replacement"),
                                                   ("first_replacement_utc", "Start (UTC)"), ("reason", "Cause"))),
        "BILL_STATS": "".join((
            stat("Posted net charges", f"${net:,.2f}", "USD · May–October"),
            stat("Posted credits", f"−${abs(credits):,.2f}", "USD · May–October"),
            stat("Charges to review", str(len(results["Q9"])), "Draft reconciliation queue"),
        )),
        "USAGE": html_table(compute_usage, (("month", "Month"), ("paired_estimate", "Estimated"),
                                           ("paired_actual", "Actual"), ("variance_pct", "Variance (%)"))),
        "VARIANCE": "".join(variance_rows),
        "POSTING": html_table(month_totals, (("month", "Month"), ("fees_usd", "Fees"),
                                            ("credits_usd", "Credits"), ("net_usd", "Net"))),
        "INVOICE_SUMMARY": " · ".join(
            f'{status.title()} ({len(rows)}): ${sum(r["invoice_total_usd"] for r in rows):,.2f}'
            for status, rows in sorted(invoice_total.items(), reverse=True)
        ),
        "FOCAL_TEXT": (f'11 September, Compute: {focal["estimate"]:.0f} vCPU-hours estimated, '
                       f'{focal["actual"]:.0f} actual · Charge #{focal["charge_id"]}, '
                       f'${focal["charge_cents"] / 100:,.2f} before credit.'),
        "SHARES": html_table(shares, (("charge_type", "Line type"), ("payer_account", "Payer account"),
                                     ("invoice_id", "Invoice"), ("status", "Status"), ("share_usd", "Share (USD)"))),
        "REVIEW": html_table(results["Q9"], (("charge_id", "Charge"), ("charge_usd", "Charge (USD)"),
                                           ("allocated_usd", "Allocated"), ("difference_usd", "Difference"),
                                           ("issue", "Issue"))),
    }
    template = (Path(__file__).with_name("dashboard.html")).read_text(encoding="utf-8")
    return re.sub(r"@@([A-Z_]+)@@", lambda match: sections[match.group(1)], template)
