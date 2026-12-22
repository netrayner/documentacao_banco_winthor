# ⚙️ PACKAGE: PC_PKG_CONTROLARSALDORCA_MED

**Tabelas `PC*` referenciadas:** [PCCONSUM](../tables/outros/PCCONSUM.md), [PCGERENTE](../tables/core/PCGERENTE.md), [PCLOGRCA](../tables/vendas/PCLOGRCA.md), [PCNFENT](../tables/compras/PCNFENT.md), [PCNFSAIDPREFAT](../tables/outros/PCNFSAIDPREFAT.md), [PCPEDC](../tables/vendas/PCPEDC.md), [PCPEDI](../tables/vendas/PCPEDI.md), [PCPRESTPREFAT](../tables/fiscal/PCPRESTPREFAT.md), [PCSUPERV](../tables/core/PCSUPERV.md), [PCUSUARI](../tables/core/PCUSUARI.md)

### Comentários do Código (Oracle)

```text
Histórico ***************************************
```

### Assinaturas e Parâmetros

#### `BUSCARVERSAO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |

#### `CCFINRCA_ALTERAR_PRECO_QT`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | PL/SQL BOOLEAN |
| 1 | P_CODFUNCLANC | IN | NUMBER |
| 2 | P_ROTINALANC | IN | NUMBER |
| 3 | P_CODUSUR | IN | NUMBER |
| 4 | P_NUMPED | IN | NUMBER |
| 5 | P_CODPROD | IN | NUMBER |
| 6 | P_NUMSEQ | IN | NUMBER |
| 7 | P_QTNOVA | IN | NUMBER |
| 8 | P_PVENDANOVO | IN | NUMBER |
| 9 | P_MENSAGEM | OUT | VARCHAR2 |

#### `CCFINRCA_ALTERA_DESCFIN_PEDIDO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | PL/SQL BOOLEAN |
| 1 | P_CODFUNCLANC | IN | NUMBER |
| 2 | P_ROTINALANC | IN | NUMBER |
| 3 | P_CODUSUR | IN | NUMBER |
| 4 | P_NUMPED | IN | NUMBER |
| 5 | P_NOVODESCFIN | IN | NUMBER |
| 6 | P_MENSAGEM | OUT | VARCHAR2 |

#### `CCFINRCA_CANCELA_DEVOLUCAO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | PL/SQL BOOLEAN |
| 1 | P_CODFUNCLANC | IN | NUMBER |
| 2 | P_ROTINALANC | IN | NUMBER |
| 3 | P_CODUSUR | IN | NUMBER |
| 4 | P_NUMTRANSENT | IN | NUMBER |
| 5 | P_MENSAGEM | OUT | VARCHAR2 |

#### `CCFINRCA_CANCELA_NOTAFISCAL`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | PL/SQL BOOLEAN |
| 1 | P_CODFUNCLANC | IN | NUMBER |
| 2 | P_ROTINALANC | IN | NUMBER |
| 3 | P_CODUSUR | IN | NUMBER |
| 4 | P_NUMTRANSVENDA | IN | NUMBER |
| 5 | P_CANCELAPEDIDO | IN | VARCHAR2 |
| 6 | P_MENSAGEM | OUT | VARCHAR2 |

#### `CCFINRCA_DEVOLVE_NOTAFISCAL`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | PL/SQL BOOLEAN |
| 1 | P_CODFUNCLANC | IN | NUMBER |
| 2 | P_ROTINALANC | IN | NUMBER |
| 3 | P_CODUSUR | IN | NUMBER |
| 4 | P_NUMTRANSENT | IN | NUMBER |
| 5 | P_MENSAGEM | OUT | VARCHAR2 |

#### `CCFINRCA_EXCLUIR_ITEM_PEDIDO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | PL/SQL BOOLEAN |
| 1 | P_CODFUNCLANC | IN | NUMBER |
| 2 | P_ROTINALANC | IN | NUMBER |
| 3 | P_CODUSUR | IN | NUMBER |
| 4 | P_NUMPED | IN | NUMBER |
| 5 | P_CODPROD | IN | NUMBER |
| 6 | P_NUMSEQ | IN | NUMBER |
| 7 | P_QTNOVA | IN | NUMBER |
| 8 | P_PRECONOVO | IN | NUMBER |
| 9 | P_MENSAGEM | OUT | VARCHAR2 |

