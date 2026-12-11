#!/usr/bin/env bash
# Regenerate the Syschecks Python SDK from the curated OpenAPI spec.
#
#   1. openapi-python-client -> syschecks/_sdk   (typed HTTP core + models)
#   2. gen_facade.py         -> syschecks/resources/, client.py, __init__.py
#
# The spec itself is the source of truth in healtchecks/tools/openapi/syschecks-openapi.json.
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SPEC="${1:-$ROOT/../healtchecks/tools/openapi/syschecks-openapi.json}"

if [[ ! -f "$SPEC" ]]; then
    echo "spec not found: $SPEC" >&2
    exit 1
fi

# Generator is PINNED. 0.29.1 switched enums to `StrEnum`, which needs Python
# 3.11 while this package declares requires-python >=3.10 -- regenerating with
# it silently breaks Python 3.10 consumers.
readonly OPC_VERSION="0.29.0"
have="$(openapi-python-client --version 2>/dev/null | awk '{print $NF}')"
if [[ "$have" != "$OPC_VERSION" ]]; then
    echo "openapi-python-client $OPC_VERSION required, found ${have:-none}" >&2
    echo "  pip install openapi-python-client==$OPC_VERSION" >&2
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
