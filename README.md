# JustPaid Finance Agent — Use JustPaid Anywhere

A finance agent skill for AI coding assistants that connects to the [JustPaid](https://justpaid.io) billing platform. Gives any AI agent full control over invoicing, payments, contracts, customer management, and financial reporting.

Works with **Claude Code**, **OpenAI Codex**, and **OpenClaw**.

## What It Does

| Capability | Description |
|-----------|-------------|
| **Customer Management** | Create, update, search customers. View payment methods. |
| **Invoicing** | Create invoices with line items, track status (draft → sent → paid → void), download PDFs |
| **Payments** | Record payments, list history, cancel pending payments |
| **Contracts** | List contracts, view details, upload PDFs for AI parsing, create from templates |
| **Reports & Metrics** | MRR, revenue trends, outstanding AR, collection rates |
| **Usage Metering** | Ingest usage events, track billable metrics |

---

## 🚀 Use JustPaid Anywhere

### Prerequisites

1. Get a JustPaid API key from your [JustPaid dashboard](https://app.justpaid.io) → Settings → API Keys
2. Set environment variables:
```bash
export JUSTPAID_API_KEY="your-api-key"
export JUSTPAID_API_URL="https://api.justpaid.io"  # optional, this is the default
```

---

### 🤖 Claude Code

Copy the skill into your Claude Code skills directory:

```bash
# Option A: Clone and copy
git clone https://github.com/loopfour/justpaid-openclaw-skill.git /tmp/justpaid-skill
cp -r /tmp/justpaid-skill/claude-code/.claude ~/.claude

# Option B: Copy just the skill folder (if you already have the repo)
cp -r claude-code/.claude/skills/justpaid ~/.claude/skills/justpaid
```

The skill auto-triggers when you ask Claude Code about billing, invoices, payments, revenue, MRR, customers, contracts, or financial reporting.

**Try it:**
```
> What's our MRR this month?
> Create an invoice for Acme Corp — $5,000 for February consulting
> Who has overdue invoices?
```

---

### 🧠 OpenAI Codex

Copy the AGENTS.md file to your Codex config directory:

```bash
# Option A: Clone and copy
git clone https://github.com/loopfour/justpaid-openclaw-skill.git /tmp/justpaid-skill
mkdir -p ~/.codex
cp /tmp/justpaid-skill/codex/AGENTS.md ~/.codex/AGENTS.md
cp -r /tmp/justpaid-skill/codex/scripts ~/.codex/scripts

# Option B: Copy from existing clone
mkdir -p ~/.codex
cp codex/AGENTS.md ~/.codex/AGENTS.md
cp -r codex/scripts ~/.codex/scripts
```

Codex reads AGENTS.md automatically on every run. The JustPaid API reference and working agreements are embedded directly.

**Try it:**
```
> Show me payment history for the last 30 days
> Upload this contract PDF and extract the terms
> Give me a full financial health report for February
```

---

### 🐾 OpenClaw

Install via the OpenClaw skill registry:

```bash
openclaw skill install github:loopfour/justpaid-openclaw-skill
```

Or clone directly:

```bash
git clone https://github.com/loopfour/justpaid-openclaw-skill.git ~/.openclaw/skills/justpaid
```

The skill is automatically available to your OpenClaw agent once installed.

**Try it:**
```
> What's our MRR this month?
> Create an invoice for Acme Corp — $5,000 for February consulting
> Who has overdue invoices?
```

---

## Skill Structure

```
├── README.md                          # This file
├── SKILL.md                           # OpenClaw skill format
├── claude-code/                       # Claude Code integration
│   └── .claude/
│       └── skills/
│           └── justpaid/
│               ├── SKILL.md           # Claude Code format (YAML frontmatter)
│               └── scripts/
│                   └── auth.sh        # Auth script
├── codex/                             # OpenAI Codex integration
│   ├── AGENTS.md                      # Codex instructions format
│   └── scripts/
│       └── auth.sh                    # Auth script
├── references/
│   └── api.md                         # Shared API reference (30+ endpoints)
├── scripts/
│   ├── auth.sh                        # API authentication helper
│   └── provision.py                   # Sandbox provisioning
├── examples/
│   ├── invoice-creation.md            # Invoice creation workflow
│   └── financial-health-check.md      # Monthly health check workflow
└── LICENSE
```

## API Coverage

Currently supports **30+ endpoints** across 7 domains:

- **Customers** — CRUD + payment methods
- **Invoices** — CRUD + line items + PDF + status management
- **Payments** — create, list, get, cancel
- **Contracts** — list, detail, line items, upload, create from template
- **Templates** — get, create contract
- **Usage/Metering** — sync/async ingest, job status, billable metrics
- **Metrics** — MRR report with forecasting

## Examples

See the [`examples/`](examples/) directory for detailed workflow walkthroughs:
- [Invoice Creation](examples/invoice-creation.md) — Creating invoices with line items, milestone billing
- [Financial Health Check](examples/financial-health-check.md) — Monthly reporting and overdue tracking

## Requirements

- **Claude Code**: Claude Code with skills support
- **OpenAI Codex**: Codex CLI or Codex in IDE
- **OpenClaw**: [OpenClaw](https://openclaw.ai) v0.40+
- **JustPaid API key**: Sign up at [justpaid.io](https://justpaid.io) or contact [sales@justpaid.io](mailto:sales@justpaid.io)

## License

MIT

## Links

- [JustPaid](https://justpaid.io) — B2B billing platform
- [OpenClaw](https://openclaw.ai) — AI agent framework
- [Claude Code](https://docs.anthropic.com/en/docs/claude-code) — Anthropic's coding assistant
- [OpenAI Codex](https://openai.com/codex) — OpenAI's coding agent
