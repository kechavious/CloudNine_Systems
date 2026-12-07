# CloudNine Systems presentation

Target runtime is five minutes, including a 75-second dashboard demo. The speaker assignments are suggested and follow the team's project responsibilities.

| Time | Slide | Speaker |
| --- | --- | --- |
| 0:00–0:25 | CloudNine Systems | Gordon Chau |
| 0:25–1:20 | What we built | Gordon Chau |
| 1:20–2:15 | Atlas Labs was one assignment short | Lujun Lyu |
| 2:15–3:10 | How two payers split a $60 charge | Yi Wang |
| 3:10–4:25 | A quick walk through the dashboard | Haochen Zhang, then Yi Wang |
| 4:25–5:00 | What we checked | Haochen Zhang |

## Speaking cues

**1. CloudNine Systems.** “Suppose a customer needs two machines in Ashburn and one fails. How would we find out what was missing, when it was fixed, and who should get the bill? We built a SQLite database and two dashboard views to answer that. We'll follow one example from our synthetic data.”

**2. What we built.** “A reservation says what the customer needs. An allocation records the machine we actually assigned and when. We keep that history so we can ask what was true at noon yesterday, even after we replace a machine. Billing follows usage through a charge to one or more invoice shares. This lets a sponsor pay part of a charge without changing which customer used the service.”

**3. Atlas Labs was one assignment short.** “Newark had more free compute capacity, but the reservation specifically required Ashburn. At the September 10 snapshot, Atlas Labs had one eligible assignment for two requested assets. When CMP-04 took over at midnight, the query stopped reporting a shortfall. That timestamp matters because an allocation counts from the moment it begins.”

**4. How two payers split a $60 charge.** “The estimate was 100 vCPU-hours. The corrected actual was 120. At 50 cents per vCPU-hour, that gives us a $60 charge before credit. Atlas Labs takes $36 and Northstar takes $24. The $6 credit follows the same split. You can trace both shares to the same underlying usage charge.”

**5. Dashboard demo.** Open the app before presenting. In Operations, spend about 35 seconds on the Ashburn shortfall and the CMP-01 to CMP-04 replacement. Switch to Billing and spend about 40 seconds showing the example's payer shares, then point to the reconciliation list. If the preview stalls, stay on slide 5 and use slides 3 and 4 to explain the same results.

**6. What we checked.** “We restored the export into a fresh SQLite database and compared the results of all nine queries. We also tested the boundary where the replacement starts and checked that an underallocated charge blocks invoice issuance. The same database records support both views.”

[Presentation PDF](../../submissions/final/Group4_Final_Presentation.pdf) · [Query evidence](../milestone2/Group4_Query_Evidence.md)
