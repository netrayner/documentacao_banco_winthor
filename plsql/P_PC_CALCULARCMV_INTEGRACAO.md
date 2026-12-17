# ⚙️ PROCEDURE: P_PC_CALCULARCMV_INTEGRACAO

**Tabelas `PC*` referenciadas:** [PCCLIENT](../PCCLIENT.md), [PCCONSUM](../PCCONSUM.md), [PCEMBALAGEM](../PCEMBALAGEM.md), [PCEST](../PCEST.md), [PCPARAMFILIAL](../PCPARAMFILIAL.md), [PCPRODUT](../PCPRODUT.md), [PCREGIAO](../PCREGIAO.md), [PCTRIBUT](../PCTRIBUT.md)

### Assinaturas e Parâmetros

#### `P_PC_CALCULARCMV_INTEGRACAO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_CODCLI | IN | NUMBER |
| 2 | P_CODST | IN | NUMBER |
| 3 | P_CODAUXILIAR | IN | NUMBER |
| 4 | P_CODFILIAL | IN | VARCHAR2 |
| 5 | P_PVENDA | IN | NUMBER |
| 6 | P_CUSTOFINEST | OUT | NUMBER |
| 7 | P_VLCUSTOREAL | OUT | NUMBER |
| 8 | P_VLCUSTOFIN | OUT | NUMBER |
| 9 | P_VLCUSTOREP | OUT | NUMBER |
| 10 | P_VLCUSTOCONT | OUT | NUMBER |
| 11 | P_RETORNO | OUT | VARCHAR2 |

---
*Documentação gerada automaticamente.*
