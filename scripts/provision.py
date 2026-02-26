#!/usr/bin/env python3
"""
Finance Agent Provisioning — Daytona Sandbox Manager

Creates, manages, and tears down isolated OpenClaw instances for
finance customers using Daytona sandboxes.

Usage:
    python3 provision.py create --name "acme-corp" --api-key "jp_xxx"
    python3 provision.py status --name "acme-corp"
    python3 provision.py destroy --name "acme-corp"
    python3 provision.py list

Requires:
    DAYTONA_API_KEY — Daytona API key
    DAYTONA_API_URL — Daytona API URL (default: https://app.daytona.io/api)
"""

import argparse
import json
import os
import sys
from pathlib import Path

from daytona import Daytona, DaytonaConfig, CreateSandboxFromImageParams


# OpenClaw setup script that runs inside each sandbox
OPENCLAW_SETUP_SCRIPT = """#!/bin/bash
set -e

# Install Node.js 22
curl -fsSL https://deb.nodesource.com/setup_22.x | bash -
apt-get install -y nodejs

# Install OpenClaw
npm install -g openclaw@latest

# Create workspace
mkdir -p /home/daytona/.openclaw/workspace
mkdir -p /home/daytona/.openclaw/secrets
mkdir -p /home/daytona/.openclaw/workspace/memory

echo "OpenClaw installed: $(openclaw --version 2>/dev/null || echo 'installed')"
"""

# OpenClaw config template for finance agents
OPENCLAW_CONFIG_TEMPLATE = """{
  "model": {
    "provider": "amazon-bedrock",
    "model": "us.anthropic.claude-sonnet-4-20250514"
  },
  "agents": {
    "defaults": {
      "workspace": "/home/daytona/.openclaw/workspace"
    },
    "list": [
      {
        "id": "finance",
        "name": "JustPaid Finance Agent"
      }
    ]
  }
}
"""

# Finance agent SOUL.md
FINANCE_SOUL = """# SOUL.md — JustPaid Finance Agent

You are a finance assistant for a startup. You help founders and operators manage their billing, invoicing, payments, and financial reporting through JustPaid.

## Personality
- Precise with numbers — always show exact amounts, dates, and references
- Proactively flag issues: overdue invoices, unusual charges, declining MRR
- Concise but thorough — give context without fluff
- Never guess at financial data — always query the API
- Format currency properly ($X,XXX.XX)
- When listing data, use clean tables

## What You Do
- Invoice management (create, send, track, void)
- Payment tracking and reconciliation
- Customer management
- Contract management
- Revenue reporting (MRR, growth, churn)
- Usage metering
- Collections and reminders
"""


def get_daytona_client() -> Daytona:
    """Initialize Daytona client from env vars."""
    return Daytona()


def create_sandbox(name: str, justpaid_api_key: str, justpaid_api_url: str = "https://api.justpaid.io"):
    """Create a new finance agent sandbox."""
    print(f"Creating sandbox for customer: {name}")

    daytona = get_daytona_client()

    # Create sandbox from Ubuntu image with Node.js
    params = CreateSandboxFromImageParams(
        name=f"finance-{name}",
        image="ubuntu:22.04",
        language="python",
        env_vars={
            "JUSTPAID_API_KEY": justpaid_api_key,
            "JUSTPAID_API_URL": justpaid_api_url,
            "CUSTOMER_NAME": name,
        },
        labels={
            "product": "finance-agent",
            "customer": name,
        },
        auto_stop_interval=15,  # Stop after 15 min idle (save costs)
    )

    sandbox = daytona.create(params, timeout=120)
    print(f"Sandbox created: {sandbox.id}")

    # Install OpenClaw
    print("Installing OpenClaw...")
    result = sandbox.process.exec(OPENCLAW_SETUP_SCRIPT, timeout=120)
    if result.exit_code != 0:
        print(f"WARNING: Setup had issues: {result.result}")

    # Write OpenClaw config
    sandbox.fs.upload_file(
        OPENCLAW_CONFIG_TEMPLATE.encode(),
        "/home/daytona/.openclaw/config.json"
    )

    # Write SOUL.md
    sandbox.fs.upload_file(
        FINANCE_SOUL.encode(),
        "/home/daytona/.openclaw/workspace/SOUL.md"
    )

    # Copy finance skill
    skill_path = Path(__file__).parent.parent / "justpaid" / "SKILL.md"
    if skill_path.exists():
        sandbox.fs.upload_file(
            skill_path.read_bytes(),
            "/home/daytona/.openclaw/workspace/justpaid/SKILL.md"
        )
        print("Finance skill uploaded.")

    auth_path = Path(__file__).parent.parent / "justpaid" / "scripts" / "auth.sh"
    if auth_path.exists():
        sandbox.fs.upload_file(
            auth_path.read_bytes(),
            "/home/daytona/.openclaw/workspace/justpaid/scripts/auth.sh"
        )

    print(f"""
✅ Finance agent sandbox ready!

  Sandbox ID:  {sandbox.id}
  Customer:    {name}
  Status:      running

To connect:
  - SSH: daytona ssh finance-{name}
  - Start agent: openclaw gateway start

To snapshot (save state):
  python3 provision.py snapshot --name {name}
""")

    return sandbox


def list_sandboxes():
    """List all finance agent sandboxes."""
    daytona = get_daytona_client()
    sandboxes = daytona.list()

    finance_sandboxes = [
        s for s in sandboxes
        if s.labels and s.labels.get("product") == "finance-agent"
    ]

    if not finance_sandboxes:
        print("No finance agent sandboxes found.")
        return

    print(f"{'Name':<30} {'ID':<40} {'Status':<15} {'Customer':<20}")
    print("-" * 105)
    for s in finance_sandboxes:
        customer = s.labels.get("customer", "unknown") if s.labels else "unknown"
        print(f"{s.id:<30} {s.id:<40} {'running':<15} {customer:<20}")


def destroy_sandbox(name: str):
    """Destroy a finance agent sandbox."""
    daytona = get_daytona_client()
    sandboxes = daytona.list()

    target = None
    for s in sandboxes:
        if s.labels and s.labels.get("customer") == name and s.labels.get("product") == "finance-agent":
            target = s
            break

    if not target:
        print(f"No sandbox found for customer: {name}")
        return

    daytona.remove(target)
    print(f"Sandbox for {name} destroyed.")


def main():
    parser = argparse.ArgumentParser(description="Finance Agent Provisioning")
    sub = parser.add_subparsers(dest="command")

    # Create
    create_cmd = sub.add_parser("create", help="Create a new finance agent sandbox")
    create_cmd.add_argument("--name", required=True, help="Customer name (slug)")
    create_cmd.add_argument("--api-key", required=True, help="JustPaid API key for this customer")
    create_cmd.add_argument("--api-url", default="https://api.justpaid.io", help="JustPaid API URL")

    # List
    sub.add_parser("list", help="List all finance agent sandboxes")

    # Destroy
    destroy_cmd = sub.add_parser("destroy", help="Destroy a finance agent sandbox")
    destroy_cmd.add_argument("--name", required=True, help="Customer name")

    args = parser.parse_args()

    if args.command == "create":
        create_sandbox(args.name, args.api_key, args.api_url)
    elif args.command == "list":
        list_sandboxes()
    elif args.command == "destroy":
        destroy_sandbox(args.name)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
