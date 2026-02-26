# Example: Invoice Creation Workflow

## Prompt

> "Create an invoice for Talkable — $15,000 for Phase 1 implementation, due in 30 days"

## What the Agent Does

1. **Search for the customer**
   ```bash
   # List customers to find Talkable
   curl -s "$JUSTPAID_API_URL/api/v1/customer/" \
     -H "Authorization: Bearer $JUSTPAID_TOKEN"
   ```
   Finds: `Talkable Inc` → UUID: `abc-123-...`

2. **Create the invoice**
   ```bash
   curl -s -X POST "$JUSTPAID_API_URL/api/v1/invoice/create" \
     -H "Authorization: Bearer $JUSTPAID_TOKEN" \
     -H "Content-Type: application/json" \
     -d '{
       "customer_uuid": "abc-123-...",
       "due_date": "2026-03-28",
       "invoice_date": "2026-02-26",
       "description": "Phase 1 Implementation",
       "line_items": [
         {
           "name": "Phase 1 — Platform Implementation",
           "unit_price": 15000.00,
           "quantity": 1,
           "description": "JustPaid platform setup, Salesforce integration, and configuration"
         }
       ]
     }'
   ```

3. **Confirm to user**
   ```
   ✅ Invoice created for Talkable Inc
   
   Invoice #: INV-2026-078
   Amount: $15,000.00
   Due: March 28, 2026
   Status: Draft
   
   PDF generated automatically. Ready to send when you approve.
   ```

## Milestone Billing Variant

> "Create milestone invoices for Talkable — Phase 1: $15K on signing, Phase 2: $10K on integration complete, Phase 3: $5K on go-live"

The agent creates three separate invoices with different due dates and descriptions, linked to the same customer and contract.
