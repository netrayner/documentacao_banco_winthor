# ⚙️ PACKAGE: FISCAL

**Tabelas `PC*` referenciadas:** [PCBENEFICFISCALCREDPRES](../tables/fiscal/PCBENEFICFISCALCREDPRES.md), [PCBENEFICFISCALCREDPRESI](../tables/fiscal/PCBENEFICFISCALCREDPRESI.md), [PCCFO](../tables/outros/PCCFO.md), [PCCIDADE](../tables/outros/PCCIDADE.md), [PCCLIENT](../tables/core/PCCLIENT.md), [PCCLIENTENDENT](../tables/vendas/PCCLIENTENDENT.md), [PCCODIGOBENEFICIOFISCAL](../tables/fiscal/PCCODIGOBENEFICIOFISCAL.md), [PCCODIGOBENEFICIOFISCALVINCULO](../tables/fiscal/PCCODIGOBENEFICIOFISCALVINCULO.md), [PCCODIGOCREDITOPRESUMIDO](../tables/fiscal/PCCODIGOCREDITOPRESUMIDO.md), [PCCONTASCONTABEISSPED](../tables/fiscal/PCCONTASCONTABEISSPED.md), [PCCSTTRIBUTACAOIBSCBS](../tables/fiscal/PCCSTTRIBUTACAOIBSCBS.md), [PCESTCOM](../tables/compras/PCESTCOM.md), [PCEXCECAODESONICMS](../tables/fiscal/PCEXCECAODESONICMS.md), [PCEXCECAOIPI](../tables/fiscal/PCEXCECAOIPI.md), [PCEXCECAOPISCOFINS](../tables/fiscal/PCEXCECAOPISCOFINS.md), [PCEXCECAOPISCOFINSVIGENCIA](../tables/fiscal/PCEXCECAOPISCOFINSVIGENCIA.md), [PCFIGURATRIBDESONICMS](../tables/fiscal/PCFIGURATRIBDESONICMS.md), [PCFIGURATRIBIPI](../tables/fiscal/PCFIGURATRIBIPI.md), [PCFILIAL](../tables/core/PCFILIAL.md), [PCFORMULA](../tables/outros/PCFORMULA.md), [PCFORMULATIPO](../tables/outros/PCFORMULATIPO.md), [PCFORNEC](../tables/core/PCFORNEC.md), [PCFORNECFILIAL](../tables/fiscal/PCFORNECFILIAL.md), [PCLISTAPROD_TMP](../tables/fiscal/PCLISTAPROD_TMP.md), [PCMOV](../tables/vendas/PCMOV.md), [PCMOVCIAP](../tables/fiscal/PCMOVCIAP.md), [PCMOVCOMPLE](../tables/vendas/PCMOVCOMPLE.md), [PCMOVCOMPLEPREFAT](../tables/outros/PCMOVCOMPLEPREFAT.md), [PCMOVPREFAT](../tables/outros/PCMOVPREFAT.md), [PCMUNICIPIOSZFALC](../tables/fiscal/PCMUNICIPIOSZFALC.md), [PCNATUREZAOPERACAO](../tables/outros/PCNATUREZAOPERACAO.md), [PCNFBASE](../tables/fiscal/PCNFBASE.md), [PCNFBASEPREFAT](../tables/fiscal/PCNFBASEPREFAT.md), [PCNFENT](../tables/compras/PCNFENT.md), [PCNFENTPISCOFINS](../tables/fiscal/PCNFENTPISCOFINS.md), [PCNFSAID](../tables/vendas/PCNFSAID.md), [PCNFSAIDPREFAT](../tables/outros/PCNFSAIDPREFAT.md), [PCPARAMFILIAL](../tables/outros/PCPARAMFILIAL.md), [PCPAUTAMINIMAPISCOFINS](../tables/fiscal/PCPAUTAMINIMAPISCOFINS.md), [PCPAUTAMINIMAPISCOFINSVIG](../tables/fiscal/PCPAUTAMINIMAPISCOFINSVIG.md), [PCPEDC](../tables/vendas/PCPEDC.md), [PCPRACA](../tables/core/PCPRACA.md), [PCPRODFILIAL](../tables/outros/PCPRODFILIAL.md), [PCPRODUT](../tables/core/PCPRODUT.md), [PCTABPR](../tables/vendas/PCTABPR.md), [PCTABPRCLI](../tables/vendas/PCTABPRCLI.md), [PCTABTRIB](../tables/outros/PCTABTRIB.md), [PCTRIBIPI](../tables/fiscal/PCTRIBIPI.md), [PCTRIBOUTROS](../tables/outros/PCTRIBOUTROS.md), [PCTRIBPISCOFINS](../tables/fiscal/PCTRIBPISCOFINS.md), [PCTRIBPISCOFINSVIGENCIA](../tables/fiscal/PCTRIBPISCOFINSVIGENCIA.md), [PCTRIBUTACAO](../tables/fiscal/PCTRIBUTACAO.md), [PCVIGENCIANTSEFAZ](../tables/outros/PCVIGENCIANTSEFAZ.md), [PCVINCULARCSTPISCOFINS](../tables/fiscal/PCVINCULARCSTPISCOFINS.md)

