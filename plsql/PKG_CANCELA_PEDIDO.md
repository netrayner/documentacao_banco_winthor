# ⚙️ PACKAGE: PKG_CANCELA_PEDIDO

**Tabelas `PC*` referenciadas:** [PCCARREG](../tables/vendas/PCCARREG.md), [PCCERTIFIC](../tables/outros/PCCERTIFIC.md), [PCCLIENT](../tables/core/PCCLIENT.md), [PCCONSUM](../tables/outros/PCCONSUM.md), [PCCONTROI](../tables/outros/PCCONTROI.md), [PCEMPR](../tables/core/PCEMPR.md), [PCEST](../tables/estoque-wms/PCEST.md), [PCFALTA](../tables/outros/PCFALTA.md), [PCFILIAL](../tables/core/PCFILIAL.md), [PCINDC](../tables/outros/PCINDC.md), [PCITEMROLO](../tables/outros/PCITEMROLO.md), [PCLOTE](../tables/estoque-wms/PCLOTE.md), [PCNFCAN](../tables/fiscal/PCNFCAN.md), [PCNFCANITEM](../tables/fiscal/PCNFCANITEM.md), [PCPEDC](../tables/vendas/PCPEDC.md), [PCPEDI](../tables/vendas/PCPEDI.md), [PCPEDICESTA](../tables/fiscal/PCPEDICESTA.md), [PCPEDITEMP](../tables/vendas/PCPEDITEMP.md), [PCPRODUT](../tables/core/PCPRODUT.md), [PCUSUARI](../tables/core/PCUSUARI.md), [PCVEICUL](../tables/core/PCVEICUL.md), [PCVENDACONSUM](../tables/vendas/PCVENDACONSUM.md), [PCWMS](../tables/estoque-wms/PCWMS.md)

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
