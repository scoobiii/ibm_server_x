# GOS3 Maintainer / Engineering Agent
# arquivo: tests/test_gos3_headers.py
# responsabilidade: testes unitários do validador GOS3
# agente: agent/llm
# papel: Quality Gate
# fase: pull-request-governance
# data: 2026-12-10
# hora: 16:00
# antes: ausência de testes do contrato GOS3
# depois: cenários válidos, ausentes e fora da janela testados
# base: main
# assinatura: GOS3 Maintainer / Engineering Agent · GOS3
# commit: pending
# @gos3-contract: 1
# @version: 1.0.0
# @resource: tests/test_gos3_headers.py
# @checksum: sha256:pending-ci
# @capability: unit-tests

import pathlib
import tempfile
import unittest

from scripts.verify_gos3_headers import REQUIRED, validate


def header():
    return "\n".join(f"# {field} test-value" for field in REQUIRED) + "\n"


class Gos3HeaderTests(unittest.TestCase):
    def test_accepts_complete_header(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = pathlib.Path(tmp) / "valid.sh"
            path.write_text(header() + "echo ok\n", encoding="utf-8")
            self.assertEqual(validate(path), (True, "VALID"))

    def test_rejects_missing_signature_field(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = pathlib.Path(tmp) / "missing.sh"
            content = "\n".join(f"# {f} test-value" for f in REQUIRED if f != "assinatura:")
            path.write_text(content + "\n", encoding="utf-8")
            ok, status = validate(path)
            self.assertFalse(ok)
            self.assertIn("assinatura:", status)

    def test_rejects_header_after_first_twenty_lines(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = pathlib.Path(tmp) / "late.sh"
            path.write_text("# filler\n" * 20 + header(), encoding="utf-8")
            ok, status = validate(path)
            self.assertFalse(ok)
            self.assertIn("MISSING_OR_MALFORMED", status)


if __name__ == "__main__":
    unittest.main()
