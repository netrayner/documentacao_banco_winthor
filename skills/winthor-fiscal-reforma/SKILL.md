---
name: winthor-fiscal-reforma
description: Especialista em tributação e Reforma Tributária (IBS, CBS, IS e Crédito Presumido) no banco Oracle do TOTVS WinThor (9.0.17.000). Use ao consultar tabelas fiscais, alíquotas, apurações ou colunas IBSCBS/CCLASSTRIB/VLCBS/ALIQCBS/ALIQIBSUF.
---

# WinThor Fiscal & Reforma Tributária Skill

Use esta skill para dúvidas fiscais, SPED, ICMS/ST/PIS/COFINS e **Reforma Tributária (IBS / CBS / IS)** no TOTVS WinThor.

## Fontes de Contexto
- **Recorte fatiado:** [`llms-fiscal-reforma.txt`](../../llms-fiscal-reforma.txt)
- **Setor de tabelas:** `tables/fiscal/` (641 tabelas)
- **Queries-modelo fiscais:**
  - [`queries/rotina_1007/manutencao_nf_entrada.md`](../../queries/rotina_1007/manutencao_nf_entrada.md) (`PCNFENT` / `PCNFBASE` / `PCMOV`)
  - [`queries/rotina_1008/manutencao_nf_saida.md`](../../queries/rotina_1008/manutencao_nf_saida.md) (`PCNFSAID` / `PCNFBASE` / `PCMOV`)
  - [`queries/rotina_1464/modelo_16_faturamento.md`](../../queries/rotina_1464/modelo_16_faturamento.md) (filtros oficiais de `CODFISCAL` e `TIPOVENDA`)

## Como Buscar no MCP `winthor-docs`
- `search_columns("CCLASSTRIB")` — classificação tributária IBS/CBS.
- `search_columns("VLCBS")` / `search_columns("ALIQCBS")` / `search_columns("ALIQIBSUF")` — valores e alíquotas.
- `search_tables("IBSCBS")` — tabelas específicas da Reforma Tributária (ex.: `PCCSTTRIBUTACAOIBSCBS`, `PCCODIGOCREDITOPRESUMIDO`).
- `get_table_profile("PCNFBASE")` / `get_table_profile("PCTRIBUT")` — porte, índices e constraints.

## Regras Práticas
- Sempre filtre `DTCANCEL IS NULL` em `PCNFENT`, `PCNFSAID` e `PCMOV`.
- Diferencie documentos via `ESPECIE` (`NF`/`NFE`, `NS`/`NFS`, `CT`/`CTE`).
- Verifique `metadata/_INDICE_PARAMETROS.md` antes de assumir comportamento tributário fixo.
