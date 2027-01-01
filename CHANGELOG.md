# Changelog

Todas as mudanças notáveis deste projeto serão documentadas neste arquivo.

O formato segue [Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/),
e este projeto adere ao [Semantic Versioning](https://semver.org/lang/pt-BR/).

## [Não lançado]

## [0.15.1] - 2027-01-01

### Corrigido

- `download_agregado_dados`: quando um pedaço falhava, o erro saía na hora e os demais pedidos seguiam em segundo plano, somando-se aos do agregado seguinte. Agora o erro só sai depois que eles terminam, e os arquivos deles ficam gravados. O `SystemExit` passa a cancelar os pendentes, como o Ctrl-C.

## [0.15.0] - 2026-12-06

### Adicionado

- **Metadados da origem no sidecar.** O sidecar dos arquivos de dados passa a trazer `source_meta` com `last_modified` igual à data de modificação que a API de agregados informa para o período (`modificacao`, precisão de dia) e `modified_source="api"`, mais a URL pedida. Sem essa data, nos metadados, no índice de pesquisas e em `save_agregado`, a procedência é `"coleta"`, sem data. O nome e o conteúdo dos arquivos, e o `sha256`, não mudam. `DataRepository.write_manifest_for` aceita `modificacao`; novo `storage.source_meta_da_consulta`.

### Alterado

- Piso de `quantilica-core` sobe de 0.19.0 para 0.29.0, que traz os campos novos de `SourceMetadata`.

## [0.14.1] - 2026-11-28

### Corrigido
- `sync --from-plan` (plugin e `ibge-sidra-fetcher sync`) processa todos os agregados do plano, não só o primeiro item com ação `download`. Antes, um plano com agregados diferentes baixava só o primeiro, sem aviso. Os itens são agrupados por agregado e filtros (`check.agrupar_plano`), cada grupo vira um pedido de download com os níveis dele, e a saída informa quantos pedidos o plano gerou. Uma falha num agregado não impede os demais, e o comando termina com erro dizendo quais falharam: sai 3 se algum pedido deu certo (parcial) e 1 se todos falharam, como o `sync` do host. Plano de um agregado só (o que o `check` gera) se comporta como antes.

## [0.14.0] - 2026-11-24

### Adicionado
- `sync` (e o alias `download`) também coleta o índice de pesquisas e grava `indice_pesquisas@AAAAMMDD.json` na raiz, só quando o sha256 mudou desde a última versão (`salvar_indice=True` em `download_agregado_dados`; função `salvar_indice_pesquisas`). A falha do índice gera aviso e não derruba o download. `DownloadResult.indice` traz o arquivo gravado.

### Alterado
- `parse_nome_arquivo` aceita só a data `@AAAAMMDD` e recusa `c<id>-` sem valor: saem as formas do layout antigo, que o fetcher nunca gerou nesta versão.

## [0.13.0] - 2026-11-19

### Alterado

**Quebra de compatibilidade (BREAKING).** Layout do bruto por consulta, com uma versão por data de modificação do período.

- **Sai o NDJSON mesclado** `agregados/<id>/dados_<nivel>.ndjson`. O download grava um arquivo por consulta ao `/values`, com a resposta crua do servidor (byte a byte), em `<raiz>/t-<id>/<consulta>@AAAAMMDD.json`, mais o sidecar `.manifest.json` (`dataset_id="t-<id>"`, URL, sha256). O miolo do nome é o caminho de `Parametro.url()` (`t`, `p`, `f`, `n...`, `v`, `c...`); `@AAAAMMDD` é a data de modificação do período (`@00010101` se a API não informa). Listas que estourariam 200 caracteres no nome viram `h` + 8 hex do sha256 da lista ordenada, com a lista completa em `metadata.parametros`.
- Cada pedaço cobre sempre um período só (o plano divide por período mesmo quando a tabela caberia numa consulta).
- `source_id` passa de `sidra` a `ibge-sidra` (storage, download, reader, plugin); a saída padrão passa de `/data/sidra` a `/data/ibge-sidra`.
- `SidraClient.download_dados_agregado` e `download_agregado_dados` devolvem `DownloadResult` (`baixados`, `existentes`, `metadados`) em vez de `list[Path]`.
- `check`: o frescor é a existência do arquivo com a data de modificação da API, sem mtime. Uma revisão do IBGE gera arquivo novo e o antigo não é apagado.
- `DataRepository`: `path_dados(parametro, modificacao)` devolve o caminho por consulta; saem `path_agregado`, o `path_indice` antigo e o `path_for_entry` de "layout fixo".
- CI e infraestrutura alinhados ao template (fetcher-template v0.2.1).

### Adicionado
- `t-<id>/metadados@AAAAMMDD.json` (data da coleta) e `indice_pesquisas@AAAAMMDD.json`, só regravados quando o sha256 muda (`DataRepository.write_metadados`/`write_indice`).
- `SidraClient.get_bytes`; `storage.parse_nome_arquivo` (nome do arquivo para parâmetros, aceita também os nomes do layout por consulta anterior a 2025, com data `@AAAA-MM-DD`) e `reader.iter_dados_tabela`/`listar_arquivos_tabela` (a mesclagem passa a ser etapa de leitura).
- `sync --dry-run` lista os nomes de arquivo que serão gerados.
- Testes: identidade do registro conferida.

### Corrigido
- CI: o `uv sync` do workflow de testes deixa de passar `--index` e `--index-strategy` do índice Quantilica. O pacote não depende de nada que só exista no índice, e o GitHub Pages responde com 503 intermitente quando o caminho não existe, o que derrubava o job.

## [0.12.0] - 2026-11-13

### Alterado

**Quebra de compatibilidade (BREAKING).**

- **A distribuição passa de `sidra-fetcher` para `ibge-sidra-fetcher` e o módulo de `sidra_fetcher` para `ibge_sidra_fetcher`.** Não há módulo nem distribuição de compatibilidade: quem importa `sidra_fetcher` precisa trocar o import. Para migrar, `pip install ibge-sidra-fetcher` (ou `quantilica install ibge-sidra`) e `import ibge_sidra_fetcher`. As versões anteriores continuam disponíveis como `sidra-fetcher` (congeladas: o índice da Quantilica guarda da 0.10.5 à 0.11.0; a 0.10.4 e as anteriores estão só no PyPI). Quem tem o `sidra-fetcher` instalado migra com `quantilica install ibge-sidra` (o `quantilica-cli` troca a distribuição: instala a nova e remove a antiga) ou, à mão, com `uv pip uninstall sidra-fetcher && uv pip install ibge-sidra-fetcher --index https://index.quantilica.com/simple/`.
- O script de console passa a se chamar `ibge-sidra-fetcher`; o entry point `quantilica.fetchers` passa de `sidra` a `ibge-sidra`; o id do registro passa de `sidra` a `ibge-sidra`, com os apelidos `sidra` e `ibge`.
- `producer` e `fetcher` gravados nos manifests e descritores novos passam a ser `ibge-sidra-fetcher`; os já gravados não são reescritos.
- Não mudam: `source_id` `sidra` e o diretório `sidra/` do lake (`/data/sidra`), nem o vocabulário do produto SIDRA.
- `[project.urls]` aponta para `Quantilica/ibge-sidra-fetcher`.
- Requer `quantilica-core>=0.19.0` (e `quantilica-cli>=0.17.0` como host).
- `FetcherInfo.licenca` passa a declarar a licença da fonte: Sem licença declarada; dados públicos pela Lei 12.527/2011 (LAI) e Decreto 8.777/2016.

### Adicionado
- `ibge` como apelido do id do registro de fetchers: a fonte IBGE do hub do portal passa a receber órgão e licença.
- O fetcher declara os fatos da fonte (`FetcherInfo`: id canônico, apelidos, órgão, licença, página e cadência) para o registro de fetchers da Quantilica.

## [0.11.0] - 2026-11-05

### Adicionado
- `DataRepository.path_for_entry`: caminho de destino de uma entrada no layout fixo do SIDRA (`agregados/agregado_<id>.json` e `agregados/<id>/dados_<nivel>.ndjson`); o repositório passa a herdar `BaseDataRepository` e ganha `write_manifest_for`.

### Alterado
- Exige `quantilica-core>=0.16.0` (antes `>=0.10.0`), que traz `path_for_entry` e `FreshnessPolicy`.
- O plugin declara a política de frescor `REMOTE_ONLY`: a API JSON não tem validadores HEAD/ETag confiáveis, então a frescura é decidida pelo conteúdo, sem sondagem remota.
- Os manifests passam a registrar `source_id` `sidra` (antes `ibge`); o download grava em `agregados/<id>/` e o `check` procura o arquivo nesse layout e no layout plano antigo.

### Corrigido
- Se o `quantilica-core` estiver ausente ou quebrado, o CLI mostra como reinstalar em vez de um erro de import.

## [0.10.8] - 2026-10-20

### Corrigido
- `SIDRA_API_VALUES_LIMIT` reduzido de 100.000 para 50.000 valores: a API SIDRA passou a responder HTTP 400 ("Quantidade de valores solicitados: N excedeu o limite: 50000") acima desse total, e `quantilica sidra sync 6579 --niveis N6 --periodos <10 anos>` planejava um único request de 55.710 valores e falhava. O plano agora divide esse caso em 10 requests (um por período).
- HTTP 400 de limite excedido vira `SidraLimitError` (subclasse de `FetchError`, exportada por `sidra_fetcher.fetcher`) com a mensagem da API e sugestão de restringir a seleção; demais erros HTTP do SIDRA viram `FetchError` com o corpo da resposta. `sync` (plugin e CLI standalone) imprime o erro e sai com código 1 em vez de traceback.

## [0.10.7] - 2026-10-20

### Corrigido
- `sidra-fetcher periods`: corrige comando standalone da CLI (`cli.py`) que ainda referenciava o atributo inexistente `Periodo.nome`.
- `cmd_check` no plugin Typer: substitui `print(plan.to_json())` por `console.print(..., markup=False, soft_wrap=True)`.
- Correção de anotação de tipo em `Parametro(decimais: dict[str, Precisao] | None = None)`.

## [0.10.6] - 2026-10-14

### Alterado
- Docstrings de `SidraClient` e `AsyncSidraClient` avisam que a conexão só é reaproveitada dentro de `with`/`async with`: fora do gerenciador de contexto cada requisição abre uma conexão nova (medido em 2026-10-13: cerca de 140 ms contra 1,2 s por requisição pequena no cliente síncrono) e que o cliente assíncrono não mostrou ganho consistente sobre o síncrono.

### Corrigido
- `quantilica sidra periods` falhava com `AttributeError: 'Periodo' object has no attribute 'nome'` para qualquer agregado. A tabela agora mostra `id`, o primeiro literal do período, `frequencia` e `modificacao`, todos atributos de `Periodo`.

## [0.10.5] - 2026-10-08

### Alterado
- Migração de `sidra_fetcher.download` para o símbolo público `RateLimiter` de `quantilica.core.http`, eliminando importação de símbolo privado.
- Canal de distribuição migrado do PyPI para GitHub Releases + índice `index.quantilica.com` (Fluxo B); `pip install` direto do PyPI deixa de receber novas versões.

### Corrigido
- Removida a definição duplicada de `_DEFAULT_OUTPUT` em `plugin.py` (valor idêntico nos dois pontos; mantida a definição única no topo do módulo).
- `help` do alias deprecado `download` (CLI argparse e plugin Typer) explicita que equivale a `sync` e que `--from-plan` só existe em `sync`; aviso de deprecação em runtime mantido.

## [0.10.4] - 2026-10-02
### Alterado
- Adoção das abstrações canônicas de `quantilica-core` 0.8.0: o `_RateLimiter`
  de `sidra_fetcher.download` agora é reexport da implementação canônica em
  `quantilica.core.http` (API `acquire()`), e a escrita de sidecars de
  proveniência em `download_agregado_dados_raw`/`_download_nivel` e
  `save_agregado` usa `write_manifest_sidecar()` de `quantilica.core.manifests`.
- Dependência `quantilica-core` elevada para `>=0.8.0`.

## [0.10.3] - 2026-08-31
### Corrigido
- `load_agregado()` restaurado em `sidra_fetcher.reader` — o refactor v0.9.0 removeu o par de leitura de `save_agregado()`, quebrando o round-trip de metadata consumido por `sidra-sql` (`Storage.read_metadata`). Novo teste de round-trio cobre o par save/load.

## [0.10.2] - 2026-08-30
### Corrigido
- Testes adaptados à migração `httpx` → `httpx2` no `quantilica-core` (alvos de patch `quantilica.core.http.httpx2.Client`).
- Dependência `quantilica-core` elevada para `>=0.6.0`.

## [0.10.1] - 2026-08-10
### Corrigido
- Atualizada dependência `quantilica-core` para `>=0.5.0` devido às novas assinaturas requeridas pelo CLI.

## [0.10.0] - 2026-08-10
### Alterado
- Migração arquitetural: O app Typer agora compõe e herda as assinaturas canônicas da `FetcherApp` (`SidraFetcherApp`), alinhando o plugin à SDK padrão da CLI.

## [0.9.0] - 2026-08-07
### Alterado
- Refatoração arquitetural: Remoção de dependências (`quantilica-cli` e `quantilica-catalog`) e limpeza de imports. Os fetchers agora são pacotes de extração puros, dependendo estritamente do `quantilica-core`.

## [0.8.0] - 2026-07-22

### Adicionado

- Novo módulo `download.py`: planejamento (chunking) e download completo de dados
  de um agregado a partir de só um `agregado_id`, respeitando o limite documentado
  de 100.000 valores por requisição do endpoint `/values`. Divide automaticamente
  por período → lote de localidades → variável → combinação de categorias de
  classificação, priorizando nessa ordem; cada nível territorial é baixado
  separadamente.
- `SidraClient.plan_dados_agregado`/`get_dados_agregado`/`iter_dados_agregado`/
  `download_dados_agregado` (este último grava NDJSON + `DownloadManifest` por
  nível territorial). `AsyncSidraClient.plan_dados_agregado` (planejamento puro,
  sem download assíncrono).
- `DataRepository.path_dados` em `storage.py`.
- Comando `download` na CLI standalone (`sidra-fetcher download <id>`) e no plugin
  typer (`quantilica sidra download <id>`), com `--dry-run` para pré-visualizar o
  plano (requests e valores estimados) antes de baixar.
- `SidraClient`/`AsyncSidraClient` aceitam `attempts`/`retry_base_delay` no
  construtor, repassados ao `HttpClient` interno.

### Corrigido

- Limitador de taxa thread-safe: o `politeness_delay` agora é aplicado dentro do
  worker (não no laço de submit), evitando que respostas completas se acumulem na
  memória enquanto a thread principal dormia — mantém o streaming NDJSON incremental
  em tabelas grandes.
- Resposta inesperada do SIDRA (HTTP 200 com corpo que não é lista) levanta
  `FetchError` claro em vez de um `TypeError` obscuro no meio do download.
- `plan_agregado_download` valida os filtros (`variaveis`/`periodos`/
  `classificacoes`/`niveis_territoriais`) contra os ids reais do agregado e levanta
  `ValueError` em id inexistente ou seleção vazia — antes um filtro que não casava
  podia baixar tudo silenciosamente.

## [0.7.3] - 2026-07-17

### Corrigido

- Dependência revertida de `quantilica-core[cli]>=0.3.1` para `quantilica-core>=0.3.1`.
  Conforme a arquitetura de CLI híbrida do ecossistema, `typer`/`rich` são **fornecidos
  pelo host `quantilica-cli`** (que já depende de `quantilica-core[cli]`), não declarados
  pelo fetcher. A CLI standalone (`cli.py`) usa `argparse` e não precisa deles. Declarar
  o extra `[cli]` forçava `typer`/`rich` em toda instalação, contrariando o princípio de
  leveza do pacote.

## [0.7.2] - 2026-07-16

### Corrigido

- Dependência de `quantilica-core` trocada de `git+https://...` para uma versão de
  registro publicada no PyPI, removendo o bloqueador de upload ao índice
- Instrução de instalação no README (`pip install sidra-fetcher`, em vez de git+https)

### Adicionado

- `py.typed` (marcador de pacote tipado, consistente com o classifier `Typing :: Typed`)
- Primeiro release público no PyPI

> Nota: a 0.7.2 foi publicada declarando `quantilica-core[cli]>=0.3.1` por engano;
> a 0.7.3 corrige para `quantilica-core>=0.3.1`.
