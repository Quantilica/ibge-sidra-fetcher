---
dataset:
  id: "metadados"
  fonte: "ibge-sidra"
  titulo: "Metadados dos agregados do IBGE (Agregados v3)"
  resumo: "Estrutura completa de cada tabela do IBGE: identificação, pesquisa, assunto, periodicidade, níveis territoriais, variáveis e classificações com suas categorias."
  orgao: "Instituto Brasileiro de Geografia e Estatística (IBGE)"
  pagina_oficial: "https://servicodados.ibge.gov.br/api/docs/agregados?versao=3"
  licenca: "Dados públicos pela Lei 12.527/2011 (LAI) e Decreto 8.777/2016; https://www.ibge.gov.br/"
  periodicidade: "sob demanda (um retrato por coleta quando o conteúdo muda)"
  cobertura: {inicio: "2026-12", fim: em-curso}
  unidade: "um agregado/tabela publicado pelo IBGE"
  granularidade: {espacial: "não se aplica", temporal: "retrato na data da coleta"}
  formato_bruto: "JSON em UTF-8 gravado em `<raiz>/t-<id>/metadados@AAAAMMDD.json` (carimbo = data da coleta)"
  lake: {estado: so-bruto, particoes: [], chave: [], colunas: null}
  dados_pessoais: "nenhum"
  eras: []
  revisado_em: "2026-12-07"
  versao_fetcher: "0.15.0"
---

# Metadados dos agregados do IBGE (Agregados v3)

## Resumo

Arquivo estrutural de cada agregado (`agregados/{id}/metadados`) que descreve variáveis, unidades de medida, periodicidade, abrangência temporal, níveis territoriais disponíveis e classificações cruzadas permitidas pela API SIDRA.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `ibge-sidra/metadados` |
| Órgão | Instituto Brasileiro de Geografia e Estatística (IBGE) |
| Página oficial | https://servicodados.ibge.gov.br/api/docs/agregados?versao=3 |
| Licença | Dados públicos pela Lei 12.527/2011 (LAI) e Decreto 8.777/2016; https://www.ibge.gov.br/ |
| Periodicidade | sob demanda (um retrato por coleta quando o conteúdo muda) |
| Cobertura | 2026-12 a em-curso |
| Unidade (uma linha) | um agregado/tabela publicado pelo IBGE |
| Granularidade | espacial: não se aplica; temporal: retrato na data da coleta |
| Formato bruto | JSON em UTF-8 gravado em `<raiz>/t-<id>/metadados@AAAAMMDD.json` (carimbo = data da coleta) |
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

- Origem: endpoint `https://servicodados.ibge.gov.br/api/v3/agregados/{id}/metadados`.
- Gravado em `<raiz>/t-<id>/metadados@AAAAMMDD.json` junto aos arquivos de valores. O fetcher calcula o SHA-256 e só grava um novo arquivo se a estrutura do agregado houver mudado desde o retrato anterior.

## Conteúdo

- Um objeto JSON por tabela `t-<id>` espelhando o dataclass `Agregado` (`id`, `nome`, `URL`, `pesquisa`, `assunto`, `periodicidade`, `nivelTerritorial`, `variaveis`, `classificacoes`).

## Variáveis

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `id` | `id` | texto/inteiro | Identificador numérico da tabela/agregado | código positivo | todo |
| `nome` | `nome` | texto | Título oficial do agregado no SIDRA | — | todo |
| `URL` | `URL` | texto | Link da tabela no portal SIDRA | URL | todo |
| `pesquisa` | `pesquisa` | texto | Nome da pesquisa de origem (ex.: `IPCA`) | — | todo |
| `assunto` | `assunto` | texto | Tema/assunto estatístico declarado pelo IBGE | — | todo |
| `periodicidade` | `periodicidade` | objeto | Frequência, período inicial e final declarados (`frequencia`, `inicio`, `fim`) | — | todo |
| `nivelTerritorial` | `nivelTerritorial` | objeto | Listas de códigos de níveis territoriais por agrupamento (`Administrativo`, `Especial`, `IBGE`) | ex.: `N1`, `N3`, `N6` | todo |
| `variaveis` | `variaveis` | lista de objetos | Variáveis mensuradas (`id`, `nome`, `unidade`, `sumarizacao`) | — | todo |
| `classificacoes` | `classificacoes` | lista de objetos | Eixos de desagregação (`id`, `nome`, `sumarizacao`, `categorias`) | — | todo |

## No lake

- Este conjunto permanece atualmente com `estado: so-bruto` neste repositório: os metadados ficam em `<raiz>/t-<id>/metadados@AAAAMMDD.json`.

## Cuidados de uso

- **Retrato comparado por hash.** Novos arquivos são gravados apenas quando o conteúdo JSON muda (comparação SHA-256), evitando duplicatas sem diferença em reexecuções diárias ou mensais.
- **Níveis territoriais separados.** A combinação indevida de níveis de grupos distintos (`Administrativo`, `Especial`, `IBGE`) na mesma chamada `/values` provoca erros no servidor; respeite os agrupamentos de `nivelTerritorial`.

## Exemplos

Inspecionar variáveis e níveis territoriais de um agregado salvo:

```python
import json
from pathlib import Path

arq = sorted(Path("./ibge-sidra/t-1705").glob("metadados@*.json"))[-1]
meta = json.loads(arq.read_text(encoding="utf-8"))
print(meta["nome"], meta["periodicidade"])
print([v["nome"] for v in meta["variaveis"]])
```

## Referências

- [API Agregados v3 — Documentação Oficial](https://servicodados.ibge.gov.br/api/docs/agregados?versao=3)
- [Portal SIDRA (IBGE)](https://sidra.ibge.gov.br/)
