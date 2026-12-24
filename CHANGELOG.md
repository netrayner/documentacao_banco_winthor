# Changelog

Todas as mudanças relevantes deste repositório são registradas aqui, em ordem cronológica inversa.

## [Próximos passos]

- Preencher as colunas restantes marcadas como `Sem descrição` nas tabelas principais (`PCCLIENT`, `PCPEDC`, `PCEST`) e secundárias (`PCTABPR`, `PCCARREG`, `PCNFENT`).

## 2026-12-23 / 2026-12-24

### Adicionado

- **Biblioteca de queries-modelo e mapas de rotinas oficiais (`queries/`):** **15 rotinas** extraídas do Statement Tracer e telas do WinThor (100% parametrizadas e anonimizadas, sem logs brutos): **103** (ABC excesso estoque), **105** (posição estoque), **111** (resumo faturamento/lucro), **118** (resumo cobrança), **120** (resumo inadimplência), **124** (balancete caixa/competência), **125** (balancete 12 meses), **147** (custo/venda/lucro), **154** (fluxo de caixa realizado), **220** (pedidos de compra), **336** (bloqueio/liberação), **750** (contas a pagar), **1007** (NF entrada), **1008** (NF saída) e **1464** (faturamento líquido).
- **CI e `.gitignore`:** `scripts/extracts/*.csv` adicionado ao `.gitignore` e smoke test do MCP expandido para 7 verificações JSON-RPC.

## 2026-12-22

### Adicionado

- **Descrições preenchidas por referência cruzada nas 7 tabelas secundárias de alto uso:** **428 descrições** recuperadas de colunas já documentadas no repositório: `PCMOV` (+237), `PCLANC` (+61), `PCNFENT` (+58), `PCCARREG` (+37), `PCTABPR` (+34) e `PCITEM` (+1).
- **FKs lógicas mapeadas nas 7 tabelas secundárias:** **56 FKs lógicas** adicionadas no formato `[TABELA](TABELA.md) (lógica)`: `PCMOV` (+22), `PCPEDIDO` (+8), `PCNFENT` (+7), `PCLANC` (+7), `PCCARREG` (+6), `PCTABPR` (+3) e `PCITEM` (+3).
- **Reorganização por setor (`tables/<setor>/`):** **2.647 tabelas** movidas para `core` (22), `vendas` (384), `compras` (105), `estoque-wms` (143), `financeiro` (204), `fiscal` (641) e `outros` (1.148), com **7.900 links internos** reescritos automaticamente.
- **Objetos extras do Oracle:** **928 sequences** (`sequences/`), **3.383 índices** (`indexes/`), **150 object types** (`types/`), **3 scheduler jobs** (`jobs/`), **2 materialized views** (`mviews/`) e **1 synonym local** (`synonyms/`).
- **Metadados de negócio (`metadata/`):** **184 check constraints de domínio**, **2.645 estatísticas de porte** (`NUM_ROWS`), **1.582 rotinas** (`PCROTINA` + `PCMODULO` + `PCSUBMODULO`), **2.418 parâmetros de filial** (`PCMETAPARAMFILIAL`, sem valores) e **230 parâmetros WMS** (`PCPARAMETROWMS`, sem valores).
- **Camada semântica e MCP:** criado `WINTHOR_PLAYBOOK.md`, atualizados `README.md` e `llms.txt`, adicionada a tool `get_table_profile` no `scripts/mcp_server.py`, corrigida resolução de `tables/<setor>/`, e ampliado o índice FTS5 de **962 para 12.488 objetos**.

## 2026-12-21

### Adicionado

- **Descrições preenchidas por referência cruzada nas 7 tabelas principais:** **573 descrições** recuperadas de colunas já documentadas no próprio repositório (com limpeza de duplicidades `\t` e *overrides* curados para colunas ambíguas): `PCPEDC` (+145), `PCNFSAID` (+138), `PCPREST` (+129), `PCPEDI` (+92), `PCEST` (+44), `PCCLIENT` (+23) e `PCPRODUT` (+2).
- **FKs lógicas mapeadas nas 7 tabelas principais:** **103 FKs lógicas** adicionadas no formato `[TABELA](TABELA.md) (lógica)` (compatível com links clicáveis e com `get_related` do servidor MCP): `PCPEDC` (+27), `PCNFSAID` (+26), `PCPREST` (+17), `PCPEDI` (+13), `PCCLIENT` (+10), `PCPRODUT` (+8) e `PCEST` (+2).

