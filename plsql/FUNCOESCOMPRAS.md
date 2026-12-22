# ⚙️ PACKAGE: FUNCOESCOMPRAS

**Tabelas `PC*` referenciadas:** [PCAGENDAPEDCOMPRAI](../tables/compras/PCAGENDAPEDCOMPRAI.md), [PCAPLICVERBA](../tables/financeiro/PCAPLICVERBA.md), [PCCONSOLIDAMES](../tables/outros/PCCONSOLIDAMES.md), [PCCONSUM](../tables/outros/PCCONSUM.md), [PCEMPR](../tables/core/PCEMPR.md), [PCEST](../tables/estoque-wms/PCEST.md), [PCESTCRFOR](../tables/fiscal/PCESTCRFOR.md), [PCFORNEC](../tables/core/PCFORNEC.md), [PCGIRODIACURVAVALOR](../tables/outros/PCGIRODIACURVAVALOR.md), [PCGRUPOAVARIA](../tables/outros/PCGRUPOAVARIA.md), [PCITEM](../tables/compras/PCITEM.md), [PCITEMCOTACAO](../tables/compras/PCITEMCOTACAO.md), [PCLANC3](../tables/financeiro/PCLANC3.md), [PCMOV](../tables/vendas/PCMOV.md), [PCMOVCOMPLE](../tables/vendas/PCMOVCOMPLE.md), [PCMOVCRFOR](../tables/financeiro/PCMOVCRFOR.md), [PCMOVPREENT](../tables/outros/PCMOVPREENT.md), [PCNEGFORNEC](../tables/compras/PCNEGFORNEC.md), [PCNFCAN](../tables/fiscal/PCNFCAN.md), [PCNFENT](../tables/compras/PCNFENT.md), [PCNFENTPREENT](../tables/fiscal/PCNFENTPREENT.md), [PCPEDGERABONIF](../tables/vendas/PCPEDGERABONIF.md), [PCPEDIDO](../tables/compras/PCPEDIDO.md), [PCPEDIDOLOG](../tables/vendas/PCPEDIDOLOG.md), [PCPEDVERBA](../tables/financeiro/PCPEDVERBA.md), [PCPRODCOTACAO](../tables/compras/PCPRODCOTACAO.md), [PCPRODFILIAL](../tables/outros/PCPRODFILIAL.md), [PCPRODUT](../tables/core/PCPRODUT.md), [PCVERBA](../tables/financeiro/PCVERBA.md)

### Assinaturas e Parâmetros

#### `ATUALIZAR_VERBA`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | VNNUMVERBA | IN | NUMBER |
| 2 | VNVLRVERBA | IN | NUMBER |
| 3 | VNCODROTINA | IN | NUMBER |
| 4 | VNMATRICULA | IN | NUMBER |
| 5 | VSMOTIVO | IN | VARCHAR2 |

#### `BUSCA_DADOS_GIROCUSTOMIZADO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | PL/SQL RECORD |
| 1 | PCODPROD | IN | NUMBER |
| 2 | PCODFILIAL | IN | VARCHAR2 |
| 3 | PCODFORNEC | IN | NUMBER |

#### `CANCELAR_PEDIDO_COMPRA`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | VNNUMPED | IN | NUMBER |
| 2 | VNMATRICULA | IN | NUMBER |
| 3 | VNCODROTINA | IN | NUMBER |
| 4 | VSMOTIVO | IN | VARCHAR2 |

#### `CANCELAR_PEDIDO_VERBAAVARIA`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | VNNUMPED | IN | NUMBER |
| 2 | VNCODROTINA | IN | NUMBER |
| 3 | VNMATRICULA | IN | NUMBER |
| 4 | VSMOTIVO | IN | VARCHAR2 |

#### `CANCELAR_PEDIDO_VERBAS`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | VNNUMPED | IN | NUMBER |
| 2 | VNMATRICULA | IN | NUMBER |
| 3 | VNCODROTINA | IN | NUMBER |
| 4 | VSMOTIVO | IN | VARCHAR2 |

#### `CONSOLIDARVALORULTENTMEDIO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PDATA | IN | DATE |

#### `FUNCOESCOMPRAS`

*Sem parâmetros.*

#### `VALORULTENTMEDIO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |
| 1 | PCODPROD | IN | NUMBER |
| 2 | PCODFILIAL | IN | VARCHAR2 |
| 3 | PVALORULTENT | IN | NUMBER |
| 4 | PUSAVLULTENTMEDIO | IN | VARCHAR2 |

---
*Documentação gerada automaticamente.*
