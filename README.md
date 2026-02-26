# JustPaid Finance Agent — OpenClaw Skill

A finance agent skill for [OpenClaw](https://openclaw.ai) that connects to the [JustPaid](https://justpaid.io) billing platform. Gives any AI agent full control over invoicing, payments, contracts, customer management, and financial reporting.

## What It Does

| Capability | Description |
|-----------|-------------|
| **Customer Management** | Create, update, search customers. View payment methods. |
| **Invoicing** | Create invoices with line items, track status (draft → sent → paid → void), download PDFs |
| **Payments** | Record payments, list history, cancel pending payments |
| **Contracts** | List contracts, view details, upload PDFs for AI parsing, create from templates |
| **Reports & Metrics** | MRR, revenue trends, outstanding AR, collection rates |
| **Usage Metering** | Ingest usage events, track billable metrics |

## Installation

```bash
openclaw skill install github:loopfour/justpaid-openclaw-skill
```

Or clone directly:

```bash
git clone https://github.com/loopfour/justpaid-openclaw-skill.git ~/.openclaw/skills/justpaid
```

## Setup

1. Get a JustPaid API key from your [JustPaid dashboard](https://app.justpaid.io) → Settings → API Keys

2. Set environment variables:
```bash
export JUSTPAID_API_KEY="your-api-key"
export JUSTPAID_API_URL="https://api.justpaid.io"  # optional, this is the default
```

3. The skill authenticates automatically via `scripts/auth.sh` on first use.

## Usage

Once installed, the skill is available to your OpenClaw agent. Just ask:

- *"What's our MRR this month?"*
- *"Create an invoice for Acme Corp — $5,000 for February consulting"*
- *"Who has overdue invoices?"*
- *"Show me payment history for the last 30 days"*
- *"Upload this contract PDF and extract the terms"*

The agent handles API authentication, pagination, error handling, and formatting automatically.

## Skill Structure

```
├── SKILL.md          # Agent instructions (personality, workflows, tool reference)
├── README.md         # This file
├── scripts/
│   ├── auth.sh       # API authentication helper
│   └── provision.py  # Sandbox provisioning (for managed deployments)
├── references/
│   └── api.md        # Full API reference (30+ endpoints)
├── examples/         # Example workflows (coming soon)
└── tools/            # Custom tool definitions (coming soon)
```

## API Coverage

Currently supports **30 endpoints** across 7 domains:

- **Customers** — CRUD + payment methods
- **Invoices** — CRUD + line items + PDF + status management
- **Payments** — create, list, get, cancel
- **Contracts** — list, detail, line items, upload, create from template
- **Templates** — get, create contract
- **Usage/Metering** — sync/async ingest, job status, billable metrics
- **Metrics** — MRR report

Additional endpoints (schedules, reminders, reports, analytics) are in development.

## Requirements

- [OpenClaw](https://openclaw.ai) v0.40+
- JustPaid API key (contact [sales@justpaid.io](mailto:sales@justpaid.io) or sign up at [justpaid.io](https://justpaid.io))

## License

MIT

## Links

- [JustPaid](https://justpaid.io) — B2B billing platform
- [OpenClaw](https://openclaw.ai) — AI agent framework
- [ClaWHub](https://clawhub.com) — OpenClaw skill marketplace