### Comentários do Código (Oracle)

```text
Auxiliares
```

### Assinaturas e Parâmetros

#### `CADASTRAR_TRIBUTACAO_PADRAO`

*Sem parâmetros.*

#### `CALCULARDESONERACAOICMS_SAIDA`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | NUMTRANSACAO | IN | NUMBER |
| 2 | MSG | OUT | VARCHAR2 |

#### `CALCULARPISCOFINS_DEVOLUCAO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | NUMTRANSACAO | IN | NUMBER |
| 2 | MSG | OUT | VARCHAR2 |

#### `CALCULARPISCOFINS_TRANSPORTE`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | NUMTRANSACAO | IN | NUMBER |
| 2 | MSG | OUT | VARCHAR2 |

#### `CALCULARPISCOFINS_VENDA`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | NUMTRANSACAO | IN | NUMBER |
| 2 | MSG | OUT | VARCHAR2 |

#### `CALCULAR_CBSIBS`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | PL/SQL RECORD |
| 1 | P_PARAMETROS | IN | PL/SQL RECORD |
| 2 | P_MSG | OUT | VARCHAR2 |
| 2 | P_USASUFIXO | IN | VARCHAR2 |
| 3 | P_MSG | OUT | VARCHAR2 |

#### `CALCULAR_CREDITOPRESUMIDO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | P_NUMTRANSACAO | IN | NUMBER |
| 2 | P_TIPOMOV | IN | VARCHAR2 |
| 3 | P_ATIVARLOG | IN | VARCHAR2 |
| 4 | P_MSG | OUT | VARCHAR2 |

#### `CALCULAR_IS`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | PL/SQL RECORD |
| 1 | P_PARAMETROS | IN | PL/SQL RECORD |
| 2 | P_MSG | OUT | VARCHAR2 |
| 2 | P_USASUFIXO | IN | VARCHAR2 |
| 3 | P_MSG | OUT | VARCHAR2 |

#### `CALCULAR_PARTILHA_FORM_PRECO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | PL/SQL RECORD |
| 1 | P_PARAMETROS | IN | PL/SQL RECORD |
| 2 | P_MSG | OUT | VARCHAR2 |

#### `CALCULAR_PARTILHA_ICMS`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | PL/SQL RECORD |
| 1 | P_PARAMETROS | IN | PL/SQL RECORD |
| 2 | P_MSG | OUT | VARCHAR2 |

#### `CALCULAR_PARTILHA_ICMS_1_5`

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

#### `CALCULAR_PARTILHA_ICMS_1_6`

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

#### `CALCULAR_PARTILHA_ICMS_1_7`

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

#### `CALCULAR_PARTILHA_ICMS_1_8`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_NUMTRANSACAO | IN | NUMBER |
| 2 | P_TIPOMOV | IN | VARCHAR2 |
| 3 | P_ATIVARLOG | IN | VARCHAR2 |
| 4 | P_MSG | OUT | VARCHAR2 |

#### `CALCULAR_PARTILHA_ICMS_FORMULA`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | PL/SQL RECORD |
| 1 | P_PARAMETROS | IN | PL/SQL RECORD |
| 2 | P_MSG | OUT | VARCHAR2 |

