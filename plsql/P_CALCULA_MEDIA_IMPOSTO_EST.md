# ⚙️ PROCEDURE: P_CALCULA_MEDIA_IMPOSTO_EST

**Tabelas `PC*` referenciadas:** [PCHISTEST](../PCHISTEST.md), [PCLISTAPROD_TMP](../PCLISTAPROD_TMP.md), [PCMOV](../PCMOV.md), [PCMOVCOMPLE](../PCMOVCOMPLE.md), [PCNFENT](../PCNFENT.md)

### Assinaturas e Parâmetros

#### `P_CALCULA_MEDIA_IMPOSTO_EST`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PCODFILIAL | IN | VARCHAR2 |
| 2 | PDTINICIAL | IN | DATE |
| 3 | PDTFINAL | IN | DATE |
| 4 | PCALCULAMEDIACOMBASEQTDESTOQUE | IN | VARCHAR2 |
| 5 | PATUALIZAMEDIADIASEGUINTEENT | IN | VARCHAR2 |
| 6 | PQTMESES_ENT | IN | NUMBER |
| 7 | MSG | OUT | VARCHAR2 |

---
*Documentação gerada automaticamente.*
