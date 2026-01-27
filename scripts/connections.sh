#!/usr/bin/env bash
# Configure Airflow connection for llmdp Postgres database
# Usage: source scripts/connections.sh

set -euo pipefail

: "${AIRFLOW_HOME:=${HOME}/airflow}"

# Connection parameters
CONN_ID="llmdp_postgres"
CONN_TYPE="postgres"
CONN_HOST="localhost"
CONN_PORT="5432"
CONN_SCHEMA="llmdp"
CONN_LOGIN="dp"
CONN_PASSWORD="dp"

# Export for CLI usage
export AIRFLOW_HOME

# Create/Update Airflow connection via CLI
airflow connections add "$CONN_ID" \
  --conn-type "$CONN_TYPE" \
  --conn-host "$CONN_HOST" \
  --conn-login "$CONN_LOGIN" \
  --conn-password "$CONN_PASSWORD" \
  --conn-port "$CONN_PORT" \
  --conn-schema "$CONN_SCHEMA"

echo "Created/updated Airflow connection: $CONN_ID"
