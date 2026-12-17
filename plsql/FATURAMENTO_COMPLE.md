# ⚙️ PACKAGE: FATURAMENTO_COMPLE

**Tabelas `PC*` referenciadas:** [PCBANCO](../PCBANCO.md), [PCCLIENT](../PCCLIENT.md), [PCCLIENTENDENT](../PCCLIENTENDENT.md), [PCCLIENTFILIAL](../PCCLIENTFILIAL.md), [PCCNAE](../PCCNAE.md), [PCCOB](../PCCOB.md), [PCCONSUM](../PCCONSUM.md), [PCCRECLI](../PCCRECLI.md), [PCDIASEMANAPAGCLI](../PCDIASEMANAPAGCLI.md), [PCEMPR](../PCEMPR.md), [PCEST](../PCEST.md), [PCFILIAL](../PCFILIAL.md), [PCFORMAPGTOPEDIDO](../PCFORMAPGTOPEDIDO.md), [PCFORNEC](../PCFORNEC.md), [PCLOGFATUR](../PCLOGFATUR.md), [PCMOVCOMPLEPREFAT](../PCMOVCOMPLEPREFAT.md), [PCMOVPREFAT](../PCMOVPREFAT.md), [PCNFSAID](../PCNFSAID.md), [PCNFSAIDPREFAT](../PCNFSAIDPREFAT.md), [PCORIGEMPRECO](../PCORIGEMPRECO.md), [PCPARAMFAT](../PCPARAMFAT.md), [PCPARAMFILIAL](../PCPARAMFILIAL.md), [PCPEDC](../PCPEDC.md), [PCPEDCVCTO](../PCPEDCVCTO.md), [PCPEDI](../PCPEDI.md), [PCPEDICESTA](../PCPEDICESTA.md), [PCPLPAG](../PCPLPAG.md), [PCPLPAGPARCELAS](../PCPLPAGPARCELAS.md), [PCPRACA](../PCPRACA.md), [PCPRESTPREFAT](../PCPRESTPREFAT.md), [PCPRODUT](../PCPRODUT.md), [PCREGIAO](../PCREGIAO.md), [PCSUPPLICLIENTE](../PCSUPPLICLIENTE.md), [PCSUPPLIPARAMFAT](../PCSUPPLIPARAMFAT.md), [PCTABPR](../PCTABPR.md), [PCTABTRIB](../PCTABTRIB.md), [PCTRIBUT](../PCTRIBUT.md)

### Comentários do Código (Oracle)

```text
C_PEDIDOS------------------------------------------------
```

### Assinaturas e Parâmetros

#### `ATUALIZAR_TOTAIS_PCPREST`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PI_NNUMTRANSVENDA | IN | NUMBER |

#### `CALCULARNUMPARCELAS`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |
| 1 | PCODPLPAG | IN | NUMBER |
| 2 | PNUMPED | IN | NUMBER |
| 3 | P_FORMAPGTOPEDIDO | IN | PL/SQL RECORD |

#### `CALCULAR_PSI`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |
| 1 | PROWID_PCPEDI | IN | VARCHAR2 |
| 2 | PORIGEM | IN | VARCHAR2 |

#### `ENCONTROUPED_TXAPENASUMANF`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | PL/SQL BOOLEAN |
| 1 | P_NUMPED | IN | NUMBER |

#### `FUNC_PREPARARRETXMLPARTILHA`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | OBJECT |
| 1 | P_XML | IN | VARCHAR2 |

#### `GRAVARLOG`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PPARAMS | IN/OUT | PL/SQL RECORD |
| 2 | PSLINHAMSG | IN | VARCHAR2 |

#### `GRAVARLOGFATUR`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PSMSG | IN | VARCHAR2 |
| 2 | PNUMPED | IN | NUMBER |
| 3 | PNUMNOTA | IN | NUMBER |

#### `IMPOSTOS`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | TABLE |
| 1 | PROWID_PCPEDI | IN | VARCHAR2 |
| 2 | PORIGEM | IN | VARCHAR2 |

#### `PEDIDOCOBBOLETO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | PNNUMPED | IN | NUMBER |
| 2 | PSCODCOB | IN | VARCHAR2 |

#### `PEDIDOFATMESDIFERENTE`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | PNNUMPED | IN | NUMBER |

#### `PEDIDOUSOUSTMG`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | PNNUMPED | IN | NUMBER |

#### `RATEAR_FRETE_OUTRASDESPESAS`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_NUMPED | IN | NUMBER |
| 2 | PNALIQICMOUTRASDESP | IN | NUMBER |
| 3 | PNPERCICMFRETE | IN | NUMBER |
| 4 | P_MENSAGEM | OUT | VARCHAR2 |
| 5 | P_IGNORAFRETE | IN | PL/SQL BOOLEAN |
| 6 | P_IGNORASEGURO | IN | PL/SQL BOOLEAN |

#### `RATEIO_ITENS_PEDIDO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PNUMPED | IN | NUMBER |
| 2 | PCAMPO | IN | VARCHAR2 |
| 3 | PVLBOLETO | IN | NUMBER |

#### `RECALCULAR_TOTAL_NOTA`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PNUMPED | IN | NUMBER |
| 2 | PNNUMTRANSVENDA | IN | NUMBER |
| 3 | VNVALORCONT_TOTAL | IN/OUT | NUMBER |
| 4 | VNVALORTOTALST | IN/OUT | NUMBER |
| 5 | VNVALORBASEST | IN/OUT | NUMBER |
| 6 | VNVALOROUTRAS | IN/OUT | NUMBER |
| 7 | VNCONDVENDA | IN | NUMBER |

#### `RETORNARNUMPARCELASCOBRABOLETO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |
| 1 | VSCOBRARVLTARIFAPARC1 | IN | VARCHAR2 |
| 2 | VNNUMPARC | IN | NUMBER |

#### `RETORNAR_VLSEGURO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |
| 1 | PCODCLI | IN | NUMBER |
| 2 | PCODFILIAL | IN | VARCHAR2 |
| 3 | PVLTOTALNF | IN | NUMBER |

#### `VALORTARIFA`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |
| 1 | PNUMPED | IN | NUMBER |
| 2 | PVLTOTGER | IN | NUMBER |
| 3 | P_FORMAPGTOPEDIDO | IN | PL/SQL RECORD |
| 4 | PVNCODIGOCOBRANCA | IN | VARCHAR2 |
| 5 | PVSCODCOBPEDIDO | IN | VARCHAR2 |

#### `VERIFICAR_CRECLI`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | PNUMPED | IN | NUMBER |

---
*Documentação gerada automaticamente.*
