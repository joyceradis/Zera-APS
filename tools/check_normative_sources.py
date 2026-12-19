#!/usr/bin/env python3
"""Radar somente leitura para documentos oficiais. Não afirma vigência normativa."""

from __future__ import annotations

import hashlib
import json
import os
import re
import signal
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
from contextlib import contextmanager
from dataclasses import dataclass
from datetime import date, datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "data/fontes-monitoradas.json"
REVIEW_DOC = ROOT / "docs/REVISAO-FONTES-2026-11-02.md"
# Lista fechada de hosts e prefixos oficiais. Nenhuma URL é extraída de respostas.
OFFICIAL_PATHS = {
    "www.gov.br": "/saude/",
    "gov.br": "/saude/",
    "bvsms.saude.gov.br": "/bvs/saudelegis/",
    "sisaps.saude.gov.br": "/sistemas/esusaps/",
}
MAX_BYTES = 8 * 1024 * 1024
MAX_SOURCES = 15
SOCKET_TIMEOUT = 8
SOURCE_TIMEOUT = 18
TOTAL_TIMEOUT = 210
CHUNK_BYTES = 64 * 1024
ID_PATTERN = re.compile(r"[A-Z0-9][A-Z0-9-]{0,39}")
SHA_PATTERN = re.compile(r"[a-f0-9]{64}")


class UnsafeURL(ValueError):
    """Local ou protocolo inesperado."""


class LimitExceeded(RuntimeError):
    """Limite técnico atingido."""


class InvalidResponse(RuntimeError):
    """A resposta não tem o formato ou integridade de transporte esperado."""


@dataclass(frozen=True)
class Source:
    id: str
    tipo: str
    url: str
    sha256: str | None = None
    data_baseline: str | None = None


@dataclass(frozen=True)
class Fetched:
    body: bytes
    mime: str


@dataclass(frozen=True)
class Result:
    source: Source
    status: str
    detail: str
    digest: str | None = None

    @property
    def requires_attention(self) -> bool:
        return self.status in {"HASH_DIVERGENTE", "INDISPONIVEL", "NAO_VERIFICADO"}


def validate_url(url: str) -> None:
    """Autoriza somente HTTPS oficial, também durante cada redirecionamento."""
    if not isinstance(url, str) or any(ord(c) <= 32 for c in url) or "\\" in url:
        raise UnsafeURL("URL rejeitada")
    try:
        parsed = urllib.parse.urlsplit(url)
        host = parsed.hostname
        port = parsed.port
    except ValueError as exc:
        raise UnsafeURL("URL rejeitada") from exc
    if (
        parsed.scheme != "https"
        or host not in OFFICIAL_PATHS
        or parsed.username is not None
        or parsed.password is not None
        or port not in {None, 443}
        or not parsed.path.startswith(OFFICIAL_PATHS[host])
        or parsed.fragment
    ):
        raise UnsafeURL("URL fora da lista oficial")


class OfficialRedirect(urllib.request.HTTPRedirectHandler):
    max_redirections = 3
    max_repeats = 1

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        target = urllib.parse.urljoin(req.full_url, newurl)
        validate_url(target)
        return super().redirect_request(req, fp, code, msg, headers, target)


def load_sources(path: Path = MANIFEST) -> list[Source]:
    manifest = json.loads(path.read_text(encoding="utf-8"))
    entries = manifest.get("fontes")
    if not isinstance(entries, list) or not 1 <= len(entries) <= MAX_SOURCES:
        raise ValueError("Quantidade inválida de fontes")
    sources = []
    seen = set()
    for item in entries:
        if not isinstance(item, dict):
            raise ValueError("Fonte inválida")
        source = Source(**item)
        if not isinstance(source.id, str) or not ID_PATTERN.fullmatch(source.id) or source.id in seen:
            raise ValueError("ID de fonte inválido ou duplicado")
        validate_url(source.url)
        if source.tipo == "pdf":
            if not isinstance(source.sha256, str) or not SHA_PATTERN.fullmatch(source.sha256):
                raise ValueError("PDF sem SHA-256 histórico válido")
            if not isinstance(source.data_baseline, str):
                raise ValueError("PDF sem data de baseline")
            date.fromisoformat(source.data_baseline)
        elif source.tipo == "html":
            if source.sha256 is not None or source.data_baseline is not None:
                raise ValueError("HTML dinâmico não deve ter comparação binária")
        else:
            raise ValueError("Tipo de fonte desconhecido")
        seen.add(source.id)
        sources.append(source)
    return sources


