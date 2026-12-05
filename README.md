# Dicionário de Dados TOTVS WinThor (Oracle DB)

![Oracle](https://img.shields.io/badge/Database-Oracle-F80000?style=for-the-badge&logo=oracle&logoColor=white)
![TOTVS WinThor](https://img.shields.io/badge/ERP-TOTVS%20WinThor-00529B?style=for-the-badge)
![Markdown](https://img.shields.io/badge/Format-Markdown-000000?style=for-the-badge&logo=markdown&logoColor=white)
![LLM Ready](https://img.shields.io/badge/AI-LLM%20Ready-green?style=for-the-badge&logo=openai&logoColor=white)
![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)

Documentação técnica aberta do modelo relacional e do dicionário de dados do ERP **TOTVS WinThor** (Oracle Database), em arquivos Markdown — um arquivo por tabela — pensada para engenheiros de dados, desenvolvedores e assistentes de IA.

> **Não é um produto oficial da TOTVS.** TOTVS e WinThor são marcas registradas da TOTVS S.A. Este repositório documenta apenas a **estrutura** do banco (nomes de tabelas e colunas, tipos, chaves e descrições). Não contém dados de negócio, senhas, credenciais nem dados de clientes.

---

## O que tem aqui

| Item | Quantidade / tamanho |
| :--- | :--- |
| Tabelas documentadas | **2.505** arquivos `PC*.md` |
| Colunas documentadas (aprox.) | **~51.175** |
| Índice geral | [`_INDICE_GERAL.md`](_INDICE_GERAL.md) — lista navegável das 2.505 tabelas |
| Índice semântico para IA | [`llms.txt`](llms.txt) — tabelas por módulo, com PKs |
| Contexto completo para IA | [`llms-full.txt`](llms-full.txt) — 149.476 linhas, 10,9 MB |
| Dicionário consolidado | [`DICIONARIO_WINTHOR_COMPLETO.md`](DICIONARIO_WINTHOR_COMPLETO.md) — mesmo conteúdo do `llms-full.txt` |

Última atualização do conteúdo: **07/10/2026**. Versão do WinThor de origem não registrada — veja [Limitações conhecidas](#limitações-conhecidas).

---

## 🎯 Para que serve

O WinThor é muito usado no atacado-distribuidor e no varejo, e seu banco Oracle tem centenas de tabelas interligadas com prefixo `PC` (ex.: `PCPEDC`, `PCEST`, `PCPRODUT`).

Este repositório serve para:

- **Entender o schema sem abrir o banco** — estrutura de colunas, tipos (`NUMBER`, `VARCHAR2`, `DATE`), chaves primárias (PK) e estrangeiras (FK).
- **Escrever SQL e rotinas de ETL/BI** — com o contexto certo de vendas, compras, estoque, precificação e financeiro.
- **Alimentar assistentes de IA** — o formato `llms.txt` / `llms-full.txt` segue a convenção moderna de contexto para LLMs.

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
- Ou anexe `llms-full.txt` (10,9 MB) para análises sobre o schema inteiro.

---

## 📚 Módulos do ERP WinThor

| Módulo | Tabelas principais | Descrição |
| :--- | :--- | :--- |
| **Vendas & Faturamento** | [`PCPEDC`](PCPEDC.md), [`PCPEDI`](PCPEDI.md), [`PCNFSAID`](PCNFSAID.md), [`PCMOV`](PCMOV.md), [`PCCARREG`](PCCARREG.md), [`PCCLIENT`](PCCLIENT.md), [`PCCOB`](PCCOB.md) | Pedidos de venda, NFe de saída, movimentação de estoque de vendas, montagem de carga e clientes. |
| **Compras & Entradas** | [`PCPEDCOMPRAOPERLOGCAB`](PCPEDCOMPRAOPERLOGCAB.md), [`PCNFENT`](PCNFENT.md), [`PCFORNEC`](PCFORNEC.md), [`PCBONUSC`](PCBONUSC.md) | Ordens de compra, notas fiscais de entrada, bonificações e divergências de recebimento. |
| **Estoque & WMS** | [`PCEST`](PCEST.md), [`PCHISTEST`](PCHISTEST.md), [`PCESTEND`](PCESTEND.md), [`PCENDERECO`](PCENDERECO.md), [`PCMOVEND`](PCMOVEND.md), [`PCABSTECEWMS`](PCABSTECEWMS.md) | Saldo de estoque por filial, histórico diário, saldo por endereço WMS e reabastecimento. |
| **Precificação & Produtos** | [`PCPRODUT`](PCPRODUT.md), [`PCTABPR`](PCTABPR.md), [`PCPRODFILIAL`](PCPRODFILIAL.md), [`PCFILIAL`](PCFILIAL.md), [`PCEMBALAGEM`](PCEMBALAGEM.md), [`PCCATEGORIA`](PCCATEGORIA.md) | Cadastro mestre de itens, tabelas de preço por região/ST, parâmetros por filial e estrutura mercadológica. |
| **Financeiro & Fiscal** | [`PCPREST`](PCPREST.md), [`PCLANC`](PCLANC.md), [`PCBANCO`](PCBANCO.md), [`PCCONTA`](PCCONTA.md), [`PCCONTABIL`](PCCONTABIL.md), [`PCTRIBUT`](PCTRIBUT.md) | Títulos a receber, contas a pagar, tesouraria, DRE gerencial e figuras tributárias. |

> Todas as tabelas estão listadas em [`_INDICE_GERAL.md`](_INDICE_GERAL.md).

---

## 🗂️ Estrutura do repositório

```text
.
├── README.md                          # Este arquivo
├── LICENSE                            # Licença MIT
├── CONTRIBUTING.md                    # Como contribuir
├── CHANGELOG.md                       # Histórico de mudanças
├── _INDICE_GERAL.md                   # Índice navegável das 2.505 tabelas
├── llms.txt                           # Índice semântico por módulo (para IAs)
├── ai.txt                             # Instruções de contexto para agentes de IA
├── llms-full.txt                      # Dicionário completo em texto corrido
├── DICIONARIO_WINTHOR_COMPLETO.md     # Mesmo conteúdo do llms-full.txt (ver nota abaixo)
├── PCPEDC.md                          # Exemplo: uma tabela por arquivo
├── PCPRODUT.md
└── ... (2.505 arquivos PC*.md)
```

---

## ⚠️ Limitações conhecidas

- **Descrições ausentes (`NaN`)**: cerca de 51.700 linhas, em 2.496 dos arquivos de tabela, trazem `NaN` no lugar da descrição da coluna — resíduo da exportação original. `NaN` aqui significa **"descrição não disponível"**, não um valor do banco. O script [`scripts/normalize_dictionary.py`](scripts/normalize_dictionary.py) troca esse marcador por `Sem descrição` (e por `—` quando é a coluna de tabela relacionada, sem FK) e normaliza as quebras de linha.
- **Tabelas em largura fixa, não em tabelas Markdown**: o conteúdo de cada arquivo está em texto de largura fixa, e não em tabelas Markdown (`| coluna | tipo | ... |`). Funciona bem como contexto para IA, mas renderiza mal no GitHub. Converter para tabelas Markdown é um próximo passo (ver `CHANGELOG.md`).
- **Arquivo duplicado**: `llms-full.txt` e `DICIONARIO_WINTHOR_COMPLETO.md` têm conteúdo idêntico (10,9 MB cada). Mantidos por compatibilidade; a intenção é manter só o `llms-full.txt` no futuro.
- **Versão do WinThor não registrada**: a versão do ERP e a data exata da extração do schema não foram anotadas na geração. Ao regenerar o dicionário, registre versão, data e rotina de extração no `CHANGELOG.md`.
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