#### `CALCULAR_PISCOFINS_FORM_PRECO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | PL/SQL RECORD |
| 1 | P_PARAMETROS | IN | PL/SQL RECORD |
| 2 | P_MSG | OUT | VARCHAR2 |

#### `CALCULAR_PISCOFINS_ITEM`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | PL/SQL RECORD |
| 1 | P_PARAMETROS | IN | PL/SQL RECORD |
| 2 | P_MSG | OUT | VARCHAR2 |

#### `CALCULAR_RATEIO_DESPESAS`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_TRANSACAO | IN | NUMBER |
| 2 | MSG | OUT | VARCHAR2 |

#### `CALCULAR_RATEIO_DESPESAS_DEVOL`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_TRANSACAO | IN | NUMBER |
| 2 | MSG | OUT | VARCHAR2 |

#### `CALCULAR_TODOS_TRIBUTOS`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | PL/SQL RECORD |
| 1 | P_PARAMETROS | IN | PL/SQL RECORD |
| 2 | P_MSG | OUT | VARCHAR2 |

#### `CODIGO_BENEFICIO_FISCAL`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | PL/SQL RECORD |
| 1 | P_PARAMETROS | IN | PL/SQL RECORD |

#### `CTE_DENEGADO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | P_SITUACAOCTE | IN | VARCHAR2 |

#### `FIL_OPTANTESIMPLESNACIONAL`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | PL/SQL BOOLEAN |
| 1 | P_CODFILIAL | IN | VARCHAR2 |

#### `FISCAL`

*Sem parâmetros.*

#### `FORMATAR_CST_ICMS`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | PSITTRIBUT | IN | VARCHAR2 |
| 2 | PIMPORTADO | IN | VARCHAR2 |
| 3 | PORIGMERCTRIB | IN | VARCHAR2 |
| 4 | PDATAOPER | IN | DATE |

#### `F_CALCULAR_PARTILHA_ICMS_1_9`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | P_NUMTRANSACAO | IN | NUMBER |
| 2 | P_TIPOMOV | IN | VARCHAR2 |
| 3 | P_ATIVARLOG | IN | VARCHAR2 |
| 4 | P_CODMSG | OUT | VARCHAR2 |
| 5 | P_MSG | OUT | VARCHAR2 |

#### `GERA_CONTAS_CONTABEIS_SPED`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PCODFILIAL | IN | VARCHAR2 |
| 2 | PDATA1 | IN | DATE |
| 3 | PDATA2 | IN | DATE |
| 4 | PTRANSACAO | IN | NUMBER |
| 5 | PTIPOMOV | IN | VARCHAR2 |

#### `GERA_CONTAS_CONTAB_SPED_ITEM`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PCODFILIAL | IN | VARCHAR2 |
| 2 | PESPECIE | IN | VARCHAR2 |
| 3 | PCFOP | IN | NUMBER |
| 4 | PCST | IN | VARCHAR2 |
| 5 | PNUMTRANSITEM | IN | NUMBER |

#### `GERA_NATUREZA_RECEITA`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PCODFILIAL | IN | VARCHAR2 |
| 2 | PDATA1 | IN | DATE |
| 3 | PDATA2 | IN | DATE |
| 4 | PTRANSACAO | IN | NUMBER |
| 5 | PREPROCESSAR_TODOS | IN | VARCHAR2 |

#### `GERA_NATUREZA_RECEITA_ITEM`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PCODFILIAL | IN | VARCHAR2 |
| 2 | PDATA | IN | DATE |
| 3 | PCODPROD | IN | NUMBER |
| 4 | PCST | IN | VARCHAR2 |
| 5 | PNCM | IN | VARCHAR2 |
| 6 | PEXTIPI | IN | NUMBER |
| 7 | PNUMTRANSITEM | IN | NUMBER |