### Corrigido

- **`README.md`:** sincronizadas contagens de `llms-full.txt` (`83.343 linhas, 4,99 MB`), data de atualização (`21/12/2026`) e seção "Limitações conhecidas" (versão `9.0.17.000` já registrada em `schema_metadata.json`).

## 2026-12-18

### Adicionado

- **Auto-refresh do índice FTS5 no MCP:** `scripts/build_search_index.py` agora grava `schema_signature` na tabela `meta` e `scripts/mcp_server.py` reconstrói `winthor_index.db` automaticamente quando detecta alterações (ex.: após `git pull`).
- **CI expandido:** `scripts/build_dictionary.py --check` agora valida também links internos em `views/`, `plsql/` e `triggers/`; `.github/workflows/validate-dictionary.yml` executa também o build do FTS5 e smoke test do `mcp_server.py`.
- **Regras de negócio e boas práticas SQL:** enriquecidas mais 5 tabelas centrais (`PCPEDC`, `PCPEDI`, `PCEST`, `PCTABPR`, `PCLANC`), totalizando 18 tabelas com regras SQL práticas.

## 2026-12-17

### Adicionado

- **Otimização de consulta para IAs (3 níveis integrados):**
  - **Nível 1 (Contextos fatiados):** `scripts/build_dictionary.py` agora gera `llms-core.txt` (712 KB), `llms-vendas.txt` (424 KB), `llms-fiscal-reforma.txt` (401 KB), `llms-compras.txt` (208 KB), `llms-financeiro.txt` (159 KB) e `llms-estoque-wms.txt` (75 KB).
  - **Nível 2 (Índice FTS5):** adicionado `scripts/build_search_index.py` gerando `winthor_index.db` (no `.gitignore`) com tabelas, colunas, views, PL/SQL e triggers.
  - **Nível 3 (Servidor MCP):** adicionado `scripts/mcp_server.py` (Python puro, stdio JSON-RPC) expondo `get_table`, `search_columns`, `search_tables`, `get_related` e `search_objects`.
- **Comentários do Oracle (`USER_TAB_COMMENTS` e `USER_SOURCE`):**
  - Adicionados `scripts/extract_comments_oracle.sql` e `scripts/import_comments.py`.
  - Importados **449** comentários de tabelas/views e **155** blocos de comentários de cabeçalho PL/SQL (objetos não-*wrapped*).
- **Objetos Oracle (Views, PL/SQL e Triggers):**
  - Adicionados `scripts/extract_objects_oracle.sql` (otimizado com views `USER_*`) e `scripts/build_objects_docs.py`.
  - Documentadas **199 Views** (`views/`), **334 Functions/Procedures/Packages** (`plsql/`) e **429 Triggers** (`triggers/_INDICE_TRIGGERS.md`) com dependências cruzadas para as tabelas `PC*`.
- **Sincronização completa do schema Oracle (WinThor `9.0.17.000`, extração `2026-12-17`):**
  - Adicionados `scripts/extract_schema_oracle.sql` e `scripts/sync_schema.py` para diff e atualização estrutural automática.
  - **142 tabelas novas** adicionadas (total agora em **2.647 tabelas** e **55.736 colunas**), **336 colunas novas** em tabelas existentes (`PCITEM`, `PCNFBASE`, `PCEMBALAGEM`, `PCMOV`, `PCNFENT`, `PCNFSAID`, `PCPRODUT`, `PCTABPR`, `PCPEDI`, etc.), **61 alterações de tipo/tamanho** e **225 novos itens da Reforma Tributária (IBS / CBS / IS / Crédito Presumido)**.
  - Adicionadas referências das novas tabelas fiscais (IBS/CBS) em `llms.txt` e atualizado `llms-full.txt` (82.397 linhas / 4,95 MB).

- **Extração e importação do Oracle (WinThor `9.0.17.000`, extração `2026-12-14`):**
  - Adicionados `scripts/extract_winthor_oracle.sql` e `scripts/import_descriptions.py`.
  - Importados 55.727 registros do Oracle: **1.744 descrições** e **4 FKs** preenchidas em **76 tabelas**, além do registro oficial da versão (`9.0.17.000`) e data (`2026-12-14`) em `schema_metadata.json`.
