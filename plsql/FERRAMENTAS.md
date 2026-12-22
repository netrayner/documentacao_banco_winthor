# ⚙️ PACKAGE: FERRAMENTAS

**Tabelas `PC*` referenciadas:** [PCATIVI](../tables/outros/PCATIVI.md), [PCCLIENT](../tables/core/PCCLIENT.md), [PCCLIENTENDENT](../tables/vendas/PCCLIENTENDENT.md), [PCCONSUM](../tables/outros/PCCONSUM.md), [PCEST](../tables/estoque-wms/PCEST.md), [PCFILIAL](../tables/core/PCFILIAL.md), [PCFORMULA](../tables/outros/PCFORMULA.md), [PCLOGIMPOSTOS](../tables/fiscal/PCLOGIMPOSTOS.md), [PCLOGRCA](../tables/vendas/PCLOGRCA.md), [PCMOV](../tables/vendas/PCMOV.md), [PCMOVCOMPLE](../tables/vendas/PCMOVCOMPLE.md), [PCNFCANITEM](../tables/fiscal/PCNFCANITEM.md), [PCNFENT](../tables/compras/PCNFENT.md), [PCORCAVENDAI](../tables/vendas/PCORCAVENDAI.md), [PCORCAVENDAICESTA](../tables/fiscal/PCORCAVENDAICESTA.md), [PCORIGEMPRECO](../tables/vendas/PCORIGEMPRECO.md), [PCPARAMFILIAL](../tables/outros/PCPARAMFILIAL.md), [PCPEDC](../tables/vendas/PCPEDC.md), [PCPEDI](../tables/vendas/PCPEDI.md), [PCPEDICESTA](../tables/fiscal/PCPEDICESTA.md), [PCPEDIFILHO](../tables/vendas/PCPEDIFILHO.md), [PCPRACA](../tables/core/PCPRACA.md), [PCPRODFILIAL](../tables/outros/PCPRODFILIAL.md), [PCPRODUT](../tables/core/PCPRODUT.md), [PCTABPR](../tables/vendas/PCTABPR.md), [PCTABPRCLI](../tables/vendas/PCTABPRCLI.md), [PCTRIBNCMFILIAL](../tables/fiscal/PCTRIBNCMFILIAL.md), [PCTRIBUT](../tables/fiscal/PCTRIBUT.md), [PCUSUARI](../tables/core/PCUSUARI.md), [PCVENDACONSUM](../tables/vendas/PCVENDACONSUM.md), [PCVIGENCIANTSEFAZ](../tables/outros/PCVIGENCIANTSEFAZ.md)

### Comentários do Código (Oracle)

```text
Versão 21 Pacote
```

### Assinaturas e Parâmetros

#### `BUSCAR_CLIENTE`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | PL/SQL RECORD |
| 1 | PCODCLI | IN | NUMBER |
| 2 | PCODFILIALNF | IN | VARCHAR2 |
| 3 | PCONSULTARDBLINK | IN | VARCHAR2 |

#### `CLIENTE_CALCULA_FUNCEP`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | P_CODIGOCLIENTE | IN | NUMBER |
| 2 | P_CODIGOFIGURATRIBUTARIA | IN | NUMBER |
| 3 | P_MENSAGEM_RETORNO | OUT | VARCHAR2 |

#### `DEFINIRCODFISCAL`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | T_PCPEDC | IN | PL/SQL RECORD |
| 2 | T_PCPEDI | IN | PL/SQL RECORD |
| 3 | P_CODFISCAL | OUT | NUMBER |
| 4 | P_SITTRIBUT | OUT | VARCHAR2 |
| 5 | P_MSG | OUT | VARCHAR2 |
| 6 | P_GERALOG | IN | VARCHAR2 |

#### `DEFINIR_TRIBUTOS`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_CODPROD | IN | NUMBER |
| 2 | P_CODFILIAL | IN | VARCHAR2 |
| 3 | P_CODCLI | IN | NUMBER |
| 4 | P_CODST | IN | NUMBER |
| 5 | P_TRIBMUNICIPAL | OUT | NUMBER |
| 6 | P_TRIBESTADUAL | OUT | NUMBER |
| 7 | P_TRIBFEDERAL | OUT | NUMBER |

#### `FERRAMENTAS`

*Sem parâmetros.*

#### `F_BUSCARPARAMETRO_ALFA`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | PNOMEPARAM | IN | VARCHAR2 |
| 2 | PCODFILIAL | IN | VARCHAR2 |
| 3 | PVALORSENULO | IN | VARCHAR2 |

