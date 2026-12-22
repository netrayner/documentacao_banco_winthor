# ⚙️ PACKAGE: PKG_FWPC_FISCAL

**Tabelas `PC*` referenciadas:** [PCCEST](../tables/fiscal/PCCEST.md), [PCCESTEXCECAO](../tables/fiscal/PCCESTEXCECAO.md), [PCCESTPRODUTO](../tables/fiscal/PCCESTPRODUTO.md), [PCCIDADE](../tables/outros/PCCIDADE.md), [PCCLIENT](../tables/core/PCCLIENT.md), [PCCLIENTENDENT](../tables/vendas/PCCLIENTENDENT.md), [PCCONTROLETRIBUT](../tables/fiscal/PCCONTROLETRIBUT.md), [PCESTCOM](../tables/compras/PCESTCOM.md), [PCEXCECAOCATEGORIZACAO](../tables/outros/PCEXCECAOCATEGORIZACAO.md), [PCEXCECAODOCFISCAL](../tables/fiscal/PCEXCECAODOCFISCAL.md), [PCEXCECAOITEM](../tables/outros/PCEXCECAOITEM.md), [PCEXCECAOTIPO](../tables/outros/PCEXCECAOTIPO.md), [PCFILIAL](../tables/core/PCFILIAL.md), [PCFWREPOSITORIO](../tables/outros/PCFWREPOSITORIO.md), [PCMOV](../tables/vendas/PCMOV.md), [PCMOVCOMPLE](../tables/vendas/PCMOVCOMPLE.md), [PCMOVCOMPLEPREFAT](../tables/outros/PCMOVCOMPLEPREFAT.md), [PCMOVPREFAT](../tables/outros/PCMOVPREFAT.md), [PCNFENT](../tables/compras/PCNFENT.md), [PCNFSAID](../tables/vendas/PCNFSAID.md), [PCNFSAIDPREFAT](../tables/outros/PCNFSAIDPREFAT.md), [PCPEDC](../tables/vendas/PCPEDC.md), [PCPRACA](../tables/core/PCPRACA.md), [PCPRODCIAP](../tables/fiscal/PCPRODCIAP.md), [PCPRODFILIAL](../tables/outros/PCPRODFILIAL.md), [PCPRODUT](../tables/core/PCPRODUT.md), [PCTABPR](../tables/vendas/PCTABPR.md), [PCTABTRIB](../tables/outros/PCTABTRIB.md), [PCTRIBUT](../tables/fiscal/PCTRIBUT.md), [PCTRIBUTPARTILHA](../tables/fiscal/PCTRIBUTPARTILHA.md)

### Assinaturas e Parâmetros

#### `CEST_OBTERCODIGO_1_0`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | P_CODPROD | IN | NUMBER |
| 2 | P_CSTICMS | IN | VARCHAR2 |
| 3 | P_TIPOMOV | IN | VARCHAR2 |
| 4 | P_TIPOOPERACAO | IN | VARCHAR2 |
| 5 | P_CODOPER | IN | VARCHAR2 |
| 6 | P_CFOP | IN | NUMBER |
| 7 | P_CODPART | IN | NUMBER |
| 8 | P_VLST | IN | NUMBER |
| 9 | P_CODCEST | OUT | VARCHAR2 |
| 10 | P_CODMSG | OUT | NUMBER |
| 11 | P_MSG | OUT | VARCHAR2 |

#### `CEST_OBTERCODIGO_1_1`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | P_CODPROD | IN | NUMBER |
| 2 | P_CSTICMS | IN | VARCHAR2 |
| 3 | P_TIPOMOV | IN | VARCHAR2 |
| 4 | P_TIPOOPERACAO | IN | VARCHAR2 |
| 5 | P_CODOPER | IN | VARCHAR2 |
| 6 | P_CFOP | IN | NUMBER |
| 7 | P_CODPART | IN | NUMBER |
| 8 | P_VLST | IN | NUMBER |
| 9 | P_CODFILIAL | IN | VARCHAR2 |
| 10 | P_CODCEST | OUT | VARCHAR2 |
| 11 | P_CODMSG | OUT | NUMBER |
| 12 | P_MSG | OUT | VARCHAR2 |