#### `CCFINRCA_FATURA_PEDIDO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | PL/SQL BOOLEAN |
| 1 | P_CODFUNCLANC | IN | NUMBER |
| 2 | P_ROTINALANC | IN | NUMBER |
| 3 | P_CODUSUR | IN | NUMBER |
| 4 | P_NUMPED | IN | NUMBER |
| 5 | P_MENSAGEM | OUT | VARCHAR2 |

#### `CCFINRCA_INCLUIR_ITEM_PEDIDO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | PL/SQL BOOLEAN |
| 1 | P_CODFUNCLANC | IN | NUMBER |
| 2 | P_ROTINALANC | IN | NUMBER |
| 3 | P_CODUSUR | IN | NUMBER |
| 4 | P_NUMPED | IN | NUMBER |
| 5 | P_CODPROD | IN | NUMBER |
| 6 | P_NUMSEQ | IN | NUMBER |
| 7 | P_MENSAGEM | OUT | VARCHAR2 |

#### `CCFINRCA_LANCA_MOVIMENTO_CAIXA`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_CODFUNCLANC | IN | NUMBER |
| 2 | P_ROTINALANC | IN | NUMBER |
| 3 | P_NUMCHECKOUT | IN | NUMBER |
| 4 | P_CODFUNCCHECKOUT | IN | NUMBER |
| 5 | P_DATAEMISSAO | IN | DATE |
| 6 | P_MENSAGEM | OUT | VARCHAR2 |

#### `CCFINRCA_LANCA_MOVIMENTO_CARGA`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_CODFUNCLANC | IN | NUMBER |
| 2 | P_ROTINALANC | IN | NUMBER |
| 3 | P_NUMCAR | IN | NUMBER |
| 4 | P_DATAEMISSAO_INICIAL | IN | DATE |
| 5 | P_DATAEMISSAO_FINAL | IN | DATE |
| 6 | P_MENSAGEM | OUT | VARCHAR2 |

#### `CCFINRCA_SALDORCAMENOSDESCFIN`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |
| 1 | PCODUSUR | IN | NUMBER |
| 2 | PCODFILIAL | IN | VARCHAR2 |

#### `CCGER_CHECAR_DISPONIVEL_ATUAL`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |
| 1 | P_CODGERENTE | IN | NUMBER |

#### `CCGER_CHECAR_LIMITE_CREDITO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |
| 1 | P_CODGERENTE | IN | NUMBER |

#### `CCGER_CHECAR_SALDO_ATUAL`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |
| 1 | P_CODGERENTE | IN | NUMBER |

#### `CCRCA_ALTERAR_PRECO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | PL/SQL BOOLEAN |
| 1 | P_CODFUNCLANC | IN | NUMBER |
| 2 | P_ROTINALANC | IN | NUMBER |
| 3 | P_CODUSUR | IN | NUMBER |
| 4 | P_NUMPED | IN | NUMBER |
| 5 | P_CODPROD | IN | NUMBER |
| 6 | P_NUMSEQ | IN | NUMBER |
| 7 | P_QTANTERIOR | IN | NUMBER |
| 8 | P_PVENDAANTERIOR | IN | NUMBER |
| 9 | P_PBASERCAANTERIOR | IN | NUMBER |
| 10 | P_PTABELAANTERIOR | IN | NUMBER |

#### `CCRCA_ALTERAR_PRECO_QT`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | PL/SQL BOOLEAN |
| 1 | P_CODFUNCLANC | IN | NUMBER |
| 2 | P_ROTINALANC | IN | NUMBER |
| 3 | P_CODUSUR | IN | NUMBER |
| 4 | P_NUMPED | IN | NUMBER |
| 5 | P_CODPROD | IN | NUMBER |
| 6 | P_NUMSEQ | IN | NUMBER |
| 7 | P_QTANTERIOR | IN | NUMBER |

