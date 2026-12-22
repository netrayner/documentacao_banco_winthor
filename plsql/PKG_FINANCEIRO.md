# ⚙️ PACKAGE: PKG_FINANCEIRO

**Tabelas `PC*` referenciadas:** [PCCENTROCUSTO](../tables/fiscal/PCCENTROCUSTO.md), [PCCONTA](../tables/financeiro/PCCONTA.md), [PCCONTACENTROCUSTO](../tables/fiscal/PCCONTACENTROCUSTO.md), [PCLANC](../tables/financeiro/PCLANC.md), [PCLANCBLOQ](../tables/financeiro/PCLANCBLOQ.md), [PCMONITORAMENTO](../tables/outros/PCMONITORAMENTO.md), [PCPAGAMENTOJUROSDESCONTO](../tables/financeiro/PCPAGAMENTOJUROSDESCONTO.md), [PCPARAMFILIAL](../tables/outros/PCPARAMFILIAL.md), [PCPREST](../tables/financeiro/PCPREST.md), [PCRATEIOCENTROCUSTO](../tables/fiscal/PCRATEIOCENTROCUSTO.md), [PCRATEIOCENTROCUSTOBLOQ](../tables/fiscal/PCRATEIOCENTROCUSTOBLOQ.md), [PCRECEBIMENTOJUROSDESCONTO](../tables/financeiro/PCRECEBIMENTOJUROSDESCONTO.md)

### Assinaturas e Parâmetros

#### `ADDLOG`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_FONTE | IN | VARCHAR2 |
| 2 | P_LOG | IN | VARCHAR2 |

#### `APROVAR_SUPLEMENTACAO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_STATUS_OUT | OUT | VARCHAR2 |
| 2 | P_MENSAGEM_OUT | OUT | VARCHAR2 |
| 3 | P_RECNUM | IN | NUMBER |
| 4 | P_MATRICULA | IN | NUMBER |

#### `CHECKLIST_FINANCEIRO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_RECNUMPRINC | IN | NUMBER |
| 2 | P_RECNUM | IN | NUMBER |
| 3 | P_CODROTINA | IN | NUMBER |

#### `DEL_PCPAGAMENTOJUROSDESCONTO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_RECNUM | IN | NUMBER |

#### `DEL_PCRATEIOCENTROCUSTO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_STATUS_OUT | OUT | VARCHAR2 |
| 2 | P_MENSAGEM_OUT | OUT | VARCHAR2 |
| 3 | P_RECNUM | IN | NUMBER |

#### `DEL_PCRATEIOCENTROCUSTOBLOQ`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_STATUS_OUT | OUT | VARCHAR2 |
| 2 | P_MENSAGEM_OUT | OUT | VARCHAR2 |
| 3 | P_RECNUM | IN | NUMBER |

#### `DEL_PCRECEBIMENTOJUROSDESCONTO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_NUMTRANSVENDA | IN | NUMBER |
| 2 | P_PREST | IN | VARCHAR2 |
| 3 | P_CODCLI | IN | NUMBER |
| 4 | P_CODFILIAL | IN | VARCHAR2 |

#### `EXP_PCLANCBLOQ`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_STATUS_OUT | OUT | VARCHAR2 |
| 2 | P_MENSAGEM_OUT | OUT | VARCHAR2 |
| 3 | P_RECNUM | IN | NUMBER |

#### `EXP_PCRATEIOCENTROCUSTOBLOQ`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_STATUS_OUT | OUT | VARCHAR2 |
| 2 | P_MENSAGEM_OUT | OUT | VARCHAR2 |
| 3 | P_RECNUM | IN | NUMBER |

#### `INS_PCPAGAMENTOJUROSDESCONTO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_RECNUM | IN | NUMBER |
| 2 | P_NUMNOTA | IN | NUMBER |
| 3 | P_CODFILIAL | IN | VARCHAR2 |
| 4 | P_DUPLIC | IN | VARCHAR2 |
| 5 | P_PREST | IN | VARCHAR2 |
| 6 | P_CODFORNEC | IN | NUMBER |
| 7 | P_VPAGO | IN | NUMBER |
| 8 | P_VALORJUROS | IN | NUMBER |
| 9 | P_VALORDESC | IN | NUMBER |
| 10 | P_DTPAG | IN | DATE |
| 11 | P_RECNUMPRINC | IN | NUMBER |

#### `INS_PCRATEIOCENTROCUSTO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_STATUS_OUT | OUT | VARCHAR2 |
| 2 | P_MENSAGEM_OUT | OUT | VARCHAR2 |
| 3 | P_RECNUM | IN | NUMBER |
| 4 | P_CODCONTA | IN | NUMBER |
| 5 | P_CODIGOCENTROCUSTO | IN | VARCHAR2 |
| 6 | P_VALOR | IN | NUMBER |
| 7 | P_PERCRATEIO | IN | NUMBER |
| 8 | P_DTLANC | IN | DATE |
| 9 | P_CONTRAPARTIDA | IN | VARCHAR2 |
| 10 | P_RECNUMPRINC | IN | NUMBER |
| 11 | P_CODFILIAL | IN | VARCHAR2 |
| 12 | P_ORCAMENTOEXCEDIDO | IN | VARCHAR2 |
| 13 | P_NUMTRANSPISCOFINS | IN | NUMBER |
| 14 | P_RECNUMREF | IN | NUMBER |
| 15 | P_PERCRATCONTREF | IN | NUMBER |
| 16 | P_TIPOTRIB | IN | VARCHAR2 |
| 17 | P_LANCIMPRETIDO | IN | VARCHAR2 |

