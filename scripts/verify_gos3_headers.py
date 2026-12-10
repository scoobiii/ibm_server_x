#!/usr/bin/env python3
# GOS3 Maintainer / Engineering Agent
# arquivo: scripts/verify_gos3_headers.py
# responsabilidade: validar contrato GOS3 nos arquivos alterados
# agente: agent/llm
# papel: Quality Gate
# fase: pull-request-governance
# data: 2026-12-10
# hora: 16:00
# antes: ausência de validação automática de cabeçalhos
# depois: verificação fail-closed de arquivos governados
# base: main
# assinatura: GOS3 Maintainer / Engineering Agent · GOS3
# commit: pending
# @gos3-contract: 1
# @version: 1.0.0
# @resource: scripts/verify_gos3_headers.py
# @checksum: sha256:pending-ci
# @capability: static-governance-validation

from __future__ import annotations

import argparse
import pathlib
import sys

REQUIRED = (
    "GOS3 Maintainer",
    "arquivo:",
    "responsabilidade:",
    "agente:",
    "papel:",
    "fase:",
    "data:",
    "hora:",
    "antes:",
    "depois:",
    "base:",
    "assinatura:",
    "commit:",
    "@gos3-contract:",
    "@version:",
    "@resource:",
    "@checksum:",
    "@capability:",
)
HEADER_LINES = 20
EXCLUDED_PARTS = {".git", "__pycache__"}
EXCLUDED_NAMES = {".DS_Store"}


def validate(path: pathlib.Path) -> tuple[bool, str]:
    try:
        lines = path.read_text(encoding="utf-8").splitlines()
    except (OSError, UnicodeError) as exc:
        return False, f"UNREADABLE: {exc}"
    header = "\n".join(lines[:HEADER_LINES])
    missing = [field for field in REQUIRED if field not in header]
    if missing:
        return False, "MISSING_OR_MALFORMED: " + ", ".join(missing)
    if "pending-ci" not in header and "sha256:" not in header:
        return False, "MALFORMED: checksum declaration absent"
    return True, "VALID"


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate GOS3 headers in changed files.")
    parser.add_argument("files", nargs="*", help="Explicit paths; defaults to tracked files.")
    args = parser.parse_args()
    paths = [pathlib.Path(p) for p in args.files] if args.files else [
        p for p in pathlib.Path(".").rglob("*")
        if p.is_file() and not (EXCLUDED_PARTS & set(p.parts))
        and p.name not in EXCLUDED_NAMES
    ]
    failed = False
    for path in paths:
        if not path.is_file():
            print(f"FAIL {path}: file does not exist")
            failed = True
            continue
        ok, status = validate(path)
        print(f'{"PASS" if ok else "FAIL"} {path}: {status}')
        failed |= not ok
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
