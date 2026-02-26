# Example: Monthly Financial Health Check

This workflow shows how the JustPaid finance agent performs a monthly financial health check.

## Prompt

> "Give me a full financial health report for February 2026"

## What the Agent Does

1. **Gets MRR data**
   ```bash
   curl -s "$JUSTPAID_API_URL/api/v1/metrics/mrr?year=2026" \
     -H "Authorization: Bearer $JUSTPAID_TOKEN"
   ```

2. **Lists all invoices for the month**
   ```bash
   curl -s "$JUSTPAID_API_URL/api/v1/invoice/?page=1&page_size=100" \
     -H "Authorization: Bearer $JUSTPAID_TOKEN"
   ```
   Then filters by `invoice_date` within February 2026.

3. **Checks for overdue invoices**
   Filters invoice list by `status=sent` where `due_date < today`.

4. **Gets payment history**
   ```bash
   curl -s "$JUSTPAID_API_URL/api/v1/payment/invoice_payment?limit=100" \
     -H "Authorization: Bearer $JUSTPAID_TOKEN"
   ```

5. **Generates report**
   ```
   📊 February 2026 Financial Health Report
   
   MRR: $47,500 (+8.2% from January)
   Total Invoiced: $52,300 (23 invoices)
   Collected: $48,100 (92% collection rate)
   Outstanding: $4,200 (3 invoices overdue)
   
   ⚠️ Overdue Invoices:
   • INV-2026-045 — Acme Corp — $2,100 (15 days overdue)
   • INV-2026-051 — TechStart — $1,200 (8 days overdue)  
   • INV-2026-053 — DataFlow — $900 (3 days overdue)
   
   Recommendation: Send payment reminders for Acme Corp and TechStart.
   DataFlow is recent — monitor for 48h before escalating.
   ```

## Key Patterns

- Always format currency as `$X,XXX.XX`
- Flag overdue invoices proactively
- Compare to previous month for trends
- Provide actionable recommendations, not just data
