"""Metadados da origem no sidecar: data de modificação da API ou "coleta"."""

from __future__ import annotations

import datetime as dt
import hashlib
from pathlib import Path

from quantilica.core.manifests import read_sidecar_source_meta
from test_reader import _sample_agregado

from ibge_sidra_fetcher.reader import save_agregado
from ibge_sidra_fetcher.sidra import Parametro
from ibge_sidra_fetcher.storage import (
    SEM_MODIFICACAO,
    DataRepository,
    source_meta_da_consulta,
)


def _param() -> Parametro:
    return Parametro(
        agregado="1086",
        territorios={"3": []},
        variaveis=[],
        periodos=["199701"],
        classificacoes={"12716": [], "12529": []},
    )


def test_modificacao_da_api_vira_a_data_com_procedencia_api(tmp_path: Path) -> None:
    repo = DataRepository(tmp_path)
    p = _param()
    bruto = b'[{"NC":"x"}]\n'
    path = repo.write_dados(p, dt.date(2009, 10, 27), bruto, url=p.url())
    meta = read_sidecar_source_meta(path)
    assert meta is not None
    assert meta.last_modified == "2009-10-27T00:00:00Z"
    assert meta.modified_source == "api"
    assert meta.requested_url == p.url()
    # O bruto e o sha256 não mudam.
    assert path.read_bytes() == bruto
    sidecar = Path(f"{path}.manifest.json").read_text(encoding="utf-8")
    assert hashlib.sha256(bruto).hexdigest() in sidecar


def test_sem_modificacao_registra_coleta_sem_data(tmp_path: Path) -> None:
    repo = DataRepository(tmp_path)
    p = _param()
    for modificacao in (None, SEM_MODIFICACAO):
        path = repo.write_dados(p, modificacao, b"[]", url=p.url())
        meta = read_sidecar_source_meta(path)
        assert meta is not None
        assert meta.last_modified is None
        assert meta.modified_source == "coleta"


def test_sidecar_regravado_mantem_a_data(tmp_path: Path) -> None:
    repo = DataRepository(tmp_path)
    p = _param()
    path = repo.write_dados(p, dt.date(2024, 1, 2), b"[]", url=p.url())
    Path(f"{path}.manifest.json").unlink()
    repo.write_dados_manifest(path, p, dt.date(2024, 1, 2), b"[]", url=p.url())
    meta = read_sidecar_source_meta(path)
    assert meta is not None
    assert meta.last_modified == "2024-01-02T00:00:00Z"
    assert meta.modified_source == "api"


def test_metadados_e_indice_registram_coleta(tmp_path: Path) -> None:
    repo = DataRepository(tmp_path)
    url = "https://servicodados.ibge.gov.br/api/v3/agregados/1086"
    meta_path = repo.write_metadados(1086, b'{"v":1}', dt.date(2026, 11, 1), url=url)
    indice = repo.write_indice(b"[]", dt.date(2026, 11, 1), url=url)
    for path in (meta_path, indice):
        assert path is not None
        meta = read_sidecar_source_meta(path)
        assert meta is not None
        assert (meta.last_modified, meta.modified_source) == (None, "coleta")
        assert meta.requested_url == url


def test_save_agregado_registra_coleta(tmp_path: Path) -> None:
    path = tmp_path / "agregado.json"
    save_agregado(_sample_agregado(), path)
    meta = read_sidecar_source_meta(path)
    assert meta is not None
    assert (meta.last_modified, meta.modified_source) == (None, "coleta")


def test_source_meta_da_consulta_direto() -> None:
    meta = source_meta_da_consulta("https://x", dt.date(2020, 2, 29))
    assert meta.last_modified == "2020-02-29T00:00:00Z"
    assert source_meta_da_consulta("https://x").modified_source == "coleta"
