# Dicionário de Dados TOTVS WinThor (Oracle DB)

![Oracle](https://img.shields.io/badge/Database-Oracle-F80000?style=for-the-badge&logo=oracle&logoColor=white)
![TOTVS WinThor](https://img.shields.io/badge/ERP-TOTVS%20WinThor-00529B?style=for-the-badge)
![Markdown](https://img.shields.io/badge/Format-Markdown-000000?style=for-the-badge&logo=markdown&logoColor=white)
![LLM Ready](https://img.shields.io/badge/AI-LLM%20Ready-green?style=for-the-badge&logo=openai&logoColor=white)
![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)

Documentação técnica aberta do modelo relacional e do dicionário de dados do ERP **TOTVS WinThor** (Oracle Database), em tabelas Markdown — um arquivo por tabela — pensada para engenheiros de dados, desenvolvedores e assistentes de IA.

> **Não é um produto oficial da TOTVS.** TOTVS e WinThor são marcas registradas da TOTVS S.A. Este repositório documenta apenas a **estrutura** do banco (nomes de tabelas e colunas, tipos, chaves e descrições). Não contém dados de negócio, senhas, credenciais nem dados de clientes.

---

## O que tem aqui

| Item | Quantidade / tamanho |
| :--- | :--- |
| Tabelas documentadas | **2.647** arquivos em `tables/<setor>/` (`core`, `vendas`, `compras`, `estoque-wms`, `financeiro`, `fiscal`, `outros`) |
| Colunas documentadas | **55.736** |
| Playbook semântico para IAs | [`WINTHOR_PLAYBOOK.md`](WINTHOR_PLAYBOOK.md) — fluxos ponta a ponta, joins, armadilhas SQL e performance |
| Skill própria (`winthor-sql`) | [`skills/winthor-sql/SKILL.md`](skills/winthor-sql/SKILL.md) — skill pronta para agentes IA (compatível também com [oracle/skills](https://github.com/oracle/skills)) |
| Índice geral | [`_INDICE_GERAL.md`](_INDICE_GERAL.md) — lista navegável das 2.647 tabelas |
| Índice semântico para IA | [`llms.txt`](llms.txt) — tabelas por módulo, com PKs |
| Contextos fatiados (IA) | [`llms-core.txt`](llms-core.txt) + [`llms-vendas.txt`](llms-vendas.txt), [`llms-fiscal-reforma.txt`](llms-fiscal-reforma.txt), [`llms-compras.txt`](llms-compras.txt), [`llms-financeiro.txt`](llms-financeiro.txt), [`llms-estoque-wms.txt`](llms-estoque-wms.txt) |
| Contexto completo para IA (canônico) | [`llms-full.txt`](llms-full.txt) — 83.343 linhas, 5,00 MB |
| Metadados da extração | [`schema_metadata.json`](schema_metadata.json) — versão do WinThor, datas e contagens |
| Views do banco | [`views/_INDICE_VIEWS.md`](views/_INDICE_VIEWS.md) — **199** views com colunas e tabelas base |
| Functions / Packages PL/SQL | [`plsql/_INDICE_PLSQL.md`](plsql/_INDICE_PLSQL.md) — **334** objetos com assinaturas e dependências |
| Triggers | [`triggers/_INDICE_TRIGGERS.md`](triggers/_INDICE_TRIGGERS.md) — **429** triggers mapeadas por tabela |
| Sequences | [`sequences/_INDICE_SEQUENCES.md`](sequences/_INDICE_SEQUENCES.md) — **928** sequences Oracle |
| Índices (`PC*`) | [`indexes/_INDICE_INDEXES.md`](indexes/_INDICE_INDEXES.md) — **3.383** índices para performance SQL |
| Types / Jobs / MViews / Synonyms | [`types/`](types/_INDICE_TYPES.md) (**150**), [`jobs/`](jobs/_INDICE_JOBS.md) (**3**), [`mviews/`](mviews/_INDICE_MVIEWS.md) (**2**), [`synonyms/`](synonyms/_INDICE_SYNONYMS.md) (**1**) |
| Metadados de negócio (`metadata/`) | [`CHECKs`](metadata/_INDICE_CHECK_CONSTRAINTS.md) (**184**), [`Stats`](metadata/_INDICE_TABLE_STATS.md) (**2.645**), [`Rotinas`](metadata/_INDICE_ROTINAS.md) (**1.582**), [`Parâmetros`](metadata/_INDICE_PARAMETROS.md) (**2.418**), [`WMS`](metadata/_INDICE_PARAMETROS_WMS.md) (**230**) |

Última atualização do repositório: **22/12/2026** (WinThor **`9.0.17.000`**, extração Oracle **`2026-12-17`**). Veja [`schema_metadata.json`](schema_metadata.json) e [Limitações conhecidas](#limitações-conhecidas).

---

## 🎯 Para que serve

O WinThor é muito usado no atacado-distribuidor e no varejo, e seu banco Oracle tem centenas de tabelas interligadas com prefixo `PC` (ex.: `PCPEDC`, `PCEST`, `PCPRODUT`).

Este repositório serve para:

- **Entender o schema sem abrir o banco** — estrutura de colunas, tipos (`NUMBER`, `VARCHAR2`, `DATE`), chaves primárias (PK) e estrangeiras (FK) com links clicáveis entre tabelas.
- **Escrever SQL e rotinas de ETL/BI** — com o contexto certo de vendas, compras, estoque, precificação e financeiro.
- **Alimentar assistentes de IA** — o formato `llms.txt` / `llms-full.txt` segue a convenção moderna de contexto para LLMs, em Markdown compacto.

---

## 🤖 Como usar como contexto em IAs

### No Grok / Grok Build

Adicione o repositório como contexto do projeto e peça, por exemplo, para gerar uma consulta ou uma ferramenta de consulta ao dicionário:

```text
Atue como um Engenheiro de Dados especialista em TOTVS WinThor (Oracle).
Consulte o arquivo llms.txt e monte uma query SQL que retorne o total vendido
(Faturamento) por Filial e por Supervisor no mês atual, juntando PCPEDC,
PCPEDI e PCSUPERV. Trate as datas usando TRUNC(PCPEDC.DATA).
```

### No Cursor / Continue / Copilot (IDE)

- Adicione este repositório ao projeto.
- Use a tag `@llms.txt` ou `@PCPEDC.md` no chat para dar o contexto exato do ERP.

### No ChatGPT / Claude / Gemini (web)

- Cole o conteúdo de `llms.txt` para contextualizar a IA sobre as regras do WinThor.
- Anexe um recorte modular conforme a tarefa (`llms-core.txt`, `llms-vendas.txt`, `llms-fiscal-reforma.txt`, `llms-compras.txt`, `llms-financeiro.txt` ou `llms-estoque-wms.txt`) — muito mais rápido e econômico que o arquivo completo.
- Ou anexe `llms-full.txt` (4,99 MB) apenas para análises sobre o schema inteiro.

### Via Servidor MCP Local (Cursor / Claude Desktop / Antigravity)

O repositório inclui um servidor MCP em Python puro (zero dependências externas) com busca instantânea em **SQLite FTS5** (`scripts/mcp_server.py`):

```json
{
  "mcpServers": {
    "winthor-docs": {
      "command": "python3",
      "args": ["/caminho/para/documentacao_banco_winthor/scripts/mcp_server.py"]
    }
  }
}
```

Tools expostas: `get_table`, `search_columns`, `search_tables`, `get_related` e `search_objects`.

---

## 📚 Módulos do ERP WinThor

| Módulo | Tabelas principais | Descrição |
| :--- | :--- | :--- |
| **Vendas & Faturamento** | [`PCPEDC`](tables/vendas/PCPEDC.md), [`PCPEDI`](tables/vendas/PCPEDI.md), [`PCNFSAID`](tables/vendas/PCNFSAID.md), [`PCMOV`](tables/vendas/PCMOV.md), [`PCCARREG`](tables/vendas/PCCARREG.md), [`PCCLIENT`](tables/core/PCCLIENT.md), [`PCCOB`](tables/core/PCCOB.md), [`PCUSUARI`](tables/core/PCUSUARI.md) | Pedidos de venda, NFe de saída, movimentação de estoque de vendas, montagem de carga, clientes e RCAs. |
| **Compras & Entradas** | [`PCPEDIDO`](tables/compras/PCPEDIDO.md), [`PCITEM`](tables/compras/PCITEM.md), [`PCNFENT`](tables/compras/PCNFENT.md), [`PCFORNEC`](tables/core/PCFORNEC.md), [`PCBONUSC`](tables/compras/PCBONUSC.md) | Pedidos de compra, itens de compra, notas fiscais de entrada, bonificações e divergências de recebimento. |
| **Estoque & WMS** | [`PCEST`](tables/estoque-wms/PCEST.md), [`PCHISTEST`](tables/estoque-wms/PCHISTEST.md), [`PCESTEND`](tables/estoque-wms/PCESTEND.md), [`PCENDERECO`](tables/estoque-wms/PCENDERECO.md), [`PCMOVEND`](tables/estoque-wms/PCMOVEND.md), [`PCABSTECEWMS`](tables/estoque-wms/PCABSTECEWMS.md) | Saldo de estoque por filial, histórico diário, saldo por endereço WMS e reabastecimento. |
| **Precificação & Produtos** | [`PCPRODUT`](tables/core/PCPRODUT.md), [`PCTABPR`](tables/vendas/PCTABPR.md), [`PCPRODFILIAL`](tables/outros/PCPRODFILIAL.md), [`PCFILIAL`](tables/core/PCFILIAL.md), [`PCEMBALAGEM`](tables/core/PCEMBALAGEM.md), [`PCCATEGORIA`](tables/core/PCCATEGORIA.md) | Cadastro mestre de itens, tabelas de preço por região/ST, parâmetros por filial e estrutura mercadológica. |
| **Financeiro & Fiscal** | [`PCPREST`](tables/financeiro/PCPREST.md), [`PCLANC`](tables/financeiro/PCLANC.md), [`PCBANCO`](tables/core/PCBANCO.md), [`PCCONTA`](tables/financeiro/PCCONTA.md), [`PCCONTABIL`](tables/financeiro/PCCONTABIL.md), [`PCTRIBUT`](tables/fiscal/PCTRIBUT.md) | Títulos a receber, contas a pagar, tesouraria, DRE gerencial e figuras tributárias. |

> Todas as tabelas estão listadas em [`_INDICE_GERAL.md`](_INDICE_GERAL.md).

---

## 🗂️ Estrutura do repositório

```text
.
├── README.md                          # Este arquivo
├── LICENSE                            # Licença MIT
├── CONTRIBUTING.md                    # Como contribuir
├── CHANGELOG.md                       # Histórico de mudanças
├── schema_metadata.json               # Metadados (versão WinThor, datas e contagens)
├── _INDICE_GERAL.md                   # Índice navegável das 2.647 tabelas
├── llms.txt                           # Índice semântico por módulo (para IAs)
├── ai.txt                             # Instruções de contexto para agentes de IA
├── llms-full.txt                      # Dicionário consolidado canônico (Markdown)
├── scripts/
│   ├── normalize_dictionary.py        # Normaliza NaN/LF e converte para Markdown
│   ├── build_dictionary.py            # Regenera llms-full.txt, llms-*.txt, _INDICE_GERAL.md e valida
│   ├── build_search_index.py          # Gera índice SQLite FTS5 local (winthor_index.db, gitignored)
│   ├── mcp_server.py                  # Servidor MCP stdio (zero dependências externas)
│   ├── extract_schema_oracle.sql      # Extração completa de tabelas/colunas do Oracle
│   ├── sync_schema.py                 # Diff e sincronização automática do schema Oracle
│   ├── extract_objects_oracle.sql     # Extração de Views, PL/SQL e Triggers (USER_*)
│   ├── build_objects_docs.py          # Gera docs em views/, plsql/ e triggers/
│   ├── extract_comments_oracle.sql    # Extração de comentários de tabelas/views e PL/SQL
│   └── import_comments.py             # Importa comentários para PC*.md, views/ e plsql/
├── views/                             # 199 views do WinThor + _INDICE_VIEWS.md
├── plsql/                             # 334 functions/procedures/packages + _INDICE_PLSQL.md
├── triggers/                          # _INDICE_TRIGGERS.md (429 triggers)
├── PCPEDC.md                          # Exemplo: uma tabela por arquivo
├── PCPRODUT.md
└── ... (2.647 arquivos PC*.md)
```

---

## 🛠️ Manutenção e novas extrações

Ao importar novas tabelas ou atualizar o dicionário a partir do Oracle WinThor:

```bash
# 1. Normaliza quebras de linha, remove NaN e converte tabelas para Markdown
python3 scripts/normalize_dictionary.py

# 2. Regenera llms-full.txt, _INDICE_GERAL.md e registra versão/data em schema_metadata.json
python3 scripts/build_dictionary.py \
  --winthor-version "31.0.x" \
  --extracted-at "2026-12-16" \
  --extraction-routine "Consulta Oracle ALL_TAB_COLUMNS / ALL_CONSTRAINTS"

# 3. Valida integridade (0 NaN, 0 links quebrados, contagens sincronizadas)
python3 scripts/build_dictionary.py --check
```

---

## ⚠️ Limitações conhecidas

- **Descrições ausentes (`Sem descrição`)**: colunas que não possuíam comentário no dicionário Oracle original estão marcadas como `Sem descrição` (os antigos marcadores `NaN` foram totalmente removidos em 06/12/2026). Contribuições com descrições reais conferidas no WinThor são bem-vindas.
- **Versão do WinThor registrada**: a extração atual corresponde ao WinThor **`9.0.17.000`** (`2026-12-17`), registrada em [`schema_metadata.json`](schema_metadata.json). A cada nova extração, atualize via `scripts/build_dictionary.py --winthor-version ...`.
- **Sem dados de negócio**: este repositório documenta o schema, não os dados. Nenhuma linha de pedido, cliente ou título está aqui.

---

## 🤝 Contribuindo

Contribuições são bem-vindas — correção de descrição de coluna, inclusão de tabela faltante ou melhoria de documentação. Veja [`CONTRIBUTING.md`](CONTRIBUTING.md).

---

## 🌐 Publicação via GitHub Pages

Para disponibilizar a documentação via HTTP/HTTPS (permitindo que IAs web e crawlers acessem os arquivos diretamente):

1. Vá até **Settings** do repositório no GitHub.
2. Na barra lateral, selecione **Pages**.
3. Em **Build and deployment** → **Source**, selecione `Deploy from a branch`.
4. Em **Branch**, escolha `main` e a pasta `/ (root)`.
5. Clique em **Save**. A URL gerada será algo como `https://netrayner.github.io/documentacao_banco_winthor/llms.txt`.

---

## 📝 Licença

Este projeto está sob a licença MIT — veja [`LICENSE`](LICENSE). TOTVS e WinThor são marcas registradas da TOTVS S.A.; a licença cobre a documentação produzida neste repositório, não o software WinThor.
