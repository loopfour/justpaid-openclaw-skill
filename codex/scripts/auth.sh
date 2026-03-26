#!/bin/bash
# JustPaid API Authentication
# Sources JUSTPAID_TOKEN into the current shell

set -euo pipefail

: "${JUSTPAID_API_KEY:?JUSTPAID_API_KEY env var is required}"
: "${JUSTPAID_API_URL:=https://api.justpaid.io}"

echo "Authenticating with JustPaid API..."

RESPONSE=$(curl -s -X POST "$JUSTPAID_API_URL/api/v1/auth/token" \
  -H "Content-Type: application/json" \
  -d "{\"api_key\": \"$JUSTPAID_API_KEY\"}")

TOKEN=$(echo "$RESPONSE" | python3 -c "import sys,json; print(json.load(sys.stdin).get('token',''))" 2>/dev/null || echo "")

if [ -z "$TOKEN" ]; then
  echo "ERROR: Authentication failed. Response: $RESPONSE"
  return 1 2>/dev/null || exit 1
fi

export JUSTPAID_TOKEN="$TOKEN"
export JUSTPAID_API_URL
echo "Authenticated successfully. Token stored in \$JUSTPAID_TOKEN"
