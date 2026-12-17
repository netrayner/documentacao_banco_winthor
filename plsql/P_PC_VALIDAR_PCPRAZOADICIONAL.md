# ⚙️ PROCEDURE: P_PC_VALIDAR_PCPRAZOADICIONAL

**Tabelas `PC*` referenciadas:** [PCCLIENT](../PCCLIENT.md), [PCNFSAID](../PCNFSAID.md), [PCPEDC](../PCPEDC.md), [PCPLPAG](../PCPLPAG.md), [PCPRAZOADICIONAL](../PCPRAZOADICIONAL.md), [PCREGIAO](../PCREGIAO.md), [PCSUPERV](../PCSUPERV.md), [PCUSUARI](../PCUSUARI.md)

### Assinaturas e Parâmetros

#### `P_PC_VALIDAR_PCPRAZOADICIONAL`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PDTDATA | IN | DATE |
| 2 | PDNUMREGIAO | IN | NUMBER |
| 3 | PDCODCLI | IN | NUMBER |
| 4 | PDCODUSUR | IN | NUMBER |
| 5 | PSORIGEMPEDIDO | IN | VARCHAR2 |
| 6 | PDCODPLPAG | IN | NUMBER |
| 7 | PNVLTOTAL | IN | NUMBER |
| 8 | PSCODFILIAL | IN | VARCHAR2 |
| 9 | PSMENSAGEM | OUT | VARCHAR2 |
| 10 | PDNUMDIAS | OUT | NUMBER |

---
*Documentação gerada automaticamente.*