#### `CEST_OBTERCODIGO_1_3`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_CODPROD | IN | NUMBER |
| 2 | P_CSTICMS | IN | VARCHAR2 |
| 3 | P_TIPOMOV | IN | VARCHAR2 |
| 4 | P_TIPOOPERACAO | IN | VARCHAR2 |
| 5 | P_CODOPER | IN | VARCHAR2 |
| 6 | P_CFOP | IN | NUMBER |
| 7 | P_CODPART | IN | NUMBER |
| 8 | P_VLST | IN | NUMBER |
| 9 | P_CODFILIAL | IN | VARCHAR2 |
| 10 | P_CODCEST | OUT | VARCHAR2 |
| 11 | P_CODMSG | OUT | NUMBER |
| 12 | P_MSG | OUT | VARCHAR2 |

#### `F_CALCULAR_PARTILHA_ICMS_1_9`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | P_NUMTRANSACAO | IN | NUMBER |
| 2 | P_TIPOMOV | IN | VARCHAR2 |
| 3 | P_ATIVARLOG | IN | VARCHAR2 |
| 4 | P_CODMSG | OUT | VARCHAR2 |
| 5 | P_MSG | OUT | VARCHAR2 |

#### `ICMSPARTILHA_CALCULAR_1_0`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_CODFILIAL | IN | VARCHAR2 |
| 2 | P_CODCLI | IN | NUMBER |
| 3 | P_UFOPERCONSUM | IN | VARCHAR2 |
| 4 | P_DATAOPER | IN | DATE |
| 5 | P_VLPRODUTO | IN | NUMBER |
| 6 | P_CODTRIBUT | IN | NUMBER |
| 7 | P_RETORNO | OUT | OBJECT |
| 8 | P_CODMSG | OUT | NUMBER |
| 9 | P_MSG | OUT | VARCHAR2 |

#### `ICMSPARTILHA_CALCULAR_1_1`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_CODFILIAL | IN | VARCHAR2 |
| 2 | P_CODCLI | IN | NUMBER |
| 3 | P_UFOPERCONSUM | IN | VARCHAR2 |
| 4 | P_DATAOPER | IN | DATE |
| 5 | P_VLPRODUTO | IN | NUMBER |
| 6 | P_CODTRIBUT | IN | NUMBER |
| 7 | P_CODPROD | IN | NUMBER |
| 8 | P_RETORNO | OUT | OBJECT |
| 9 | P_CODMSG | OUT | NUMBER |
| 10 | P_MSG | OUT | VARCHAR2 |

#### `ICMSPARTILHA_CALCULAR_1_2`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_CODFILIAL | IN | VARCHAR2 |
| 2 | P_CODCLI | IN | NUMBER |
| 3 | P_UFOPERCONSUM | IN | VARCHAR2 |
| 4 | P_UFENTREGA | IN | VARCHAR2 |
| 5 | P_DATAOPER | IN | DATE |
| 6 | P_VLPRODUTO | IN | NUMBER |
| 7 | P_CODTRIBUT | IN | NUMBER |
| 8 | P_CODPROD | IN | NUMBER |
| 9 | P_RETORNO | OUT | OBJECT |
| 10 | P_CODMSG | OUT | NUMBER |
| 11 | P_MSG | OUT | VARCHAR2 |

#### `ICMSPARTILHA_CALCULAR_1_3`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_CODFILIAL | IN | VARCHAR2 |
| 2 | P_CODCLI | IN | NUMBER |
| 3 | P_UFOPERCONSUM | IN | VARCHAR2 |
| 4 | P_UFENTREGA | IN | VARCHAR2 |
| 5 | P_DATAOPER | IN | DATE |
| 6 | P_VLPRODUTO | IN | NUMBER |
| 7 | P_CODTRIBUT | IN | NUMBER |
| 8 | P_CODPROD | IN | NUMBER |
| 9 | P_RETORNO | OUT | OBJECT |
| 10 | P_CODMSG | OUT | NUMBER |
| 11 | P_MSG | OUT | VARCHAR2 |

#### `ICMSPARTILHA_CALCULAR_1_4`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_CODFILIAL | IN | VARCHAR2 |
| 2 | P_CODCLI | IN | NUMBER |
| 3 | P_UFOPERCONSUM | IN | VARCHAR2 |
| 4 | P_UFENTREGA | IN | VARCHAR2 |
| 5 | P_DATAOPER | IN | DATE |
| 6 | P_VLPRODUTO | IN | NUMBER |
| 7 | P_CODTRIBUT | IN | NUMBER |
| 8 | P_CODPROD | IN | NUMBER |
| 9 | P_CFOP | IN | NUMBER |
| 10 | P_CST | IN | VARCHAR2 |
| 11 | P_RETORNO | OUT | OBJECT |
| 12 | P_CODMSG | OUT | NUMBER |
| 13 | P_MSG | OUT | VARCHAR2 |

