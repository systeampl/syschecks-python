#!/usr/bin/env bash
# Regenerate the Syschecks Python SDK from the curated OpenAPI spec.
#
#   1. openapi-python-client -> syschecks/_sdk   (typed HTTP core + models)
#   2. gen_facade.py         -> syschecks/resources/, client.py, __init__.py
#
# The spec itself is the source of truth and lives in syschecks-openapi.
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SPEC="${1:-$ROOT/../syschecks-openapi/syschecks-openapi.json}"

if [[ ! -f "$SPEC" ]]; then
    echo "spec not found: $SPEC" >&2
    exit 1
fi

echo ">> core: openapi-python-client -> syschecks/_sdk"
rm -rf "$ROOT/syschecks/_sdk"
( cd "$ROOT/syschecks" && \
  openapi-python-client generate \
    --path "$SPEC" \
    --config "$ROOT/scripts/opc-config.yaml" \
    --meta none --overwrite )

echo ">> facade: gen_facade.py -> syschecks/resources"
python3 "$ROOT/scripts/gen_facade.py"

echo ">> done"
