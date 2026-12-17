# ⚙️ PROCEDURE: P_PC_CANCELA_NF_SR_ESTOQUE

**Tabelas `PC*` referenciadas:** [PCCARREG](../PCCARREG.md), [PCCONSUM](../PCCONSUM.md), [PCEMPR](../PCEMPR.md), [PCENDERECO](../PCENDERECO.md), [PCEST](../PCEST.md), [PCLANC](../PCLANC.md), [PCLOTE](../PCLOTE.md), [PCMOV](../PCMOV.md), [PCMOVEND](../PCMOVEND.md), [PCMOVLOTE](../PCMOVLOTE.md), [PCNFBASE](../PCNFBASE.md), [PCNFCAN](../PCNFCAN.md), [PCNFSAID](../PCNFSAID.md), [PCPREST](../PCPREST.md)

### Assinaturas e Parâmetros

#### `P_PC_CANCELA_NF_SR_ESTOQUE`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PNCODIGOFUNCIONARIO | IN | VARCHAR2 |
| 2 | PNNUMTRANSVENDA | IN | NUMBER |
| 3 | PVC2MOTIVOCANCEL | IN | VARCHAR2 |
| 4 | PVC2MENSSAGEM | OUT | VARCHAR2 |

---
*Documentação gerada automaticamente.*
