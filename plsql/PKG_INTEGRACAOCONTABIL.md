# ⚙️ PACKAGE: PKG_INTEGRACAOCONTABIL

**Tabelas `PC*` referenciadas:** [PCAPURACAOFISCALENTRADA](../tables/fiscal/PCAPURACAOFISCALENTRADA.md), [PCAPURACAOFISCALSAIDA](../tables/fiscal/PCAPURACAOFISCALSAIDA.md), [PCBANCO](../tables/core/PCBANCO.md), [PCBENSGRUPO](../tables/outros/PCBENSGRUPO.md), [PCBENSPATRIMONIAIS](../tables/outros/PCBENSPATRIMONIAIS.md), [PCCFO](../tables/outros/PCCFO.md), [PCCLIENT](../tables/core/PCCLIENT.md), [PCCOB](../tables/core/PCCOB.md), [PCCONSUM](../tables/outros/PCCONSUM.md), [PCCONTA](../tables/financeiro/PCCONTA.md), [PCCONTRATOEMPRESTIMO](../tables/fiscal/PCCONTRATOEMPRESTIMO.md), [PCCOTACAOMOEDAC](../tables/compras/PCCOTACAOMOEDAC.md), [PCCRECLI](../tables/outros/PCCRECLI.md), [PCDEPRECIACAO](../tables/outros/PCDEPRECIACAO.md), [PCDESDLANC](../tables/financeiro/PCDESDLANC.md), [PCDEVFORNEC](../tables/compras/PCDEVFORNEC.md), [PCFATOGERADOR](../tables/outros/PCFATOGERADOR.md), [PCFILIAL](../tables/core/PCFILIAL.md), [PCFORNEC](../tables/core/PCFORNEC.md), [PCITENSREGRACONTABIL](../tables/financeiro/PCITENSREGRACONTABIL.md), [PCLANC](../tables/financeiro/PCLANC.md), [PCLANCADIANTFORNEC](../tables/financeiro/PCLANCADIANTFORNEC.md), [PCLANCAMENTO](../tables/financeiro/PCLANCAMENTO.md), [PCLANCINTERMEDIARIA](../tables/financeiro/PCLANCINTERMEDIARIA.md), [PCLANCINTERMEDIARIACC](../tables/financeiro/PCLANCINTERMEDIARIACC.md), [PCMODELOPC](../tables/outros/PCMODELOPC.md), [PCMOV](../tables/vendas/PCMOV.md), [PCMOVCOMPLE](../tables/vendas/PCMOVCOMPLE.md), [PCMOVCR](../tables/financeiro/PCMOVCR.md), [PCNFBASEENT](../tables/outros/PCNFBASEENT.md), [PCNFBASESAID](../tables/outros/PCNFBASESAID.md), [PCNFENT](../tables/compras/PCNFENT.md), [PCNFENTPISCOFINS](../tables/fiscal/PCNFENTPISCOFINS.md), [PCNFSAID](../tables/vendas/PCNFSAID.md), [PCPARAMFILIAL](../tables/outros/PCPARAMFILIAL.md), [PCPEDIDO](../tables/compras/PCPEDIDO.md), [PCPLANOCONTA](../tables/financeiro/PCPLANOCONTA.md), [PCPREST](../tables/financeiro/PCPREST.md), [PCPRODUT](../tables/core/PCPRODUT.md), [PCPROJETO](../tables/outros/PCPROJETO.md), [PCPROVLANCTECHFIN](../tables/fiscal/PCPROVLANCTECHFIN.md), [PCRATEIOCENTROCUSTO](../tables/fiscal/PCRATEIOCENTROCUSTO.md), [PCREGRACONTABIL](../tables/financeiro/PCREGRACONTABIL.md), [PCVERBA](../tables/financeiro/PCVERBA.md)

### Comentários do Código (Oracle)

```text
FATO GERADOR 1 - ENTRADAS
```

### Assinaturas e Parâmetros

#### `F_PREPARA_SQL_FATO_GERADOR`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | CLOB |
| 1 | PCODREGRA | IN | NUMBER |
| 2 | PNUMTRANSOPERACAO | IN | NUMBER |
| 3 | PCODFILIAL | IN | VARCHAR2 |

