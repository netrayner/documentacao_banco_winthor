# ⚙️ PACKAGE: PKG_INTEGRACAOCONTABIL

**Tabelas `PC*` referenciadas:** [PCAPURACAOFISCALENTRADA](../PCAPURACAOFISCALENTRADA.md), [PCAPURACAOFISCALSAIDA](../PCAPURACAOFISCALSAIDA.md), [PCBANCO](../PCBANCO.md), [PCBENSGRUPO](../PCBENSGRUPO.md), [PCBENSPATRIMONIAIS](../PCBENSPATRIMONIAIS.md), [PCCFO](../PCCFO.md), [PCCLIENT](../PCCLIENT.md), [PCCOB](../PCCOB.md), [PCCONSUM](../PCCONSUM.md), [PCCONTA](../PCCONTA.md), [PCCONTRATOEMPRESTIMO](../PCCONTRATOEMPRESTIMO.md), [PCCOTACAOMOEDAC](../PCCOTACAOMOEDAC.md), [PCCRECLI](../PCCRECLI.md), [PCDEPRECIACAO](../PCDEPRECIACAO.md), [PCDESDLANC](../PCDESDLANC.md), [PCDEVFORNEC](../PCDEVFORNEC.md), [PCFATOGERADOR](../PCFATOGERADOR.md), [PCFILIAL](../PCFILIAL.md), [PCFORNEC](../PCFORNEC.md), [PCITENSREGRACONTABIL](../PCITENSREGRACONTABIL.md), [PCLANC](../PCLANC.md), [PCLANCADIANTFORNEC](../PCLANCADIANTFORNEC.md), [PCLANCAMENTO](../PCLANCAMENTO.md), [PCLANCINTERMEDIARIA](../PCLANCINTERMEDIARIA.md), [PCLANCINTERMEDIARIACC](../PCLANCINTERMEDIARIACC.md), [PCMODELOPC](../PCMODELOPC.md), [PCMOV](../PCMOV.md), [PCMOVCOMPLE](../PCMOVCOMPLE.md), [PCMOVCR](../PCMOVCR.md), [PCNFBASEENT](../PCNFBASEENT.md), [PCNFBASESAID](../PCNFBASESAID.md), [PCNFENT](../PCNFENT.md), [PCNFENTPISCOFINS](../PCNFENTPISCOFINS.md), [PCNFSAID](../PCNFSAID.md), [PCPARAMFILIAL](../PCPARAMFILIAL.md), [PCPEDIDO](../PCPEDIDO.md), [PCPLANOCONTA](../PCPLANOCONTA.md), [PCPREST](../PCPREST.md), [PCPRODUT](../PCPRODUT.md), [PCPROJETO](../PCPROJETO.md), [PCPROVLANCTECHFIN](../PCPROVLANCTECHFIN.md), [PCRATEIOCENTROCUSTO](../PCRATEIOCENTROCUSTO.md), [PCREGRACONTABIL](../PCREGRACONTABIL.md), [PCVERBA](../PCVERBA.md)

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