#### `CCRCA_ALTERAR_RCA`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | PL/SQL BOOLEAN |
| 1 | P_CODUSURORIG | IN | NUMBER |
| 2 | P_CODUSURDESTINO | IN | NUMBER |
| 3 | P_CODFUNCLANC | IN | NUMBER |
| 4 | P_ROTINALANC | IN | NUMBER |
| 5 | P_NUMPED | IN | NUMBER |

#### `CCRCA_BLOQUEAR_REGISTRO_RCA`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_CODUSUR | IN | NUMBER |

#### `CCRCA_BUSCAR_SALDO_VENDA`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |
| 1 | P_NUMPED | IN | NUMBER |
| 2 | P_CODUSUR | IN | NUMBER |

#### `CCRCA_CHECAR_ALTERAR_RCA`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | PL/SQL BOOLEAN |
| 1 | P_CODUSURORIG | IN | NUMBER |
| 2 | P_CODUSURDESTINO | IN | NUMBER |
| 3 | P_CODFUNCLANC | IN | NUMBER |
| 4 | P_ROTINALANC | IN | NUMBER |
| 5 | P_NUMPED | IN | NUMBER |

#### `CCRCA_CHECAR_DISPONIVEL_ATUAL`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |
| 1 | P_CODUSUR | IN | NUMBER |

#### `CCRCA_CHECAR_LIMITE_CREDITO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |
| 1 | P_CODUSUR | IN | NUMBER |

#### `CCRCA_CHECAR_SALDO_ATUAL`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |
| 1 | P_CODUSUR | IN | NUMBER |

#### `CCRCA_EXCLUIR_ITEM_DEV`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | PL/SQL BOOLEAN |
| 1 | P_CODFUNCLANC | IN | NUMBER |
| 2 | P_ROTINALANC | IN | NUMBER |
| 3 | P_NUMTRANSENT | IN | NUMBER |
| 4 | P_CODUSUR | IN | NUMBER |
| 5 | P_CODPROD | IN | NUMBER |
| 6 | P_NUMSEQ | IN | NUMBER |

#### `CCRCA_EXCLUIR_ITEM_NF`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | PL/SQL BOOLEAN |
| 1 | P_CODFUNCLANC | IN | NUMBER |
| 2 | P_ROTINALANC | IN | NUMBER |
| 3 | P_CODUSUR | IN | NUMBER |
| 4 | P_NUMTRANSVENDA | IN | NUMBER |
| 5 | P_CODPROD | IN | NUMBER |
| 6 | P_NUMSEQ | IN | NUMBER |
| 7 | P_QTANTERIOR | IN | NUMBER |

#### `CCRCA_EXCLUIR_ITEM_PEDIDO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | PL/SQL BOOLEAN |
| 1 | P_CODFUNCLANC | IN | NUMBER |
| 2 | P_ROTINALANC | IN | NUMBER |
| 3 | P_CODUSUR | IN | NUMBER |
| 4 | P_NUMPED | IN | NUMBER |
| 5 | P_CODPROD | IN | NUMBER |
| 6 | P_NUMSEQ | IN | NUMBER |
| 7 | P_QTANTERIOR | IN | NUMBER |

#### `CCRCA_FIM_EDICAO_PEDIDO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_NUMPED | IN | NUMBER |
| 2 | P_CODFUNCLANC | IN | NUMBER |
| 3 | P_ROTINALANC | IN | NUMBER |

#### `CCRCA_INCLUIR_ITEM_DEV`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | PL/SQL BOOLEAN |
| 1 | P_CODFUNCLANC | IN | NUMBER |
| 2 | P_ROTINALANC | IN | NUMBER |
| 3 | P_NUMTRANSENT | IN | NUMBER |
| 4 | P_CODUSUR | IN | NUMBER |
| 5 | P_CODPROD | IN | NUMBER |
| 6 | P_NUMSEQ | IN | NUMBER |

