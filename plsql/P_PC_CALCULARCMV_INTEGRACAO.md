# ⚙️ PROCEDURE: P_PC_CALCULARCMV_INTEGRACAO

**Tabelas `PC*` referenciadas:** [PCCLIENT](../tables/core/PCCLIENT.md), [PCCONSUM](../tables/outros/PCCONSUM.md), [PCEMBALAGEM](../tables/core/PCEMBALAGEM.md), [PCEST](../tables/estoque-wms/PCEST.md), [PCPARAMFILIAL](../tables/outros/PCPARAMFILIAL.md), [PCPRODUT](../tables/core/PCPRODUT.md), [PCREGIAO](../tables/core/PCREGIAO.md), [PCTRIBUT](../tables/fiscal/PCTRIBUT.md)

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
