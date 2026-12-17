# ⚙️ PACKAGE: FUNCOESCOMPRAS

**Tabelas `PC*` referenciadas:** [PCAGENDAPEDCOMPRAI](../PCAGENDAPEDCOMPRAI.md), [PCAPLICVERBA](../PCAPLICVERBA.md), [PCCONSOLIDAMES](../PCCONSOLIDAMES.md), [PCCONSUM](../PCCONSUM.md), [PCEMPR](../PCEMPR.md), [PCEST](../PCEST.md), [PCESTCRFOR](../PCESTCRFOR.md), [PCFORNEC](../PCFORNEC.md), [PCGIRODIACURVAVALOR](../PCGIRODIACURVAVALOR.md), [PCGRUPOAVARIA](../PCGRUPOAVARIA.md), [PCITEM](../PCITEM.md), [PCITEMCOTACAO](../PCITEMCOTACAO.md), [PCLANC3](../PCLANC3.md), [PCMOV](../PCMOV.md), [PCMOVCOMPLE](../PCMOVCOMPLE.md), [PCMOVCRFOR](../PCMOVCRFOR.md), [PCMOVPREENT](../PCMOVPREENT.md), [PCNEGFORNEC](../PCNEGFORNEC.md), [PCNFCAN](../PCNFCAN.md), [PCNFENT](../PCNFENT.md), [PCNFENTPREENT](../PCNFENTPREENT.md), [PCPEDGERABONIF](../PCPEDGERABONIF.md), [PCPEDIDO](../PCPEDIDO.md), [PCPEDIDOLOG](../PCPEDIDOLOG.md), [PCPEDVERBA](../PCPEDVERBA.md), [PCPRODCOTACAO](../PCPRODCOTACAO.md), [PCPRODFILIAL](../PCPRODFILIAL.md), [PCPRODUT](../PCPRODUT.md), [PCVERBA](../PCVERBA.md)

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
