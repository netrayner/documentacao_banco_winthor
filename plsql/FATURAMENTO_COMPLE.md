# ⚙️ PACKAGE: FATURAMENTO_COMPLE

**Tabelas `PC*` referenciadas:** [PCBANCO](../tables/core/PCBANCO.md), [PCCLIENT](../tables/core/PCCLIENT.md), [PCCLIENTENDENT](../tables/vendas/PCCLIENTENDENT.md), [PCCLIENTFILIAL](../tables/vendas/PCCLIENTFILIAL.md), [PCCNAE](../tables/outros/PCCNAE.md), [PCCOB](../tables/core/PCCOB.md), [PCCONSUM](../tables/outros/PCCONSUM.md), [PCCRECLI](../tables/outros/PCCRECLI.md), [PCDIASEMANAPAGCLI](../tables/outros/PCDIASEMANAPAGCLI.md), [PCEMPR](../tables/core/PCEMPR.md), [PCEST](../tables/estoque-wms/PCEST.md), [PCFILIAL](../tables/core/PCFILIAL.md), [PCFORMAPGTOPEDIDO](../tables/vendas/PCFORMAPGTOPEDIDO.md), [PCFORNEC](../tables/core/PCFORNEC.md), [PCLOGFATUR](../tables/vendas/PCLOGFATUR.md), [PCMOVCOMPLEPREFAT](../tables/outros/PCMOVCOMPLEPREFAT.md), [PCMOVPREFAT](../tables/outros/PCMOVPREFAT.md), [PCNFSAID](../tables/vendas/PCNFSAID.md), [PCNFSAIDPREFAT](../tables/outros/PCNFSAIDPREFAT.md), [PCORIGEMPRECO](../tables/vendas/PCORIGEMPRECO.md), [PCPARAMFAT](../tables/outros/PCPARAMFAT.md), [PCPARAMFILIAL](../tables/outros/PCPARAMFILIAL.md), [PCPEDC](../tables/vendas/PCPEDC.md), [PCPEDCVCTO](../tables/vendas/PCPEDCVCTO.md), [PCPEDI](../tables/vendas/PCPEDI.md), [PCPEDICESTA](../tables/fiscal/PCPEDICESTA.md), [PCPLPAG](../tables/core/PCPLPAG.md), [PCPLPAGPARCELAS](../tables/outros/PCPLPAGPARCELAS.md), [PCPRACA](../tables/core/PCPRACA.md), [PCPRESTPREFAT](../tables/fiscal/PCPRESTPREFAT.md), [PCPRODUT](../tables/core/PCPRODUT.md), [PCREGIAO](../tables/core/PCREGIAO.md), [PCSUPPLICLIENTE](../tables/vendas/PCSUPPLICLIENTE.md), [PCSUPPLIPARAMFAT](../tables/outros/PCSUPPLIPARAMFAT.md), [PCTABPR](../tables/vendas/PCTABPR.md), [PCTABTRIB](../tables/outros/PCTABTRIB.md), [PCTRIBUT](../tables/fiscal/PCTRIBUT.md)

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