def verify_historical_baselines(sources: list[Source], review: Path = REVIEW_DOC) -> None:
    """Detecta alteração ou remoção acidental do conjunto de hashes documentados."""
    reference = review.read_text(encoding="utf-8")
    expected = {
        ("NT8-2026" if label == "NT8" else label): digest
        for label, digest in re.findall(r"^(C[3457]|NT8): ([a-f0-9]{64})$", reference, re.MULTILINE)
    }
    if set(expected) != {"C3", "C4", "C5", "C7", "NT8-2026"}:
        raise ValueError("Registro histórico incompleto; revisão humana necessária")
    actual = {source.id: source.sha256 for source in sources if source.tipo == "pdf"}
    # São permitidas fontes adicionais, mas as baselines históricas não podem ser revistas por este monitor.
    if any(actual.get(key) != digest for key, digest in expected.items()):
        raise ValueError("Hashes históricos divergentes; revisão humana necessária")


@contextmanager
def wall_clock_limit(seconds: int):
    """Limite rígido no runner Linux; timeout de socket/deadline também valem fora dele."""
    if not hasattr(signal, "setitimer") or threading.current_thread() is not threading.main_thread():
        yield
        return
    # Não interferir em outro temporizador já instalado pelo chamador.
    if signal.getitimer(signal.ITIMER_REAL)[0] > 0:
        yield
        return

    def alarm(_signum, _frame):
        raise LimitExceeded("Prazo máximo por fonte atingido")

    old = signal.signal(signal.SIGALRM, alarm)
    signal.setitimer(signal.ITIMER_REAL, seconds)
    try:
        yield
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
        signal.signal(signal.SIGALRM, old)


def fetch(source: Source, opener: Any = None) -> Fetched:
    validate_url(source.url)
    if opener is None:
        # Não herda proxies, cookies, tokens, cabeçalhos de autenticação ou credenciais.
        # HTTPSHandler usa a validação TLS padrão da biblioteca.
        opener = urllib.request.build_opener(urllib.request.ProxyHandler({}), OfficialRedirect())
    req = urllib.request.Request(
        source.url,
        headers={
            "User-Agent": "ZeraAPS-NormativeWatch/1.0",
            "Accept": "application/pdf" if source.tipo == "pdf" else "text/html,application/xhtml+xml",
            "Accept-Encoding": "identity",
        },
        method="GET",
    )
    deadline = time.monotonic() + SOURCE_TIMEOUT
    with wall_clock_limit(SOURCE_TIMEOUT):
        with opener.open(req, timeout=SOCKET_TIMEOUT) as response:
            validate_url(response.geturl())
            if response.getcode() != 200:
                raise InvalidResponse("Resposta HTTP não é 200")
            if response.headers.get("Content-Encoding", "identity").lower() not in {"", "identity"}:
                raise InvalidResponse("Codificação de transporte inesperada")
            length = response.headers.get("Content-Length")
            if length is not None:
                try:
                    length = int(length)
                except ValueError as exc:
                    raise InvalidResponse("Content-Length inválido") from exc
                if not 0 <= length <= MAX_BYTES:
                    raise LimitExceeded("Limite de tamanho atingido")
            mime = response.headers.get("Content-Type", "").split(";", 1)[0].strip().lower()
            data = bytearray()
            while True:
                if time.monotonic() > deadline:
                    raise LimitExceeded("Prazo máximo por fonte atingido")
                block = response.read(min(CHUNK_BYTES, MAX_BYTES + 1 - len(data)))
                if not block:
                    break
                data.extend(block)
                if len(data) > MAX_BYTES:
                    raise LimitExceeded("Limite de tamanho atingido")
            if time.monotonic() > deadline:
                raise LimitExceeded("Prazo máximo por fonte atingido")
            if not data or (length is not None and len(data) != length):
                raise InvalidResponse("Resposta vazia ou incompleta")
            return Fetched(bytes(data), mime)


