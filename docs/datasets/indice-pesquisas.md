---
dataset:
  id: "indice-pesquisas"
  fonte: "ibge-sidra"
  titulo: "Índice de pesquisas e agregados do IBGE"
  resumo: "Catálogo mestre com todas as pesquisas estatísticas do IBGE e a relação de agregados pertencentes a cada uma na API Agregados v3."
  orgao: "Instituto Brasileiro de Geografia e Estatística (IBGE)"
  pagina_oficial: "https://servicodados.ibge.gov.br/api/docs/agregados?versao=3"
  licenca: "Dados públicos pela Lei 12.527/2011 (LAI) e Decreto 8.777/2016; https://www.ibge.gov.br/"
  periodicidade: "sob demanda (um retrato por coleta quando a lista muda)"
  cobertura: {inicio: "2026-12", fim: em-curso}
  unidade: "uma pesquisa estatística do IBGE com sua lista de agregados"
  granularidade: {espacial: "não se aplica", temporal: "retrato na data da coleta"}
  formato_bruto: "JSON em UTF-8 gravado na raiz como `<raiz>/indice_pesquisas@AAAAMMDD.json` (carimbo = data da coleta)"
  lake: {estado: so-bruto, particoes: [], chave: [], colunas: null}
  dados_pessoais: "nenhum"
  eras: []
  revisado_em: "2026-12-07"
  versao_fetcher: "0.15.0"
---

# Índice de pesquisas e agregados do IBGE

## Resumo

Lista completa de pesquisas estatísticas expostas pela API Agregados v3 do IBGE, com o identificador e o nome de cada tabela agregada vinculada.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `ibge-sidra/indice-pesquisas` |
| Órgão | Instituto Brasileiro de Geografia e Estatística (IBGE) |
| Página oficial | https://servicodados.ibge.gov.br/api/docs/agregados?versao=3 |
| Licença | Dados públicos pela Lei 12.527/2011 (LAI) e Decreto 8.777/2016; https://www.ibge.gov.br/ |
| Periodicidade | sob demanda (um retrato por coleta quando a lista muda) |
| Cobertura | 2026-12 a em-curso |
| Unidade (uma linha) | uma pesquisa estatística do IBGE com sua lista de agregados |
| Granularidade | espacial: não se aplica; temporal: retrato na data da coleta |
| Formato bruto | JSON em UTF-8 gravado na raiz como `<raiz>/indice_pesquisas@AAAAMMDD.json` (carimbo = data da coleta) |
| Estado no lake | so-bruto |
| Partições | — |
| Chave | — |
| Colunas | — |
| Unidades de medida | — |
| Dados pessoais | nenhum |
| Eras | nenhuma |
| Revisado em | 2026-12-07 |
| Versão do fetcher | 0.15.0 |

## Origem e coleta

- Origem: endpoint `https://servicodados.ibge.gov.br/api/v3/agregados`.
- Gravado em `<raiz>/indice_pesquisas@AAAAMMDD.json` com manifesto lateral `.manifest.json`. Assim como `metadados`, só gera versão nova quando há alteração detectada por SHA-256.

## Conteúdo

- Lista de pesquisas (`id`, `nome`), cada uma trazendo a sublista `agregados` (`id`, `nome`).

## Variáveis

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `id` | `id` | texto | Sigla ou identificador da pesquisa na API Agregados v3 | ex.: `IA` (IPCA), `SC` (PNAD Contínua) | todo |
| `nome` | `nome` | texto | Nome por extenso da pesquisa estatística | — | todo |
| `agregados` | `agregados` | lista de objetos `{id, nome}` | Relação de tabelas pertencentes à pesquisa | cada `id` corresponde a uma pasta `t-<id>` | todo |

## No lake

- Este conjunto permanece atualmente com `estado: so-bruto` neste repositório: o índice fica em `<raiz>/indice_pesquisas@AAAAMMDD.json`.

## Cuidados de uso

- **Retrato comparado por hash.** Reexecuções sem inclusão ou exclusão de tabelas no catálogo do IBGE não produzem arquivos redundantes.

## Exemplos

Listar as pesquisas e a quantidade de tabelas em cada uma:

```python
import json
from pathlib import Path

indice = sorted(Path("./ibge-sidra").glob("indice_pesquisas@*.json"))[-1]
pesquisas = json.loads(indice.read_text(encoding="utf-8"))
for p in pesquisas[:5]:
    print(p["id"], p["nome"], len(p.get("agregados", [])))
```

## Referências

- [API Agregados v3 — Documentação Oficial](https://servicodados.ibge.gov.br/api/docs/agregados?versao=3)