#### `F_BUSCARPARAMETRO_DATA`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | DATE |
| 1 | PNOMEPARAM | IN | VARCHAR2 |
| 2 | PCODFILIAL | IN | VARCHAR2 |
| 3 | PVALORSENULO | IN | DATE |

#### `F_BUSCARPARAMETRO_NUM`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |
| 1 | PNOMEPARAM | IN | VARCHAR2 |
| 2 | PCODFILIAL | IN | VARCHAR2 |
| 3 | PVALORSENULO | IN | NUMBER |

#### `F_COMPARARCNPJ`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | PL/SQL BOOLEAN |
| 1 | PCODCLI1 | IN | NUMBER |
| 2 | PCODCLI2 | IN | NUMBER |

#### `F_PROX_CODCLI`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |

#### `F_PROX_NUMCAR`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |

#### `F_PROX_NUMPED`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |
| 1 | PCODUSUR | IN | NUMBER |

#### `F_PROX_NUMTRANS`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |

#### `F_PROX_NUMTRANSENT`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |
| 1 | P_INCREMENTO | IN | NUMBER |

#### `F_PROX_NUMTRANSVENDA`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |
| 1 | P_INCREMENTO | IN | NUMBER |

#### `F_PROX_RECNUM`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |

#### `F_RETORNARLISTA`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | TABLE |
| 1 | PLISTA | IN | VARCHAR2 |
| 2 | PSEPARADOR | IN | VARCHAR2 |

#### `F_SLEEP`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | IN_TIME | IN | NUMBER |

#### `GET_GRAVARLOG`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |

#### `GRAVARLOG`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PPARAMS | IN/OUT | PL/SQL RECORD |
| 2 | PSLINHAMSG | IN | VARCHAR2 |

#### `RECONTAR_NUMSEQ`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PNUMPED | IN | NUMBER |

#### `RETORNAR_ALFANUMERICO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | P_STRING | IN | VARCHAR2 |

#### `RETORNAR_DADOS_FABRICANTE`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | PL/SQL BOOLEAN |
| 1 | PCODPROD | IN | NUMBER |
| 2 | PCODFILIAL | IN | VARCHAR2 |
| 3 | RFABRICANTE | OUT | VARCHAR2 |
| 4 | RCGCFABRICANTE | OUT | VARCHAR2 |
| 5 | RRELEVANTE | OUT | VARCHAR2 |
| 6 | RMSG | OUT | VARCHAR2 |

#### `RETORNAR_ICMS`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | TABLE |
| 1 | P_NUMPED | IN | NUMBER |
| 2 | P_GERALOG | IN | VARCHAR2 |
| 3 | P_CODPROD | IN | NUMBER |
| 4 | P_NUMSEQ | IN | NUMBER |

#### `RETORNAR_ICMS_FORMULA`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | TABLE |
| 1 | P_CODPROD | IN | NUMBER |
| 2 | P_CODCLI | IN | NUMBER |
| 3 | P_CODST | IN | NUMBER |
| 4 | P_CODFILIAL | IN | VARCHAR2 |
| 5 | P_GERALOG | IN | VARCHAR2 |

#### `RETORNAR_ICMS_PROD`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | PL/SQL RECORD |
| 1 | PEDIDO | IN/OUT | PL/SQL RECORD |
| 2 | P_MODO_FORMULA | IN | VARCHAR2 |
| 3 | P_FORMULA_ICMS | IN | CLOB |
| 4 | P_FORMULA_FUNCEP | IN | CLOB |

#### `RETORNAR_ROWTIPEPCMOV`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | PL/SQL RECORD |
| 1 | P_ROWID | IN | VARCHAR2 |

#### `RETORNAR_ROWTYPE`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | REF CURSOR |
| 1 | TABELA | IN | VARCHAR2 |
| 2 | CAMPO_CHAVE | IN | VARCHAR2 |
| 3 | VALOR_CHAVE | IN | VARCHAR2 |

#### `SET_GRAVARLOG`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_VALOR | IN | VARCHAR2 |

#### `SONUMEROS`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | P_STRING | IN | VARCHAR2 |

#### `VERIFICAR_FJ`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | PCODCLI | IN | NUMBER |

#### `VERIFICAR_ISENTOST`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | PCODCLI | IN | NUMBER |
| 2 | PCODPROD | IN | NUMBER |
| 3 | PCODST | IN | NUMBER |
| 4 | PTRANSFERENCIA | IN | VARCHAR2 |

#### `VERIFICAR_TIPOST`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | PCODCLI | IN | NUMBER |
| 2 | PCODST | IN | NUMBER |

---
*Documentação gerada automaticamente.*