#### `F_PREPARA_SQL_FATO_PELA_REGRA`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | CLOB |
| 1 | PCODREGRA | IN | NUMBER |
| 2 | PCODFILIAL | IN | VARCHAR2 |

#### `F_RETORNA_FILTROS_REGRA`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | CLOB |
| 1 | PCODREGRA | IN | NUMBER |
| 2 | V_FILTROCODMOEDA | OUT | VARCHAR2 |

#### `PKG_INTEGRACAOCONTABIL`

*Sem parâmetros.*

#### `P_DADOS_ACERTOCARGAS`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | CURSOR_DADOS | IN | REF CURSOR |
| 2 | PCODREGRA | IN | NUMBER |
| 3 | PCODPLANOCONTA | IN | NUMBER |
| 4 | RESULTADO | OUT | VARCHAR2 |

#### `P_DADOS_ADIANTAMENTOFORNECEDOR`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | CURSOR_DADOS | IN | REF CURSOR |
| 2 | PCODREGRA | IN | NUMBER |
| 3 | PCODPLANOCONTA | IN | NUMBER |
| 4 | RESULTADO | OUT | VARCHAR2 |

#### `P_DADOS_BAIXAATITULOSCRED`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | CURSOR_DADOS | IN | REF CURSOR |
| 2 | PCODREGRA | IN | NUMBER |
| 3 | PCODPLANOCONTA | IN | NUMBER |
| 4 | RESULTADO | OUT | VARCHAR2 |

#### `P_DADOS_BAIXAATIVOIMOBILIZADO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | CURSOR_DADOS | IN | REF CURSOR |
| 2 | PCODREGRA | IN | NUMBER |
| 3 | PCODPLANOCONTA | IN | NUMBER |
| 4 | RESULTADO | OUT | VARCHAR2 |

#### `P_DADOS_CONTRATOSFINIMPFINAME`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | CURSOR_DADOS | IN | REF CURSOR |
| 2 | PCODREGRA | IN | NUMBER |
| 3 | PCODPLANOCONTA | IN | NUMBER |
| 4 | RESULTADO | OUT | VARCHAR2 |

#### `P_DADOS_CUPONS`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | CURSOR_DADOS | IN | REF CURSOR |
| 2 | PCODREGRA | IN | NUMBER |
| 3 | PCODPLANOCONTA | IN | NUMBER |
| 4 | RESULTADO | OUT | VARCHAR2 |

#### `P_DADOS_DEVCLIENTES`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | CURSOR_DADOS | IN | REF CURSOR |
| 2 | PCODREGRA | IN | NUMBER |
| 3 | PCODPLANOCONTA | IN | NUMBER |
| 4 | RESULTADO | OUT | VARCHAR2 |

#### `P_DADOS_DEVFORNECEDORES`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | CURSOR_DADOS | IN | REF CURSOR |
| 2 | PCODREGRA | IN | NUMBER |
| 3 | PCODPLANOCONTA | IN | NUMBER |
| 4 | RESULTADO | OUT | VARCHAR2 |

#### `P_DADOS_ENTRADAS`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | CURSOR_DADOS | IN | REF CURSOR |
| 2 | PCODREGRA | IN | NUMBER |
| 3 | PCODPLANOCONTA | IN | NUMBER |
| 4 | RESULTADO | OUT | VARCHAR2 |

#### `P_DADOS_INCLUSAOCREDITOCLIENTE`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | CURSOR_DADOS | IN | REF CURSOR |
| 2 | PCODREGRA | IN | NUMBER |
| 3 | PCODPLANOCONTA | IN | NUMBER |
| 4 | RESULTADO | OUT | VARCHAR2 |

#### `P_DADOS_INCLUSAOMANUALRECEBER`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | CURSOR_DADOS | IN | REF CURSOR |
| 2 | PCODREGRA | IN | NUMBER |
| 3 | PCODPLANOCONTA | IN | NUMBER |
| 4 | RESULTADO | OUT | VARCHAR2 |

#### `P_DADOS_LANCPROVISOES`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | CURSOR_DADOS | IN | REF CURSOR |
| 2 | PCODREGRA | IN | NUMBER |
| 3 | PCODPLANOCONTA | IN | NUMBER |
| 4 | RESULTADO | OUT | VARCHAR2 |