#### `GET_CODTRIBEXCECAO_PISCOFINS`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |
| 1 | PCODTRIBPISCOFINS | IN | NUMBER |
| 2 | PCODFISCAL | IN | NUMBER |
| 3 | PCODOPER | IN | VARCHAR2 |
| 4 | PCONDVENDA | IN | NUMBER |
| 5 | PCLIENTESUFRAMA | IN | VARCHAR2 |
| 6 | PPRODUTOIMPORTADO | IN | VARCHAR2 |
| 7 | PTIPOCLIENT | IN | VARCHAR2 |
| 8 | PPISCOFINSCUM | IN | VARCHAR2 |
| 9 | PFILIALORIGEM | IN | VARCHAR2 |
| 10 | PDATAVIGENCIA | IN | DATE |
| 11 | PCODIGOCLIENTE | IN | VARCHAR2 |
| 12 | PCODEXCTRIBPISCOFINS | IN | NUMBER |
| 13 | PNCM | IN | VARCHAR2 |

#### `GET_CSTPISCONFINS_DEV`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |
| 1 | P_TRIB | IN | VARCHAR2 |
| 2 | P_DATA | IN | DATE |
| 3 | P_CONSUMIDOR | IN | VARCHAR2 |

#### `GET_DADOS_CREDITOPRESUMIDO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | P_CODBENEFICIOFISCAL | IN | VARCHAR2 |
| 2 | P_CODST | IN | NUMBER |
| 3 | P_ALIQICMSNF | IN | NUMBER |
| 4 | P_CONTRIBUINTECONSFINAL | IN | VARCHAR2 |
| 5 | P_TIPO_EMPRESA | IN | VARCHAR2 |
| 6 | P_TIPO_PESSOA | IN | VARCHAR2 |
| 7 | P_ORIGEM_MERC | IN | VARCHAR2 |
| 8 | P_SIT_TRIBUT | IN | VARCHAR2 |
| 9 | P_CODFISCAL | IN | NUMBER |
| 10 | P_NCM | IN | VARCHAR2 |
| 11 | P_PUNITCONT | IN | NUMBER |
| 12 | P_VLIPI | IN | NUMBER |
| 13 | P_VLFRETE | IN | NUMBER |
| 14 | P_VLST | IN | NUMBER |
| 15 | P_VLOUTROS | IN | NUMBER |
| 16 | P_BASEICMS | IN | NUMBER |
| 17 | P_PERCBASERED | IN | NUMBER |
| 18 | P_BASECREDITOPRESUMIDO | OUT | NUMBER |
| 19 | P_VLCREDITOPRESUMIDO | OUT | NUMBER |
| 20 | P_ALIQCREDITOPRESUMIDO | OUT | NUMBER |
| 21 | P_CCREDPRESUMIDO | OUT | VARCHAR2 |
| 22 | P_IDCREDPRESUMIDO | OUT | NUMBER |
| 23 | P_MSG | OUT | VARCHAR2 |

#### `GET_DADOS_ICMS`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |
| 1 | P_CODFILIAL | IN | VARCHAR2 |
| 2 | P_TIPO | IN | VARCHAR2 |
| 3 | P_CURSOR | IN | VARCHAR2 |
| 4 | P_ROWIDPCMOV | IN | VARCHAR2 |
| 5 | P_ESTENT | IN | VARCHAR2 |
| 6 | P_CHAVENFE | IN | VARCHAR2 |
| 7 | P_CONSLIVRO | IN | VARCHAR2 |
| 8 | P_NFCOMPLEMENTAR | IN | VARCHAR2 |

#### `GET_DADOS_TRIBUTACAO_IPI`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | P_CODCLI | IN | NUMBER |
| 2 | P_CODPROD | IN | NUMBER |
| 3 | P_CODFILIAL | IN | VARCHAR2 |
| 4 | P_DATAOPERACAO | IN | DATE |
| 5 | P_CST_ENTRADA | OUT | NUMBER |
| 6 | P_CST_SAIDA | OUT | NUMBER |
| 7 | P_GERABASEALIQZERO | OUT | VARCHAR2 |
| 8 | P_MSG | OUT | VARCHAR2 |
| 9 | P_CODFISCAL | IN | NUMBER |
| 10 | P_TIPO_VENDA | IN | VARCHAR2 |
| 11 | P_TIPO_ENTRADA | IN | VARCHAR2 |
| 12 | P_CODIGO_OPERACAO | IN | VARCHAR2 |
| 13 | P_CODENQENTRADA | OUT | VARCHAR2 |
| 13 | P_FINALIDADENFE | IN | VARCHAR2 |
| 14 | P_CODENQSAIDA | OUT | VARCHAR2 |
| 15 | P_FINALIDADENFE | IN | VARCHAR2 |

