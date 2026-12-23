# 🧠 WinThor SQL & ERP Playbook (Guia Semântico para IAs e Analistas)

Guia compacto e de alto sinal para consultar o banco Oracle do **TOTVS WinThor** (`9.0.17.000`) com baixo risco de alucinação, joins corretos e boa performance.

> **Onde buscar detalhes completos:**
> - **Queries-modelo oficiais:** `queries/rotina_1464/modelo_16_faturamento.md` (faturamento), `queries/rotina_111/faturamento_lucro_drilldown.md` (vendas/devolução/lucro), `queries/rotina_124/balancete_caixa_competencia.md` (balancete caixa/competência), `queries/rotina_125/balancete_12_meses.md` (balancete 12 meses), `queries/rotina_750/contas_a_pagar.md` (contas a pagar), `queries/rotina_1007/manutencao_nf_entrada.md` (NF entrada), `queries/rotina_1008/manutencao_nf_saida.md` (NF saída), `queries/rotina_336/liberacao_e_bloqueio_pedidos.md` (bloqueio/liberação) e `queries/rotina_220/pedidos_de_compra.md` (pedidos de compra)
> - **Tabelas (por setor):** `tables/core/`, `tables/vendas/`, `tables/compras/`, `tables/estoque-wms/`, `tables/financeiro/`, `tables/fiscal/`, `tables/outros/`
> - **Objetos Oracle:** `views/`, `plsql/`, `triggers/`, `sequences/`, `indexes/`, `types/`, `jobs/`, `mviews/`, `synonyms/`
> - **Metadados de negócio:** `metadata/_INDICE_ROTINAS.md`, `metadata/_INDICE_PARAMETROS.md`, `metadata/_INDICE_PARAMETROS_WMS.md`, `metadata/_INDICE_CHECK_CONSTRAINTS.md`, `metadata/_INDICE_TABLE_STATS.md`
> - **Contextos fatiados para IA:** `llms-core.txt`, `llms-vendas.txt`, `llms-compras.txt`, `llms-estoque-wms.txt`, `llms-financeiro.txt`, `llms-fiscal-reforma.txt`

---

## 1. Fluxos Ponta a Ponta do WinThor

```text
[Vendas]   PCORCAVENDAC/I -> PCPEDC/PCPEDI -> PCCARREG -> PCNFSAID -> PCMOV -> PCPREST
[Compras]  PCPEDIDO/PCITEM -> PCBONUSC/I -> PCNFENT/PCESTCOM -> PCMOV -> PCLANC
[Estoque]  PCEST (saldo atual) <- PCMOV (movimentação) | WMS: PCENDERECO / PCMOVENDPEND
[Financeiro] PCPREST (receber) | PCLANC (pagar/DRE) -> PCCONTA -> PCGRUPO -> PCAUXLAN
[Fiscal]   PCTRIBUT / PCTRIBFIGURA / PCCSTTRIBUTACAOIBSCBS -> PCNFBASE / PCAPURACAOFISCAL*
```

### Joins Canônicos
- **Pedido → Itens:** `PCPEDC.NUMPED = PCPEDI.NUMPED`
- **Pedido → Nota de Saída:** `PCPEDC.NUMTRANSVENDA = PCNFSAID.NUMTRANSVENDA`
- **Nota de Saída → Movimento de Itens:** `PCNFSAID.NUMTRANSVENDA = PCMOV.NUMTRANSVENDA`
- **Nota de Entrada → Movimento:** `PCNFENT.NUMTRANSENT = PCMOV.NUMTRANSENT`
- **Cliente / Produto / Filial / RCA:**
  - `PCCLIENT.CODCLI`
  - `PCPRODUT.CODPROD`
  - `PCFILIAL.CODIGO` (**`VARCHAR2(2)`**, nunca compare como número sem `LPAD`/`TO_CHAR`!)
  - `PCUSUARI.CODUSUR`

---

## 2. Armadilhas Clássicas de SQL no WinThor

