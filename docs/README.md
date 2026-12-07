# IBGE — SIDRA e Agregados (`ibge-sidra`)

O `ibge-sidra-fetcher` coleta os dados (endpoint `/values` da API SIDRA) e os metadados estruturais (pesquisas, agregados, variáveis, níveis territoriais e classificações da API Agregados v3) do Instituto Brasileiro de Geografia e Estatística (IBGE). Até o momento os dados são preservados em formato bruto versionado por carimbo de modificação (JSON, sem conversão direta para Parquet neste pacote).

| Dataset | O que é | Origem | Página |
|---|---|---|---|
| `valores` | Observações tabulares de cada agregado/tabela SIDRA por período, território e classificação | API SIDRA `/values` (`apisidra.ibge.gov.br`) | [valores](datasets/valores.md) |
| `metadados` | Metadados completos de um agregado (nome, pesquisa, periodicidade, variáveis, níveis territoriais e classificações) | API Agregados v3 (`servicodados.ibge.gov.br`) | [metadados](datasets/metadados.md) |
| `indice-pesquisas` | Índice geral de pesquisas e tabelas agregadas publicadas pelo IBGE | API Agregados v3 (`servicodados.ibge.gov.br`) | [indice-pesquisas](datasets/indice-pesquisas.md) |

## Como o IBGE publica

- A API **Agregados v3** (`https://servicodados.ibge.gov.br/api/v3/agregados`) expõe o catálogo de pesquisas, os metadados de cada tabela (`agregados/{id}/metadados`), os períodos com data de modificação (`modificacao`) e as localidades por nível territorial.
- A API **SIDRA** (`https://apisidra.ibge.gov.br/values`) entrega os valores observados e rejeita com `HTTP 400` consultas que excedem 50.000 valores (embora a ajuda cite 100.000). O fetcher particiona automaticamente por período, lote de localidades, variável e classificações para respeitar esse limite.
- No bruto, cada consulta `/values` ganha o carimbo `@AAAAMMDD` da data de modificação informada pela API (`@00010101` se ausente), preservando revisões anteriores ao lado das novas.

## Licença e uso

Dados públicos brasileiros sem licença declarada na API; disponibilizados sob a **Lei nº 12.527/2011 (LAI)** e o **Decreto nº 8.777/2016** (`https://www.ibge.gov.br/`).

## Como os conjuntos se relacionam

- `indice-pesquisas` (`<raiz>/indice_pesquisas@AAAAMMDD.json`) lista todas as pesquisas e os códigos numéricos dos agregados (`t-<id>`).
- `metadados` (`<raiz>/t-<id>/metadados@AAAAMMDD.json`) descreve as dimensões, variáveis, níveis territoriais e classificações do agregado `t-<id>`.
- `valores` (`<raiz>/t-<id>/t-<id>_p-...json`) guarda as observações brutas desse mesmo agregado, unidas na leitura por `reader.iter_dados_tabela(raiz, id)`.