#### `GET_DESCRICAO_NATUREZA_OP`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | P_CODFISCAL | IN | NUMBER |
| 2 | P_CODOPER | IN | VARCHAR2 |
| 3 | P_CODROTINAORIGEM | IN | NUMBER |
| 4 | P_CHEQUEMORADIA | IN | VARCHAR2 |

#### `GET_FORMULA_CREDPRESUMIDO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | P_CODBENEFICIOFISCAL | IN | VARCHAR2 |
| 2 | P_CODST | IN | NUMBER |
| 3 | P_ALIQICMSNF | IN | NUMBER |
| 4 | P_CONTRIBUINTECONSFINAL | IN | VARCHAR2 |
| 5 | P_TIPO_EMPRESA | IN | VARCHAR2 |
| 6 | P_TIPO_PESSOA | IN | VARCHAR2 |
| 7 | P_ORIGEM_MERC | IN | VARCHAR2 |
| 8 | P_SIT_TRIBUT | IN | VARCHAR2 |
| 9 | P_CODFISCAL | IN | NUMBER |
| 10 | P_NCM | IN | VARCHAR2 |
| 11 | P_ALIQCREDPRESUMIDO | OUT | NUMBER |
| 12 | P_FORMULACREDPRES | OUT | VARCHAR2 |
| 13 | P_CCREDPRESUMIDO | OUT | VARCHAR2 |
| 14 | P_IDCREDPRESUMIDO | OUT | NUMBER |

#### `GET_HORACERTA_TIMEZONE`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | DATE |
| 1 | P_UF | IN | VARCHAR2 |

#### `GET_NATUREZAOPERACAO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | P_CODFISCAL | IN | VARCHAR2 |
| 2 | P_CODOPER | IN | VARCHAR2 |
| 3 | P_CODROTINAEMISSAO | IN | VARCHAR2 |

#### `GRAVAR_ENQUADRAMENTO_IPI`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_TRANSACAO | IN | NUMBER |
| 2 | P_MOVIMENTO | IN | VARCHAR2 |
| 3 | MSG | OUT | VARCHAR2 |

#### `NFE_DENEGADA`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | P_SITUACAONFE | IN | VARCHAR2 |
| 2 | P_DATADOCUMENTOS | IN | DATE |

#### `OBTERCODIGOCEST_1_3`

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

#### `OBTER_ALIQUOTAS_PISCOFINS`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | PL/SQL BOOLEAN |
| 1 | P_CODPROD | IN | NUMBER |
| 2 | P_CODFISCAL | IN | NUMBER |
| 3 | P_CODOPER | IN | VARCHAR2 |
| 4 | P_CONDVENDA | IN | NUMBER |
| 5 | P_CODTRIB | IN | NUMBER |
| 6 | P_CODIGO_FILIAL | IN | VARCHAR2 |
| 7 | P_DATAO_PERACAO | IN | DATE |
| 8 | P_CODIGO_CLIENTE | IN | VARCHAR2 |
| 9 | P_NCM | IN | VARCHAR2 |
| 10 | P_PERPIS | OUT | NUMBER |
| 11 | P_PERCOFINS | OUT | NUMBER |
| 12 | P_MENSAGEM_RETORNO | OUT | VARCHAR2 |

#### `PODE_DEDUZIR_ICMS_BCPISCOFINS`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | P_CODFILIAL | IN | VARCHAR2 |
| 2 | P_DATA | IN | DATE |

#### `RETORNAULTIMAENTRADA`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |
| 1 | PCOPROD | IN | NUMBER |
| 2 | PDATA | IN | DATE |
| 3 | PFILIAL | IN | VARCHAR2 |

#### `TIPO_TRIBUT_REFORMA_TO_JSON`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | CLOB |
| 1 | P_DADOS | IN | PL/SQL RECORD |

---
*Documentação gerada automaticamente.*
