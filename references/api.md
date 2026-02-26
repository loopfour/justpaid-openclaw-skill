# JustPaid API Reference

Base URL: `https://api.justpaid.io/api/v1`

All requests require `Authorization: Bearer <API_KEY>` header.

## Table of Contents

1. [Customers](#customers)
2. [Invoices](#invoices)
3. [Payments](#payments)
4. [Contracts](#contracts)
5. [Templates](#templates)
6. [Usage / Metering](#usage--metering)
7. [Metrics](#metrics)

---

## Customers

### Create Customer

```
POST /customer/create
```

**Body:**
```json
{
  "name": "Acme Corp",
  "email": "billing@acme.com",
  "contact_name": "Jane Smith",
  "external_id": "CUST-001",
  "currency": "USD",
  "phone_number": "+14155551234",
  "tax_id": "12-3456789",
  "additional_emails": ["cfo@acme.com"],
  "billing_emails": ["ap@acme.com"],
  "billing_address": {
    "address_line1": "123 Main St",
    "address_line2": "Suite 100",
    "city": "San Francisco",
    "state": "CA",
    "zip": "94105",
    "country": "US"
  },
  "shipping_address": { ... }
}
```

Required: `name`. All other fields optional. `currency` defaults to `"USD"`.

**Response:** Customer object with `uuid`, all input fields.

### Get Customer

```
GET /customer/{customer_uuid}
```

**Response:** Full customer object.

### Update Customer

```
PATCH /customer/{customer_uuid}
```

**Body:** Same schema as create, all fields optional. Only include fields to update.

### Get Payment Methods

```
GET /customer/{customer_uuid}/payment-methods
```

**Response:**
```json
{
  "credit_cards": [
    {"brand": "visa", "last4": "4242", "expiration_date": "12/25"}
  ],
  "ach_accounts": [
    {"account_mask": "1234", "account_type": "checking", "account_name": "Primary", "institution_name": "Chase"}
  ]
}
```

---

## Invoices

### List Invoices

```
GET /invoice/?page=1&page_size=25
```

Supports pagination. Returns list of invoice objects with line items and customer details.

**Query params:** `page`, `page_size`

### Get Invoice

```
GET /invoice/{invoice_uuid}
```

**Response:** Full invoice object including `line_items[]`, `customer`, `file_url`, `payment_link`.

### Create Invoice

```
POST /invoice/
```

**Body:**
```json
{
  "customer_uuid": "123e4567-e89b-12d3-a456-426614174000",
  "invoice_number": "INV-2024-001",
  "invoice_date": "2024-03-21",
  "due_date": "2024-04-21",
  "currency": "USD",
  "description": "Monthly services",
  "service_start_date": "2024-03-01",
  "service_end_date": "2024-03-31",
  "notes": "Internal notes",
  "recipients": ["extra@email.com"],
  "invoice_status": "draft",
  "custom_fields": [{"field_name": "PO Number", "field_value": "PO-123"}],
  "line_items": [
    {
      "name": "Consulting",
      "unit_price": 150.00,
      "quantity": 10,
      "description": "10 hours of consulting",
      "tax_rate": 8.5,
      "tax_name": "Sales Tax",
      "discount_amount": 50.00,
      "service_start_date": "2024-03-01",
      "service_end_date": "2024-03-31",
      "display_order": 1
    }
  ]
}
```

Required: `customer_uuid`, `line_items` (at least 1). Each line item requires `name` and `unit_price`.

Status options: `draft`, `ready-to-send`, `sent`.

PDF is auto-generated on creation.

### Update Invoice

```
PUT /invoice/{invoice_uuid}
```

**Body:** All fields optional:
- `invoice_status`, `invoice_date`, `due_date`, `description`
- `service_start_date`, `service_end_date`, `notes`
- `recipients`, `custom_fields`

### Add Line Item

```
POST /invoice/{invoice_uuid}/line-items
```

**Body:** Same as line item in create. Required: `name`, `unit_price`.

### Get Line Item

```
GET /invoice/{invoice_uuid}/line-items/{line_item_uuid}
```

### Update Line Item

```
PUT /invoice/{invoice_uuid}/line-items/{line_item_uuid}
```

All fields optional. Updating `tax_rate` triggers amount recalculation.

### Delete Line Item

```
DELETE /invoice/{invoice_uuid}/line-items/{line_item_uuid}
```

### Download PDF

```
GET /invoice/{invoice_uuid}/pdf
```

**Response:**
```json
{
  "invoice_uuid": "...",
  "pdf_url": "https://...",
  "generated_at": "2024-03-21T10:00:00Z"
}
```

---

## Payments

### Create Payment

```
POST /payment/invoice_payment/create
```

Creates an invoice AND schedules payment in one call.

**Body:**
```json
{
  "customer_uuid": "...",
  "invoice": {
    "invoice_number": "INV-001",
    "amount": 1000.00,
    "currency": "USD",
    "invoice_date": "2024-03-21",
    "due_date": "2024-04-21"
  }
}
```

Payment is scheduled via ACH/Stripe by default.

### List Payments

```
GET /payment/invoice_payment?limit=25&offset=0
```

Uses `LimitOffsetPagination`. Only returns payments created via the external API.

### Get Payment

```
GET /payment/invoice_payment/{payment_uuid}
```

### Cancel Payment

```
POST /payment/invoice_payment/{payment_uuid}/cancel
```

Cannot cancel if status is already: cancelled, completed, processed, sent, or voided.

---

## Contracts

### Upload Contract PDF

```
POST /contract/upload
Content-Type: multipart/form-data
```

Upload a PDF for AI-powered extraction.

### List Contracts

```
GET /contract/?page=1&page_size=25
```

### Get Contract

```
GET /contract/{contract_id}
```

Returns contract with plan details and plan items.

### Get Contract Line Items

```
GET /contract/{contract_id}/line-items
```

---

## Templates

### Get Template

```
GET /template/{template_uuid}
```

### Create Contract from Template

```
POST /template/create-contract
```

Creates a new contract using a predefined template.

---

## Usage / Metering

### Ingest Events (Sync)

```
POST /usage/ingest
```

**Body:**
```json
{
  "events": [
    {
      "customer_id": "cust-uuid",
      "external_customer_id": "CUST-001",
      "event_name": "api_call",
      "idempotency_key": "unique-key-123",
      "timestamp": "2024-03-21T10:00:00Z",
      "properties": {"endpoint": "/api/v1/users", "method": "GET"}
    }
  ]
}
```

Each event requires `idempotency_key` for deduplication.

**Response:**
```json
{
  "info": {"created_events": 5, "duplicates": ["key-1"]},
  "errors": [{"idempotency_key": "key-2", "error": "Invalid customer"}]
}
```

### Ingest Events (Async Bulk)

```
POST /usage/ingest-async
```

Same body format. Returns a `job_id` for status tracking.

### Check Job Status

```
GET /usage/job_status/{job_id}
```

### Get Billable Items

```
GET /usage/items?customer_id={uuid}&external_customer_id={ext_id}
```

Both query params optional. Returns usage-based billable items with customer details.

### Billable Metrics

```
POST /usage/billable_metrics/   — Create
GET  /usage/billable_metrics/   — List
```

---

## Metrics

### MRR Report

```
GET /metrics/mrr?year=2026&months_ahead=3
```

**Query params:**
- `year` (int, 2000–2100) — defaults to current year
- `months_ahead` (int, 0–24) — months to forecast, default 0

**Response:** Monthly MRR breakdown for the requested year.

---

## Webhooks

Configured via dashboard (Settings → Webhooks). 11 event types:
- `invoice.created`, `invoice.updated`, `invoice.sent`, `invoice.paid`, `invoice.voided`
- `payment.received`, `payment.failed`
- `customer.created`, `customer.updated`
- `contract.created`, `contract.updated`

Each webhook includes a `signing_secret` for verification.

---

## Error Format

All errors follow this structure:

```json
{
  "error_code": "INVALID_INPUT",
  "detail": [
    {"type": "float_parsing", "message": "Input should be a valid number", "field": "invoice.amount"}
  ]
}
```

HTTP 404 errors:
```json
{"detail": "Customer with UUID xxx not found"}
```
