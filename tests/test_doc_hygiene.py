"""Guard docs, generator templates, and package source against stale API URLs or token prefixes."""
from __future__ import annotations

import pathlib
import re

REPO_ROOT = pathlib.Path(__file__).resolve().parents[1]
SKIP_DIRS = {".git", ".venv", "__pycache__", "dist", "build", ".pytest_cache"}


def test_docs_use_canonical_host_and_pat_token_prefix():
    bad_host = "api." + "syschecks.com"
    bad_token_re = re.compile(r"\b" + "sk" + r"_")

    violations: list[str] = []
    for path in REPO_ROOT.rglob("*"):
        if not path.is_file():
            continue
        if any(part in SKIP_DIRS for part in path.relative_to(REPO_ROOT).parts):
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        rel = str(path.relative_to(REPO_ROOT))
        if bad_host in text:
            violations.append(f"{rel}: contains non-existent host {bad_host!r}")
        if bad_token_re.search(text):
            violations.append(f"{rel}: contains non-PAT token prefix")

    assert not violations, "Stale API host or token prefix found:\n" + "\n".join(violations)