#### `CCRCA_INCLUIR_ITEM_NF`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | PL/SQL BOOLEAN |
| 1 | P_CODFUNCLANC | IN | NUMBER |
| 2 | P_ROTINALANC | IN | NUMBER |
| 3 | P_CODUSUR | IN | NUMBER |
| 4 | P_NUMTRANSVENDA | IN | NUMBER |
| 5 | P_CODPROD | IN | NUMBER |
| 6 | P_NUMSEQ | IN | NUMBER |

#### `CCRCA_INCLUIR_ITEM_PEDIDO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | PL/SQL BOOLEAN |
| 1 | P_CODFUNCLANC | IN | NUMBER |
| 2 | P_ROTINALANC | IN | NUMBER |
| 3 | P_CODUSUR | IN | NUMBER |
| 4 | P_NUMPED | IN | NUMBER |
| 5 | P_CODPROD | IN | NUMBER |
| 6 | P_NUMSEQ | IN | NUMBER |

#### `CCRCA_INCLUIR_TITULO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | P_NUMPED | IN | NUMBER |
| 2 | P_NUMTRANSVENDA | IN | NUMBER |
| 3 | P_PREST | IN | VARCHAR2 |
| 4 | P_VALORPREST | IN | NUMBER |
| 5 | P_CODFUNCLANC | IN | NUMBER |
| 6 | P_ROTINALANC | IN | NUMBER |

#### `CCRCA_INICIO_EDICAO_PEDIDO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_NUMPED | IN | NUMBER |
| 2 | P_CODFUNCLANC | IN | NUMBER |
| 3 | P_ROTINALANC | IN | NUMBER |

#### `CCRCA_LANCAR_MOVIMENTO_CAIXA`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_CODFUNCLANC | IN | NUMBER |
| 2 | P_ROTINALANC | IN | NUMBER |
| 3 | P_NUMCHECKOUT | IN | NUMBER |
| 4 | P_CODFUNCCHECKOUT | IN | NUMBER |
| 5 | P_DATAEMISSAO | IN | DATE |
| 6 | P_MENSAGEM | OUT | VARCHAR2 |

#### `CCRCA_LANCAR_MOVIMENTO_CARGA`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_CODFUNCLANC | IN | NUMBER |
| 2 | P_ROTINALANC | IN | NUMBER |
| 3 | P_NUMCAR | IN | NUMBER |
| 4 | P_DATAEMISSAO_INICIAL | IN | DATE |
| 5 | P_DATAEMISSAO_FINAL | IN | DATE |
| 6 | P_MENSAGEM | OUT | VARCHAR2 |

#### `CCRCA_RETORNA_SALDO_ITEMPEDIDO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |
| 1 | P_NUMPED | IN | NUMBER |
| 2 | P_CODUSUR | IN | NUMBER |
| 3 | P_CODPROD | IN | NUMBER |
| 4 | P_NUMSEQ | IN | NUMBER |
| 5 | P_QT | IN | NUMBER |
| 6 | P_TIPO | IN | VARCHAR2 |
| 7 | P_ROTINA | IN | NUMBER |
| 8 | P_PERCRATEIOCREDRCASUPERVISOR | IN | NUMBER |

