# ⚙️ PACKAGE: PKG_CANCELA_PEDIDO

**Tabelas `PC*` referenciadas:** [PCCARREG](../PCCARREG.md), [PCCERTIFIC](../PCCERTIFIC.md), [PCCLIENT](../PCCLIENT.md), [PCCONSUM](../PCCONSUM.md), [PCCONTROI](../PCCONTROI.md), [PCEMPR](../PCEMPR.md), [PCEST](../PCEST.md), [PCFALTA](../PCFALTA.md), [PCFILIAL](../PCFILIAL.md), [PCINDC](../PCINDC.md), [PCITEMROLO](../PCITEMROLO.md), [PCLOTE](../PCLOTE.md), [PCNFCAN](../PCNFCAN.md), [PCNFCANITEM](../PCNFCANITEM.md), [PCPEDC](../PCPEDC.md), [PCPEDI](../PCPEDI.md), [PCPEDICESTA](../PCPEDICESTA.md), [PCPEDITEMP](../PCPEDITEMP.md), [PCPRODUT](../PCPRODUT.md), [PCUSUARI](../PCUSUARI.md), [PCVEICUL](../PCVEICUL.md), [PCVENDACONSUM](../PCVENDACONSUM.md), [PCWMS](../PCWMS.md)

### Assinaturas e Parâmetros

#### `PKG_CANCELA_PEDIDO`

*Sem parâmetros.*

#### `PRC_CANCELA`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_NUMPED | IN | NUMBER |
| 2 | P_CODFUNC | IN | NUMBER |
| 3 | P_MOTIVO | IN | VARCHAR2 |
| 4 | P_CODMOTIVO | IN | NUMBER |
| 5 | P_MENSAGEM | OUT | VARCHAR2 |
| 6 | P_CANCELADO | OUT | VARCHAR2 |

---
*Documentação gerada automaticamente.*
