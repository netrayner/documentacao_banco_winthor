---
name: winthor-sql
description: Especialista em SQL Oracle para o ERP TOTVS WinThor (schema 9.0.17.000). Use ao gerar, revisar, otimizar ou explicar consultas SQL, joins, indicadores de faturamento/estoque/financeiro/fiscal, rotinas ou parâmetros do WinThor.
---

# WinThor SQL Skill

Use esta skill sempre que trabalhar com queries Oracle, análises de dados, BI/ETL ou dúvidas sobre o banco de dados do **TOTVS WinThor**.

## Fluxo de Consulta Recomendado

1. **Comece pelo contexto semântico:** leia [`WINTHOR_PLAYBOOK.md`](../../WINTHOR_PLAYBOOK.md) para joins canônicos, armadilhas clássicas e lista das tabelas gigantes.
2. **Use o MCP `winthor-docs` (quando disponível):**
   - `get_table_profile("TABELA")` — visão rápida com porte (`NUM_ROWS`), índices, checks e sequences.
   - `get_table("TABELA", column_filter="...")` — estrutura detalhada de colunas.
   - `search_columns("TERMO")` / `search_tables("TERMO")` — descoberta por conceito ou coluna.
   - `get_related("TABELA")` — FKs, views, PL/SQL e triggers conectados.
   - `search_objects("TERMO", object_type="...")` — busca em `SEQUENCE`, `INDEX`, `CHECK`, `STATS`, `ROTINA`, `PARAMETRO`, `PARAMETRO_WMS`, `VIEW`, `TRIGGER`, `FUNCTION`, `PROCEDURE`, `PACKAGE`.
3. **Aproveite as queries-modelo oficiais em `queries/`:**
   - Vendas/Faturamento: `1464`, `111`, `147`, `336`
   - Compras: `220`
   - Estoque: `103`, `105`
   - Financeiro/Cobrança: `124`, `125`, `154`, `118`, `120`, `750`
   - Fiscal: `1007`, `1008`

## Regras de Ouro (Oracle + WinThor)

- **Cancelamentos:** sempre filtre `DTCANCEL IS NULL` em `PCPEDC`, `PCNFSAID`, `PCNFENT`, `PCMOV` e `PCLANC`.
- **`CODFILIAL` é `VARCHAR2(2)`:** compare sempre como string (`'1'`, `'01'`), nunca como número (`= 1`), para não invalidar índices.
- **`NUMPED` vs `NUMTRANSVENDA`:** use `NUMTRANSVENDA` para ligar `PCNFSAID`, `PCMOV` e `PCPREST`; `NUMPED` liga `PCPEDC` ↔ `PCPEDI`.
- **Faturamento oficial:** aplique os filtros da Rotina 1464 (`CODOPER NOT IN ('SR','SO')`, `TIPOVENDA NOT IN ('SR','DF')`, `CODFISCAL NOT IN (522,622,722,532,632,732)`, `CONDVENDA NOT IN (4,8,10,13,20,98,99)`).
- **Performance:** antes de consultar tabelas de log ou movimentação pesada (`PCMOV`, `PCLOGALTERACAODADOS`, `PCLOGSALDO`, `PCLOGESTOQUE`), verifique `indexes/_INDICE_INDEXES.md` e `metadata/_INDICE_TABLE_STATS.md`, e filtre sempre por **data + filial**.
- **Sem `PCLIB` por padrão:** queries para BI/ETL/SQL fora do ERP não devem incluir filtros de permissão `PCLIB` (a menos que o usuário peça explicitamente).
- **Segurança:** nunca sugira `UPDATE`/`DELETE` direto em tabelas transacionais (`PCPEDC`, `PCPEDI`, `PCMOV`, `PCNFSAID`, `PCNFENT`, `PCLANC`, `PCPREST`) sem alertar para usar a rotina/API oficial.
- **Inserts:** nunca use `MAX(id) + 1`; consulte `sequences/_INDICE_SEQUENCES.md`.
