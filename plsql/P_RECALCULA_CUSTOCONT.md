# ⚙️ PROCEDURE: P_RECALCULA_CUSTOCONT

**Tabelas `PC*` referenciadas:** [PCEST](../tables/estoque-wms/PCEST.md), [PCHISTEST](../tables/estoque-wms/PCHISTEST.md), [PCLISTAPROD_TMP](../tables/fiscal/PCLISTAPROD_TMP.md), [PCMOV](../tables/vendas/PCMOV.md), [PCNFENT](../tables/compras/PCNFENT.md)

### Assinaturas e Parâmetros

#### `P_RECALCULA_CUSTOCONT`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PDDTINICIO | IN | DATE |
| 2 | PDDTFIM | IN | DATE |
| 3 | PSCODFILIAL | IN | VARCHAR2 |
| 4 | PNCODPROD | IN | NUMBER |
| 5 | PSMENSAGEM | OUT | VARCHAR2 |

---
*Documentação gerada automaticamente.*
