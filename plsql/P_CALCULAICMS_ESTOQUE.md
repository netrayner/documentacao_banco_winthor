# ⚙️ PROCEDURE: P_CALCULAICMS_ESTOQUE

**Tabelas `PC*` referenciadas:** [PCCLIENT](../PCCLIENT.md), [PCHISTEST](../PCHISTEST.md), [PCMOV](../PCMOV.md), [PCNFENT](../PCNFENT.md), [PCNFSAID](../PCNFSAID.md), [PCTEMP_ENTRADA_ESTOQUE](../PCTEMP_ENTRADA_ESTOQUE.md)

### Assinaturas e Parâmetros

#### `P_CALCULAICMS_ESTOQUE`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PCODFILIAL | IN | VARCHAR2 |
| 2 | PDTESTOQUE | IN | DATE |
| 3 | PDATAINICIAL | IN | DATE |
| 4 | PDATAFINAL | IN | DATE |
| 5 | PTIPOREG88MG | IN | NUMBER |
| 6 | MSG | OUT | VARCHAR2 |

---
*Documentação gerada automaticamente.*
