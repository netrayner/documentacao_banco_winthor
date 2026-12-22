# ⚙️ FUNCTION: FNC_DADOS_CAMPANHAS

**Tabelas `PC*` referenciadas:** [PCAUTORI](../tables/outros/PCAUTORI.md), [PCAUXVERBACUMULATIVAPROD](../tables/financeiro/PCAUXVERBACUMULATIVAPROD.md), [PCBRINDEEX](../tables/vendas/PCBRINDEEX.md), [PCDESCONTO](../tables/vendas/PCDESCONTO.md), [PCDESCONTOC](../tables/vendas/PCDESCONTOC.md), [PCDESCONTOLOG](../tables/vendas/PCDESCONTOLOG.md), [PCORIGEMPRECO](../tables/vendas/PCORIGEMPRECO.md), [PCPEDI](../tables/vendas/PCPEDI.md), [PCPRECOPROM](../tables/vendas/PCPRECOPROM.md), [PCPRECOPROMLOG](../tables/vendas/PCPRECOPROMLOG.md)

### Assinaturas e Parâmetros

#### `FNC_DADOS_CAMPANHAS`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | P_NUMVERBACAMPANHA | IN | NUMBER |
| 2 | P_NUMPED | IN | NUMBER |
| 3 | P_CODPROD | IN | NUMBER |
| 4 | P_NUMSEQ | IN | NUMBER |
| 5 | P_DTINICIOVIGENCIA | OUT | DATE |
| 6 | P_DTFIMVIGENCIA | OUT | DATE |
| 7 | P_MSG_RETORNO | OUT | VARCHAR2 |
| 8 | P_VLAPLICUNITARIO | OUT | NUMBER |

---
*Documentação gerada automaticamente.*
