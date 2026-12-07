"""SQLite access and queries shared by the dashboard and database build."""

from pathlib import Path
import re
import sqlite3

ROOT = Path(__file__).resolve().parents[1]
SQL = ROOT / "database/sql"
EXPORT = ROOT / "database/export/Group4_Initial_Export.sql"
ATLAS = "Atlas Analytics / September"
PARAMS = {
    "as_of": "2026-09-10 12:00:00",
    "from_utc": "2026-05-01 00:00:00",
    "to_utc": "2026-11-01 00:00:00",
}

FOCAL_USAGE = """
SELECT c.chargeId AS charge_id, e.quantity AS estimate, u.quantity AS actual,
       s.billingUnit AS unit, rate.unitPrice AS rate_cents, c.amount AS charge_cents
FROM deployment d
JOIN deployment_service ds USING (deploymentId)
JOIN service s USING (serviceId)
JOIN usage_record u USING (deploymentServiceId)
JOIN usage_record e ON e.deploymentServiceId = u.deploymentServiceId
    AND e.allocationId = u.allocationId AND e.periodStart = u.periodStart
    AND e.periodEnd = u.periodEnd AND e.recordType = 'estimate'
JOIN charge c ON c.usageId = u.usageId
JOIN service_rate rate USING (serviceRateId)
WHERE d.name = ? AND u.recordType = 'actual' AND s.name = 'Compute'
  AND u.periodStart = '2026-09-11 00:00:00'
  AND NOT EXISTS (SELECT 1 FROM usage_record n WHERE n.supersedesUsageId = u.usageId)
  AND NOT EXISTS (SELECT 1 FROM usage_record n WHERE n.supersedesUsageId = e.usageId);
"""

FOCAL_SHARES = """
SELECT c.chargeType AS charge_type, c.chargeId AS charge_id, consuming.name AS consumer,
       payer.name AS payer_account, i.invoiceId AS invoice_id, i.status,
       cs.allocatedAmount / 100.0 AS share_usd
FROM charge_share cs
JOIN charge c USING (chargeId)
JOIN invoice i USING (invoiceId)
JOIN billing_account payer USING (billingAccountId)
JOIN charge root ON root.chargeId = coalesce(c.adjustmentOfChargeId, c.chargeId)
JOIN usage_record u ON u.usageId = root.usageId
JOIN deployment_service ds ON ds.deploymentServiceId = u.deploymentServiceId
JOIN deployment d USING (deploymentId)
JOIN reservation r USING (reservationId)
JOIN client consuming USING (clientId)
WHERE root.chargeId = ?
ORDER BY c.chargeId, payer.name;
"""


def connection():
    db = sqlite3.connect(":memory:")
    db.row_factory = sqlite3.Row
    db.execute("PRAGMA foreign_keys = ON")
    return db


def queries():
    source = (SQL / "03_queries.sql").read_text()
    sections = re.split(r"^-- (Q\d+) \| (.+)\n", source, flags=re.M)
    return {
        sections[i]: (sections[i + 1], sections[i + 2].strip())
        for i in range(1, len(sections), 3)
    }


def query_all(db, statements, **filters):
    return {
        key: db.execute(sql, PARAMS | filters).fetchall()
        for key, (_, sql) in statements.items()
    }