#### `CCRCA_SALDO_ITEM`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |
| 1 | P_USACREDRCA | IN | VARCHAR2 |
| 2 | P_USADEBCREDRCA | IN | VARCHAR2 |
| 3 | P_BROKER | IN | VARCHAR2 |
| 4 | P_ORIGEMPED | IN | VARCHAR2 |
| 5 | P_BONIFICALTDEBCREDRCA | IN | VARCHAR2 |
| 6 | P_TROCAALTDEBCREDRCA | IN | VARCHAR2 |
| 7 | P_CRMALTDEBCREDRCA | IN | VARCHAR2 |
| 8 | P_BROKERALTDEBCREDRCA | IN | VARCHAR2 |
| 9 | P_TIPOMOVCCRCA | IN | VARCHAR2 |
| 10 | P_CONDVENDA | IN | NUMBER |
| 11 | P_BRINDE | IN | VARCHAR2 |
| 12 | P_CODUSUR | IN | NUMBER |
| 13 | P_TIPO | IN | VARCHAR2 |
| 14 | P_PVENDA | IN | NUMBER |
| 15 | P_PTABELA | IN | NUMBER |
| 16 | P_PBASERCA | IN | NUMBER |
| 17 | P_QT | IN | NUMBER |
| 18 | P_USADEBCREDRCABRIND | IN | VARCHAR2 |
| 19 | P_MOVIMENTACONTACORRENTERCA | IN | VARCHAR2 |
| 20 | P_STPVENDA | IN | NUMBER |
| 20 | P_PRODBONIFIC | IN | VARCHAR2 |
| 21 | P_STPTABELA | IN | NUMBER |
| 22 | P_STPBASERCA | IN | NUMBER |
| 23 | P_PRODBONIFIC | IN | VARCHAR2 |

#### `CCRCA_VALIDAR_ACERTO_NF`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_CODFUNCLANC | IN | NUMBER |
| 2 | P_ROTINALANC | IN | NUMBER |
| 3 | P_NUMTRANSVENDA | IN | NUMBER |

#### `CCRCA_VERIFICAR_FECHAMENTO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | PL/SQL BOOLEAN |
| 1 | P_NUMTRANSVENDA | IN | NUMBER |

#### `CCSUP_CHECAR_DISPONIVEL_ATUAL`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |
| 1 | P_CODSUPERVISOR | IN | NUMBER |

#### `CCSUP_CHECAR_LIMITE_CREDITO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |
| 1 | P_CODSUPERVISOR | IN | NUMBER |

#### `CCSUP_CHECAR_SALDO_ATUAL`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |
| 1 | P_CODSUPERVISOR | IN | NUMBER |

#### `CONTROLASALDORCA`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | PNUMPED | IN | NUMBER |
| 1 | PSUSACREDRCAPCCONSUM | IN | VARCHAR2 |
| 2 | VMSG | OUT | VARCHAR2 |
| 2 | PSUSADEBCREDRCA | IN | VARCHAR2 |
| 3 | PCODPROD | IN | NUMBER |
| 3 | PSBRINDE | IN | VARCHAR2 |
| 4 | PNUMSEQ | IN | NUMBER |
| 4 | PSBONIFICAALTDEBCREDRCA | IN | VARCHAR2 |
| 5 | PSTROCAALTDEBCREDRCA | IN | VARCHAR2 |
| 6 | PSBROKER | IN | VARCHAR2 |
| 7 | PSBROKERALTDEBCREDRCA | IN | VARCHAR2 |
| 8 | PSORIGEMPED | IN | VARCHAR2 |
| 9 | PSCRMALTDEBCREDRCA | IN | VARCHAR2 |
| 10 | PSUSADEBCREDRCACLIENTE | IN | VARCHAR2 |
| 11 | PICONDVENDA | IN | NUMBER |
| 12 | PSBONIFICACAOMOVIMENTACC | IN | VARCHAR2 |
| 13 | PIVERSAOINTEGRADORA | IN | NUMBER |

#### `F_RATEIOCREDRCASUPERV_ATIVO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | PL/SQL BOOLEAN |

#### `OBTERRCACONTACORRENTE`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |
| 1 | PI_NCODUSUR | IN | NUMBER |
| 2 | PI_NNUMPED | IN | NUMBER |

#### `OBTERSALDORCAPEDIDOSNAOFAT`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |
| 1 | PI_VTIPOCHAMADA | IN | VARCHAR2 |
| 2 | PI_NCODUSUR | IN | NUMBER |
| 3 | PI_NNUMPED | IN | NUMBER |

#### `PC_PKG_CONTROLARSALDORCA_MED`

*Sem parâmetros.*

#### `PROC_LERPARAMETROS`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | VSMENSAGEM | OUT | VARCHAR2 |

---
*Documentação gerada automaticamente.*
