"""Documentação dos dados conforme a norma (normas/documentacao-dados no site)."""

from pathlib import Path

from quantilica.core import docs

DATASETS = ("indice-pesquisas", "metadados", "valores")


def test_documentacao_dos_dados() -> None:
    docs.assert_fetcher_docs(Path(__file__).parents[1] / "docs", DATASETS, "ibge-sidra")
