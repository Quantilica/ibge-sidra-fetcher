---
dataset:
  id: "valores"
  fonte: "ibge-sidra"
  titulo: "Valores dos agregados do IBGE (SIDRA)"
  resumo: "Respostas brutas da API SIDRA (`/values`) particionadas abaixo do limite de 50.000 valores por requisição e versionadas pela data de modificação de cada período."
  orgao: "Instituto Brasileiro de Geografia e Estatística (IBGE)"
  pagina_oficial: "https://apisidra.ibge.gov.br/"
  licenca: "Dados públicos pela Lei 12.527/2011 (LAI) e Decreto 8.777/2016; https://www.ibge.gov.br/"
  periodicidade: "mensal (varia por pesquisa: mensal, trimestral, semestral, anual ou decenal)"
  cobertura: {inicio: "2026-12", fim: em-curso}
  unidade: "uma célula publicada pelo `/values` (agregado × variável × período × território × categoria de classificação)"
  granularidade: {espacial: "varia por agregado (Brasil, Grandes Regiões, UFs, Municípios e recortes especiais)", temporal: "mensal a censitária (conforme o agregado)"}
  formato_bruto: "JSON em UTF-8 retornado por `apisidra.ibge.gov.br/values`, gravado em `<raiz>/t-<id>/t-<id>_p-<periodo>_...json` com manifesto lateral `.manifest.json`"
  lake: {estado: so-bruto, particoes: [], chave: [], colunas: null}
  dados_pessoais: "nenhum"
  eras: []
  revisado_em: "2026-12-07"
  versao_fetcher: "0.15.0"
---

# Valores dos agregados do IBGE (SIDRA)

## Resumo

Valores numéricos das tabelas estatísticas do IBGE (IPCA, PIM-PF, PNAD Contínua, Censo Demográfico, PAM, PPM e centenas de outras pesquisas), coletados diretamente do endpoint `/values` do SIDRA sem perda de revisão.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `ibge-sidra/valores` |
| Órgão | Instituto Brasileiro de Geografia e Estatística (IBGE) |
| Página oficial | https://apisidra.ibge.gov.br/ |
| Licença | Dados públicos pela Lei 12.527/2011 (LAI) e Decreto 8.777/2016; https://www.ibge.gov.br/ |
| Periodicidade | mensal (varia por pesquisa: mensal, trimestral, semestral, anual ou decenal) |
| Cobertura | 2026-12 a em-curso |
| Unidade (uma linha) | uma célula publicada pelo `/values` (agregado × variável × período × território × categoria de classificação) |
| Granularidade | espacial: varia por agregado (Brasil, Grandes Regiões, UFs, Municípios e recortes especiais); temporal: mensal a censitária (conforme o agregado) |
| Formato bruto | JSON em UTF-8 retornado por `apisidra.ibge.gov.br/values`, gravado em `<raiz>/t-<id>/t-<id>_p-<periodo>_...json` com manifesto lateral `.manifest.json` |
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

- Cada nível territorial de um agregado (`n1`, `n3`, `n6`, recortes especiais etc.) é planejado separadamente e dividido em pedaços de até 50.000 valores (`SIDRA_API_VALUES_LIMIT`).
- O nome do arquivo codifica os parâmetros da URL (`t-<id>_p-<periodo>_f-<formato>_n<nivel>-<locs>_v-<vars>[_c<id>-<cats>...]@AAAAMMDD.json`). Listas maiores que 200 caracteres são abreviadas com `h` + 8 hexadecimais do SHA-256 ordenado, mantendo a lista integral no `.manifest.json`.
- `@AAAAMMDD` registra a data de modificação do período na API Agregados (`@00010101` quando não informada). Quando o IBGE revisa um período, um arquivo com a data nova é gravado ao lado do anterior.

## Conteúdo

- O JSON bruto do SIDRA traz a linha de cabeçalho descritivo como primeiro elemento (quando `header=True`, padrão) seguido pelos registros de dados com códigos e rótulos conforme o `Formato` (`a`, `c`, `n` ou `u`).
- O auxiliar `reader.iter_dados_tabela(raiz, agregado_id)` reúne os vários pedaços de uma tabela durante a leitura local.

## Variáveis

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `NC` | `NC` | texto | Código do nível territorial da observação | ex.: `1` (Brasil), `3` (UF), `6` (Município) | todo |
| `NN` | `NN` | texto | Nome do nível territorial | ex.: `Brasil`, `Unidade da Federação` | todo |
| `MC` | `MC` | texto | Código da unidade de medida da variável | código numérico da unidade | todo |
| `MN` | `MN` | texto | Nome da unidade de medida da variável | ex.: `%`, `Índice`, `Número-índice` | todo |
| `V` | `V` | texto numérico | Valor observado; células especiais do IBGE vêm como `-`, `..`, `...` ou `X` | texto bruto da API | todo |
| `D1C`..`DnC` | `D1C`..`DnC` | texto | Códigos dos descritores de dimensão da consulta (período, localidade, variável e classificações) | variam com os eixos da consulta | todo |
| `D1N`..`DnN` | `D1N`..`DnN` | texto | Nomes legíveis dos descritores de dimensão correspondentes a `D1C`..`DnC` | presentes quando o formato inclui nomes (`a`, `n`, `u`) | todo |

## No lake

- Este conjunto permanece atualmente com `estado: so-bruto` neste repositório: o `ibge-sidra-fetcher` não possui comando próprio de conversão Parquet; os arquivos ficam em `<raiz>/t-<id>/`.

## Cuidados de uso

- **Limite real de 50.000 valores.** Apesar da documentação oficial ainda mencionar 100.000 valores, o servidor passa a responder `HTTP 400` acima de 50.000 células por chamada.
- **Símbolos não numéricos em `V`.** O IBGE usa `-` (zero absoluto), `..` (não se aplica), `...` (dado não disponível) e `X` (sigilo estatístico); trate-os explicitamente antes de converter para float ou decimal.
- **Cabeçalho na primeira linha.** As respostas do endpoint `/values` com cabeçalho incluem o dicionário de nomes das colunas no índice `0` do array JSON.

## Exemplos

Iterar sobre os arquivos brutos já baixados de uma tabela (ex.: tabela 1705, IPCA-15):

```python
from pathlib import Path
from ibge_sidra_fetcher import reader

for registro in reader.iter_dados_tabela(Path("./ibge-sidra"), 1705):
    print(registro.get("D1N"), registro.get("D2C"), registro.get("V"))
    break
```

## Referências

- [API SIDRA — Documentação e Ajuda](https://apisidra.ibge.gov.br/home/ajuda)
- [API de Dados do IBGE — Agregados v3](https://servicodados.ibge.gov.br/api/docs/agregados?versao=3)