1. **Registros cancelados:** sempre verifique `DTCANCEL IS NULL` em `PCPEDC`, `PCNFSAID`, `PCNFENT`, `PCMOV` (e `DTFECHA IS NOT NULL` / `DTPAG IS NOT NULL` no financeiro conforme a análise).
2. **`CODFILIAL` é string:** use `'1'`, `'2'` (ou `'01'` conforme o cadastro) — nunca `WHERE CODFILIAL = 1` (evita conversão implícita que desabilita índice).
3. **`NUMPED` vs `NUMTRANSVENDA`:**
   - Um pedido pode ser faturado parcialmente ou gerar transação própria. Use `NUMTRANSVENDA` para ligar `PCNFSAID`, `PCMOV` e `PCPREST`.
4. **Tipo de operação em `PCMOV` (`CODOPER`):**
   - Mistura vendas (`S`), devoluções (`ED`), entradas (`E`), transferências, bonificações e ajustes. Sempre filtre `CODOPER` ao somar faturamento ou CMV.
5. **Reforma Tributária (IBS / CBS / IS):**
   - Colunas e tabelas novas estão concentradas em `llms-fiscal-reforma.txt` e `tables/fiscal/` (`IBSCBS`, `CCLASSTRIB`, `VLCBS`, `ALIQCBS`, `ALIQIBSUF`).
6. **Sequences em `INSERT`:**
   - Nunca use `MAX(id) + 1`. Consulte `sequences/_INDICE_SEQUENCES.md` (ex.: `DFSEQ_PCMOV`, `DFSEQ_PCLANC`, `DFSEQ_PCPEDC`).

---

## 3. Regras de Performance (Tabelas Gigantes)

Com base em `metadata/_INDICE_TABLE_STATS.md`, evite qualquer `SELECT` sem filtro seletivo (data/filial/chave indexada) nessas tabelas:

| Tabela | Linhas (`NUM_ROWS`) | Cuidado |
| :--- | ---: | :--- |
| `PCLOGALTERACAODADOS` | ~182,7M | Log de auditoria — sempre filtrar por data e tabela |
| `PCLOGSALDO` | ~86,6M | Log de saldo — filtrar por período e filial |
| `PCPARAMFAT` | ~79,3M | Histórico de parâmetros de faturamento |
| `PCLOG_INTEGRADORA` | ~77,8M | Logs de integração |
| `PCLOGPKG_ESTOQUE` | ~72,8M | Log interno de package de estoque |
| `PCLOGESTOQUE` | ~45,9M | Log de estoque |
| `PCLOGJOB` | ~40,8M | Log de jobs |
| `PCHISTESTCIAP` | ~29,9M | Histórico fiscal CIAP |
| `PCLOGLANCAMENTO` | ~26,4M | Log de lançamentos financeiros |
| `PCMOVENDPENDLOG` | ~20,1M | Log de endereçamento pendente WMS |

> **Dica:** antes de escrever `WHERE`/`JOIN` em tabelas grandes (`PCMOV`, `PCPEDI`, `PCNFSAID`, `PCPREST`), consulte `indexes/_INDICE_INDEXES.md` (ou via MCP `search_objects("<TABELA>", "INDEX")`) para usar as colunas já indexadas.

---

## 4. Como Usar o Servidor MCP (`winthor-docs`)

| Pergunta | Tool recomendada |
| :--- | :--- |
| Estrutura de uma tabela ou coluna | `get_table("PCPEDC", column_filter="...")` |
| Onde fica uma coluna (ex.: `CCLASSTRIB`) | `search_columns("CCLASSTRIB")` |
| Qual tabela guarda um conceito | `search_tables("devolução")` |
| FKs, views, PL/SQL e triggers ligados | `get_related("PCPRODUT")` |
| Sequences, índices, checks, stats | `search_objects("PCMOV", "INDEX")` / `STATS` / `SEQUENCE` |
| Qual rotina faz X | `search_objects("1301", "ROTINA")` |
| Qual parâmetro controla Y | `search_objects("ABASTECERLOJA", "PARAMETRO_WMS")` / `PARAMETRO` |