def check_source(source: Source, opener: Any = None) -> Result:
    try:
        payload = fetch(source, opener)
        if source.tipo == "pdf":
            if payload.mime not in {"application/pdf", "application/octet-stream"} or not payload.body.startswith(b"%PDF-"):
                raise InvalidResponse("URL não retornou PDF reconhecível")
            digest = hashlib.sha256(payload.body).hexdigest()
            if digest != source.sha256:
                return Result(source, "HASH_DIVERGENTE", "Bytes diferem da referência histórica; revisar documento e origem.", digest)
            return Result(source, "HASH_IDENTICO", "Bytes coincidem com a referência histórica; vigência não avaliada.", digest)
        if payload.mime not in {"text/html", "application/xhtml+xml"}:
            raise InvalidResponse("URL não retornou HTML reconhecível")
        return Result(source, "DISPONIVEL_REVISAO_HUMANA", "Resposta HTML 200 não confirma conteúdo, identidade documental ou vigência.")
    except urllib.error.HTTPError as exc:
        return Result(source, "INDISPONIVEL", f"Falha HTTP ({exc.code}); tentar novamente e revisar manualmente.")
    except (UnsafeURL, InvalidResponse, LimitExceeded) as exc:
        # Mensagens locais e fixas; nunca registrar conteúdo remoto ou URL de redirecionamento.
        return Result(source, "INDISPONIVEL", str(exc))
    except (OSError, urllib.error.URLError):
        return Result(source, "INDISPONIVEL", "Falha de rede, TLS ou tempo de espera; revisão manual necessária.")
    except Exception:
        # Por exemplo, truncamento de conexão (IncompleteRead) ou cabeçalhos inválidos.
        return Result(source, "INDISPONIVEL", "Falha inesperada de transporte; documento não verificado.")


def run_watch(sources: list[Source]) -> list[Result]:
    started = time.monotonic()
    results = []
    for source in sources:
        if time.monotonic() - started > TOTAL_TIMEOUT - SOURCE_TIMEOUT:
            results.append(Result(source, "NAO_VERIFICADO", "Orçamento total de tempo atingido; revisar manualmente."))
            continue
        results.append(check_source(source))
    return results


def render_summary(results: list[Result]) -> str:
    timestamp = datetime.now(timezone.utc).isoformat(timespec="seconds")
    count = sum(item.requires_attention for item in results)
    lines = [
        "## Radar normativo Zera APS",
        "",
        f"Execução técnica (UTC): {timestamp}. Fontes: {len(results)}. Alertas técnicos: {count}.",
        "",
        "Disponibilidade e identidade binária não demonstram vigência, revogação, adequação clínica ou homologação.",
        "Mesmo sem alertas, legislação e notas devem passar por revisão humana periódica.",
        "Nenhuma regra clínica, baseline, documento, dado de paciente ou cálculo financeiro foi gravado.",
        "",
        "| Fonte | Resultado | Evidência SHA-256 (histórica → observada) | Limite/ação |",
        "| --- | --- | --- | --- |",
    ]
    for item in results:
        evidence = "—"
        if item.source.tipo == "pdf":
            observed = item.digest or "não obtido"
            evidence = f"`{item.source.sha256}` ({item.source.data_baseline}) → `{observed}`"
        lines.append(f"| [{item.source.id}]({item.source.url}) | {item.status} | {evidence} | {item.detail} |")
    lines += [
        "",
        "Se houver divergência, indisponibilidade ou falta de verificação: revisar fonte, documento e regras afetadas; registrar decisão humana em PR. Não atualizar hash ou regras a partir deste alerta.",
        "",
    ]
    return "\n".join(lines)


def main() -> int:
    try:
        sources = load_sources()
        verify_historical_baselines(sources)
    except (ValueError, OSError, TypeError, KeyError, AttributeError):
        summary = "## Radar normativo Zera APS\n\nManifesto ou referência histórica inválidos; nenhuma fonte verificada. Revisão humana necessária.\n"
        status = 1
    else:
        results = run_watch(sources)
        summary = render_summary(results)
        status = int(any(result.requires_attention for result in results))
    print(summary)
    if path := os.getenv("GITHUB_STEP_SUMMARY"):
        with open(path, "a", encoding="utf-8") as f:
            f.write(summary + "\n")
    return status


if __name__ == "__main__":
    raise SystemExit(main())