#### `ICMSPARTILHA_CALCULAR_1_5`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_CODFILIAL | IN | VARCHAR2 |
| 2 | P_CODCLI | IN | NUMBER |
| 3 | P_UFOPERCONSUM | IN | VARCHAR2 |
| 4 | P_UFENTREGA | IN | VARCHAR2 |
| 5 | P_DATAOPER | IN | DATE |
| 6 | P_VLPRODUTO | IN | NUMBER |
| 7 | P_CODTRIBUT | IN | NUMBER |
| 8 | P_CODPROD | IN | NUMBER |
| 9 | P_CFOP | IN | NUMBER |
| 10 | P_CST | IN | VARCHAR2 |
| 11 | P_RETORNO | OUT | VARCHAR2 |
| 12 | P_CODMSG | OUT | NUMBER |
| 13 | P_MSG | OUT | VARCHAR2 |

#### `ICMSPARTILHA_CALCULAR_1_6`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_CODFILIAL | IN | VARCHAR2 |
| 2 | P_CODCLI | IN | NUMBER |
| 3 | P_UFOPERCONSUM | IN | VARCHAR2 |
| 4 | P_UFENTREGA | IN | VARCHAR2 |
| 5 | P_DATAOPER | IN | DATE |
| 6 | P_VLPRODUTO | IN | NUMBER |
| 7 | P_CODTRIBUT | IN | NUMBER |
| 8 | P_CODPROD | IN | NUMBER |
| 9 | P_CFOP | IN | NUMBER |
| 10 | P_BASEICMS | IN | NUMBER |
| 11 | P_CST | IN | VARCHAR2 |
| 12 | P_RETORNO | OUT | VARCHAR2 |
| 13 | P_CODMSG | OUT | NUMBER |
| 14 | P_MSG | OUT | VARCHAR2 |

#### `ICMSPARTILHA_CALCULAR_1_7`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_CODFILIAL | IN | VARCHAR2 |
| 2 | P_CODCLI | IN | NUMBER |
| 3 | P_UFOPERCONSUM | IN | VARCHAR2 |
| 4 | P_UFENTREGA | IN | VARCHAR2 |
| 5 | P_DATAOPER | IN | DATE |
| 6 | P_VLPRODUTO | IN | NUMBER |
| 7 | P_CODTRIBUT | IN | NUMBER |
| 8 | P_CODPROD | IN | NUMBER |
| 9 | P_CFOP | IN | NUMBER |
| 10 | P_BASEICMS | IN | NUMBER |
| 11 | P_CST | IN | VARCHAR2 |
| 12 | P_ROTINA | IN | VARCHAR2 |
| 13 | P_RETORNO | OUT | VARCHAR2 |
| 14 | P_CODMSG | OUT | NUMBER |
| 15 | P_MSG | OUT | VARCHAR2 |

#### `ICMSPARTILHA_CALCULAR_1_8`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_NUMTRANSACAO | IN | NUMBER |
| 2 | P_TIPOMOV | IN | VARCHAR2 |
| 3 | P_ATIVARLOG | IN | VARCHAR2 |
| 4 | P_MSG | OUT | VARCHAR2 |

#### `ICMSPARTILHA_CALCULAR_1_9`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_NUMTRANSACAO | IN | NUMBER |
| 2 | P_TIPOMOV | IN | VARCHAR2 |
| 3 | P_ATIVARLOG | IN | VARCHAR2 |
| 4 | P_CODIGO_MSG | OUT | VARCHAR2 |
| 5 | P_MSG | OUT | VARCHAR2 |

#### `PEPS_OBTERORIGEMMERC_1_0`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_CODPROD | IN | NUMBER |
| 2 | P_CODFILIAL | IN | VARCHAR2 |
| 3 | P_QUANTIDADE | IN | NUMBER |
| 4 | P_DATA | IN | DATE |
| 5 | P_ENTRADASORIGMERC | OUT | TABLE |
| 6 | P_CODMSG | OUT | NUMBER |
| 7 | P_MSG | OUT | VARCHAR2 |

#### `PKG_FWPC_FISCAL`

*Sem parâmetros.*

#### `PREPARAR_XML_RETORNO_2`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | OBJECT |
| 1 | P_XML | IN | VARCHAR2 |

---
*Documentação gerada automaticamente.*