#### `P_DADOS_MOVESTOQUES`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | CURSOR_DADOS | IN | REF CURSOR |
| 2 | PCODREGRA | IN | NUMBER |
| 3 | PCODPLANOCONTA | IN | NUMBER |
| 4 | RESULTADO | OUT | VARCHAR2 |

#### `P_DADOS_NFSERVICO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | CURSOR_DADOS | IN | REF CURSOR |
| 2 | PCODREGRA | IN | NUMBER |
| 3 | PCODPLANOCONTA | IN | NUMBER |
| 4 | RESULTADO | OUT | VARCHAR2 |

#### `P_DADOS_PAGAMENTOS`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | CURSOR_DADOS | IN | REF CURSOR |
| 2 | PCODREGRA | IN | NUMBER |
| 3 | PCODPLANOCONTA | IN | NUMBER |
| 4 | RESULTADO | OUT | VARCHAR2 |

#### `P_DADOS_PAGAMENTO_IMPOSTOS`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | CURSOR_DADOS | IN | REF CURSOR |
| 2 | PCODREGRA | IN | NUMBER |
| 3 | PCODPLANOCONTA | IN | NUMBER |
| 4 | RESULTADO | OUT | VARCHAR2 |

#### `P_DADOS_PISCOFINSSERVTOMADOS`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | CURSOR_DADOS | IN | REF CURSOR |
| 2 | PCODREGRA | IN | NUMBER |
| 3 | PCODPLANOCONTA | IN | NUMBER |
| 4 | RESULTADO | OUT | VARCHAR2 |

#### `P_DADOS_PROV_TECHFIN`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | CURSOR_DADOS | IN | REF CURSOR |
| 2 | PCODREGRA | IN | NUMBER |
| 3 | PCODPLANOCONTA | IN | NUMBER |
| 4 | RESULTADO | OUT | VARCHAR2 |

#### `P_DADOS_RECEBIMENTOS`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | CURSOR_DADOS | IN | REF CURSOR |
| 2 | PCODREGRA | IN | NUMBER |
| 3 | PCODPLANOCONTA | IN | NUMBER |
| 4 | RESULTADO | OUT | VARCHAR2 |

#### `P_DADOS_RECEBIMENTO_IMPOSTOS`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | CURSOR_DADOS | IN | REF CURSOR |
| 2 | PCODREGRA | IN | NUMBER |
| 3 | PCODPLANOCONTA | IN | NUMBER |
| 4 | RESULTADO | OUT | VARCHAR2 |

#### `P_DADOS_SAIDAS`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | CURSOR_DADOS | IN | REF CURSOR |
| 2 | PCODREGRA | IN | NUMBER |
| 3 | PCODPLANOCONTA | IN | NUMBER |
| 4 | RESULTADO | OUT | VARCHAR2 |

#### `P_DADOS_SAIDAS_CANC_TECHFIN`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | CURSOR_DADOS | IN | REF CURSOR |
| 2 | PCODREGRA | IN | NUMBER |
| 3 | PCODPLANOCONTA | IN | NUMBER |
| 4 | RESULTADO | OUT | VARCHAR2 |

#### `P_DADOS_TRANSFNUMERARIOS`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | CURSOR_DADOS | IN | REF CURSOR |
| 2 | PCODREGRA | IN | NUMBER |
| 3 | PCODPLANOCONTA | IN | NUMBER |
| 4 | RESULTADO | OUT | VARCHAR2 |

#### `P_EXCLUI_LANCINTERMEDIARIA_GER`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PCODREGRA | IN | NUMBER |
| 2 | PCODFILIAL | IN | VARCHAR2 |
| 3 | PDATAINI | IN | DATE |
| 4 | PDATAFIM | IN | DATE |
| 5 | PCONSOLIDAR | IN | VARCHAR2 |

#### `P_VERIFICAR_CONTA_DMPLDLPA`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PCODFILIAL | IN | VARCHAR2 |
| 2 | PCODREGRA | IN | NUMBER |
| 3 | PDTINICIO | IN | DATE |
| 4 | PDTFINAL | IN | DATE |
| 5 | PCODPLANOCONTA | IN | NUMBER |
| 6 | PCONSOLIDAR | IN | VARCHAR2 |

---
*Documentação gerada automaticamente.*
