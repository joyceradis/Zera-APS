"""Testes offline do radar; nenhuma chamada de rede ou alteração de baselines."""
import hashlib
import io
import json
import sys
import tempfile
import unittest
import urllib.request
from pathlib import Path
from unittest.mock import Mock, patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import check_normative_sources as watch

PDF = b"%PDF-1.4\nsynthetic fixture; no real document"
URL = "https://www.gov.br/saude/example.pdf"


class Response(io.BytesIO):
    def __init__(self, body, mime="application/pdf", url=URL, **headers):
        super().__init__(body)
        self.headers = {"Content-Type": mime, **headers}
        self.url = url

    def geturl(self):
        return self.url

    def getcode(self):
        return 200


def source(body=PDF, tipo="pdf"):
    sha = hashlib.sha256(body).hexdigest() if tipo == "pdf" else None
    return watch.Source("TEST", tipo, URL, sha, "2026-11-02" if sha else None)


def opener(body=PDF, **kwargs):
    result = Mock()
    result.open.return_value = Response(body, **kwargs)
    return result


class NormativeWatchTests(unittest.TestCase):
    def test_real_manifest_only_reads_local_historical_hashes(self):
        sources = watch.load_sources()
        watch.verify_historical_baselines(sources)
        self.assertEqual(len(sources), 10)
        self.assertEqual({s.id for s in sources if s.tipo == "pdf"}, {"C3", "C4", "C5", "C7", "NT8-2026"})

    def test_manifest_rejects_duplicate(self):
        item = {"id": "DUP", "tipo": "html", "url": "https://www.gov.br/saude/page"}
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "manifest.json"
            path.write_text(json.dumps({"fontes": [item, item]}))
            with self.assertRaises(ValueError):
                watch.load_sources(path)

    def test_rejects_insecure_or_non_official_urls(self):
        for value in (
            "http://www.gov.br/saude/test",
            "https://www.gov.br.evil.test/saude/test",
            "https://www.gov.br@evil.test/saude/test",
            "https://secret@www.gov.br/saude/test",
            "https://www.gov.br:444/saude/test",
            "https://www.gov.br/outra-area/test",
            "https://127.0.0.1/saude/test",
            "https://www.gov.br/saude/test\r\nanything",
        ):
            with self.subTest(value=value), self.assertRaises(watch.UnsafeURL):
                watch.validate_url(value)

    def test_redirection_validates_before_request(self):
        handler = watch.OfficialRedirect()
        request = urllib.request.Request(URL)
        redirect = handler.redirect_request(request, None, 302, "Found", {}, "/saude/next.pdf")
        self.assertEqual(redirect.full_url, "https://www.gov.br/saude/next.pdf")
        for target in ("http://www.gov.br/saude/example.pdf", "https://example.org/test"):
            with self.subTest(target=target), self.assertRaises(watch.UnsafeURL):
                handler.redirect_request(request, None, 302, "Found", {}, target)

    def test_identical_pdf_uses_timeout_and_read_only_get(self):
        connector = opener()
        result = watch.check_source(source(), connector)
        self.assertEqual(result.status, "HASH_IDENTICO")
        self.assertFalse(result.requires_attention)
        request = connector.open.call_args.args[0]
        self.assertEqual(request.get_method(), "GET")
        self.assertEqual(connector.open.call_args.kwargs["timeout"], watch.SOCKET_TIMEOUT)
        self.assertFalse(request.has_header("Authorization"))

    def test_changed_pdf_is_attention_not_automatic_update(self):
        baseline = source()
        result = watch.check_source(baseline, opener(PDF + b"changed"))
        self.assertEqual(result.status, "HASH_DIVERGENTE")
        self.assertTrue(result.requires_attention)
        self.assertNotEqual(result.digest, baseline.sha256)
        self.assertEqual(baseline.sha256, hashlib.sha256(PDF).hexdigest())

    def test_html_does_not_assert_vigency(self):
        result = watch.check_source(source(tipo="html"), opener(b"<html>test</html>", mime="text/html"))
        self.assertEqual(result.status, "DISPONIVEL_REVISAO_HUMANA")
        self.assertIsNone(result.digest)
        self.assertIn("vigência", result.detail)
        self.assertFalse(result.requires_attention)

    def test_pdf_mime_mismatch_is_alert(self):
        result = watch.check_source(source(), opener(b"<html>error</html>", mime="text/html"))
        self.assertEqual(result.status, "INDISPONIVEL")
        self.assertTrue(result.requires_attention)

    def test_final_url_checked_even_if_connector_is_substituted(self):
        result = watch.check_source(source(), opener(url="https://evil.test/file.pdf"))
        self.assertEqual(result.status, "INDISPONIVEL")

    def test_maximum_bytes_and_content_length(self):
        with patch.object(watch, "MAX_BYTES", 8):
            for kwargs in ({}, {"Content-Length": "100"}):
                with self.subTest(kwargs=kwargs):
                    result = watch.check_source(source(), opener(**kwargs))
                    self.assertEqual(result.status, "INDISPONIVEL")
                    self.assertIn("tamanho", result.detail)

    def test_transport_timeout_yields_attention(self):
        connector = Mock()
        connector.open.side_effect = TimeoutError()
        result = watch.check_source(source(), connector)
        self.assertEqual(result.status, "INDISPONIVEL")
        self.assertTrue(result.requires_attention)

    def test_no_remote_body_in_summary_and_indeterminate_is_explicit(self):
        result = watch.check_source(source(tipo="html"), opener(b"<html>UNTRUSTED BODY</html>", mime="text/html"))
        failed = watch.Result(source(), "INDISPONIVEL", "Sem resposta.")
        data = watch.render_summary([result, failed])
        self.assertNotIn("UNTRUSTED BODY", data)
        self.assertIn("Alertas técnicos: 1", data)
        self.assertIn("não demonstram vigência", data)

    def test_changed_historical_baseline_detected(self):
        sources = watch.load_sources()
        modified = [watch.Source(s.id, s.tipo, s.url, "0" * 64, s.data_baseline) if s.id == "C3" else s for s in sources]
        with self.assertRaises(ValueError):
            watch.verify_historical_baselines(modified)


if __name__ == "__main__":
    unittest.main(verbosity=2)