- **GitHub Actions (CI):** adicionado `.github/workflows/validate-dictionary.yml` executando `build_dictionary.py --check` e `normalize_dictionary.py --dry-run` em push/PR.
- **Regras de negócio e boas práticas SQL:** enriquecidas 13 tabelas centrais (`PCNFSAID`, `PCMOV`, `PCNFENT`, `PCCONTA`, `PCGRUPO`, `PCAUXLAN`, `PCCLIENT`, `PCUSUARI`, `PCPREST`, `PCFILIAL`, `PCEMPR`, `PCMOVENDPEND`, `PCCARREG`) com joins, filtros de cancelamento/estorno e regras de rotinas (124, 125, WMS e Transporte).

## 2026-12-16

### Alterado

- **Tabelas convertidas para Markdown real:** todos os **2.505** arquivos `PC*.md` (total de **52.188** colunas) foram convertidos de texto em largura fixa para tabelas Markdown (`| Coluna | Tipo | Descrição | Restrição | FK |`), escapando caracteres `|` nas descrições, adicionando links clicáveis entre tabelas na coluna `FK` e preservando seções manuais (como `TIPOMERC` em `PCPRODUT.md`).
- **Consolidado canônico e redução de tamanho:** `llms-full.txt` foi regenerado a partir das tabelas Markdown (redução de 10,9 MB / 149.476 linhas para **4,62 MB / 77.289 linhas**), passando a ser a única fonte consolidada.
- **`_INDICE_GERAL.md`:** regenerado em LF com cabeçalho de metadados e contagem exata de tabelas e colunas.
- **`scripts/normalize_dictionary.py`:** atualizado para converter tabelas de largura fixa em Markdown de forma idempotente, além de limpar `NaN` e normalizar LF.

### Adicionado

- **`schema_metadata.json`:** registro estruturado de metadados da extração (`winthor_version`, `extracted_at`, `extraction_routine`, `last_build_at` e contagens automáticas).
- **`scripts/build_dictionary.py`:** script para registrar metadados via CLI, regenerar `llms-full.txt` e `_INDICE_GERAL.md`, e validar integridade do repositório (`--check`).

### Removido

- **`DICIONARIO_WINTHOR_COMPLETO.md`:** removido por duplicidade com `llms-full.txt`.

### Corrigido

- **`llms.txt`:** corrigidos 7 links quebrados (`PCUSUR.md` → `PCUSUARI.md`, `PCCANOPED.md` → `PCMOTCANCPED.md`, `PCPEDCOMP.md` → `PCPEDIDO.md`, `PCITEMCOMP.md` → `PCITEM.md`, `PCNFENTI.md` → referência a `PCMOV.md` / `PCNFENTXML.md`, `PCINVENTI.md` → `PCINVENTITENS.md`, `PCFISCAL.md` → `PCCONTROLELIVROFISCAL.md`).
- **`README.md`, `ai.txt` e `CONTRIBUTING.md`:** removidas referências desatualizadas aos `NaN` pendentes e à duplicata `DICIONARIO_WINTHOR_COMPLETO.md`, e atualizadas contagens (52.188 colunas, 77.289 linhas em `llms-full.txt`) e instruções de build/validação.

## 2026-12-06

### Corrigido

- Removidos os marcadores `NaN` em todos os arquivos de tabela e consolidados: 215.109 marcadores trocados em 2.507 arquivos (`Sem descrição` no lugar da descrição ausente e `—` na coluna de tabela relacionada sem FK).
- Corrigido o script `scripts/normalize_dictionary.py` para tratar quebras `\r\r\n` e espaços à esquerda do nome da tabela.

## 2026-12-05

### Adicionado

- `LICENSE` (MIT), `CONTRIBUTING.md`, `CHANGELOG.md` e `scripts/normalize_dictionary.py`.
- Seções "Limitações conhecidas" e "Como usar como contexto em IAs" no `README.md`.

### Corrigido

- Links quebrados e contagens no `README.md` e `ai.txt`.

## 2026-10-07

- Documentação da tabela de referência `TIPOMERC` (rotina 203) e regra de sincronização de `tipo_merc` em `PCPRODUT.md`.

## 2026-08-10

- Criação do repositório, com o dicionário gerado automaticamente a partir do banco Oracle do WinThor.