#### `INS_PCRATEIOCENTROCUSTOBLOQ`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_STATUS_OUT | OUT | VARCHAR2 |
| 2 | P_MENSAGEM_OUT | OUT | VARCHAR2 |
| 3 | P_RECNUM | IN | NUMBER |
| 4 | P_CODCONTA | IN | NUMBER |
| 5 | P_CODIGOCENTROCUSTO | IN | VARCHAR2 |
| 6 | P_VALOR | IN | NUMBER |
| 7 | P_PERCRATEIO | IN | NUMBER |
| 8 | P_DTLANC | IN | DATE |
| 9 | P_CONTRAPARTIDA | IN | VARCHAR2 |
| 10 | P_RECNUMPRINC | IN | NUMBER |
| 11 | P_CODFILIAL | IN | VARCHAR2 |
| 12 | P_ORCAMENTOEXCEDIDO | IN | VARCHAR2 |
| 13 | P_NUMTRANSPISCOFINS | IN | NUMBER |
| 14 | P_RECNUMREF | IN | NUMBER |
| 15 | P_PERCRATCONTREF | IN | NUMBER |
| 16 | P_TIPOTRIB | IN | VARCHAR2 |
| 17 | P_LANCIMPRETIDO | IN | VARCHAR2 |

#### `INS_PCRECEBIMENTOJUROSDESCONTO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_NUMTRANSVENDA | IN | NUMBER |
| 2 | P_PREST | IN | VARCHAR2 |
| 3 | P_CODCLI | IN | NUMBER |
| 4 | P_CODFILIAL | IN | VARCHAR2 |
| 5 | P_VPAGO | IN | NUMBER |
| 6 | P_VALORMULTA | IN | NUMBER |
| 7 | P_VALORJUROS | IN | NUMBER |
| 8 | P_VALORDESC | IN | NUMBER |
| 9 | P_DTPAG | IN | DATE |
| 10 | P_NUMTRANSVENDAORIG | IN | NUMBER |
| 11 | P_PRESTORIG | IN | VARCHAR2 |

#### `PKG_FINANCEIRO`

*Sem parâmetros.*

#### `PROCESSA_PAGAMENTO_JD`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_RECNUM | IN | NUMBER |
| 2 | P_NUMNOTA | IN | NUMBER |
| 3 | P_CODFILIAL | IN | VARCHAR2 |
| 4 | P_DUPLIC | IN | VARCHAR2 |
| 5 | P_PREST | IN | VARCHAR2 |
| 6 | P_CODFORNEC | IN | NUMBER |
| 7 | P_VPAGOBORDERO | IN | NUMBER |
| 8 | P_TXPERM | IN | NUMBER |
| 9 | P_DESCONTOFIN | IN | NUMBER |
| 10 | P_DTPAGTO | IN | DATE |
| 11 | P_RECNUMPRINC | IN | NUMBER |
| 12 | P_DTESTORNOBAIXA | IN | DATE |
| 13 | P_DTCANCEL | IN | DATE |
| 14 | P_DTDESD | IN | DATE |

#### `PROCESSA_RATEIOCENTROCUSTO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_RECNUMPRINC | IN | NUMBER |
| 2 | P_RECNUM | IN | NUMBER |

#### `PROCESSA_RATEIO_PCLANC`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_RECNUMPRINC | IN | NUMBER |
| 2 | P_RECNUM | IN | NUMBER |

#### `PROCESSA_RATEIO_PCLANCBLOQ`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_RECNUMPRINC | IN | NUMBER |
| 2 | P_RECNUM | IN | NUMBER |

#### `PROCESSA_RECEBIMENTO_JD`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_OLD_DTPAG | IN | DATE |
| 2 | P_NEW_DTPAG | IN | DATE |
| 3 | P_NEW_CODCOB | IN | VARCHAR2 |
| 4 | P_NEW_DTESTORNO | IN | DATE |
| 5 | P_NUMTRANSVENDA | IN | NUMBER |
| 6 | P_PREST | IN | VARCHAR2 |
| 7 | P_CODCLI | IN | NUMBER |
| 8 | P_CODFILIAL | IN | VARCHAR2 |
| 9 | P_VPAGO | IN | NUMBER |
| 10 | P_VALORMULTA | IN | NUMBER |
| 11 | P_VALORJUROS | IN | NUMBER |
| 12 | P_VALORDESC | IN | NUMBER |
| 13 | P_DTPAG | IN | DATE |
| 14 | P_NUMTRANSVENDAORIG | IN | NUMBER |
| 15 | P_PRESTORIG | IN | VARCHAR2 |

#### `RECUPERA_RATEIOCENTROCUSTO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_RECNUM | IN | NUMBER |
| 2 | P_CONTADOR | IN | NUMBER |

#### `RECUPERA_RATEIOCENTROCUSTOBLOQ`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_RECNUM | IN | NUMBER |
| 2 | P_CONTADOR | IN | NUMBER |

---
*Documentação gerada automaticamente.*
