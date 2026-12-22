# ⚙️ PROCEDURE: P_GERA_RESSARCIMENTO_NACIONAL

**Tabelas `PC*` referenciadas:** [PCDADOSGENERICOS](../tables/outros/PCDADOSGENERICOS.md), [PCDADOSXML](../tables/fiscal/PCDADOSXML.md), [PCHISTEST](../tables/estoque-wms/PCHISTEST.md), [PCLISTAPROD_TMP](../tables/fiscal/PCLISTAPROD_TMP.md), [PCMOV](../tables/vendas/PCMOV.md), [PCMOVCOMPLE](../tables/vendas/PCMOVCOMPLE.md), [PCMOVTEMP](../tables/outros/PCMOVTEMP.md), [PCNFENT](../tables/compras/PCNFENT.md), [PCNFSAID](../tables/vendas/PCNFSAID.md), [PCPRODFILIAL](../tables/outros/PCPRODFILIAL.md), [PCPRODUT](../tables/core/PCPRODUT.md), [PCRESSARCIMENTONACIONAL](../tables/outros/PCRESSARCIMENTONACIONAL.md)

### Assinaturas e Parâmetros

#### `P_GERA_RESSARCIMENTO_NACIONAL`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PCODFILIAL | IN | VARCHAR2 |
| 2 | PDTINICIAL | IN | DATE |
| 3 | PDTFINAL | IN | DATE |
| 4 | PRESTITUI_COMPL_INT_CONS_FINAL | IN | VARCHAR2 |
| 5 | PCODPRODUTO | IN | NUMBER |
| 6 | PATUALIZAMEDIADIASEGUINTEENT | IN | VARCHAR2 |
| 7 | MSG | OUT | VARCHAR2 |

---
*Documentação gerada automaticamente.*
