# ⚙️ PACKAGE: PKG_ANALISAR_ESTOQUE

**Tabelas `PC*` referenciadas:** [PCCONSUM](../PCCONSUM.md), [PCCONTROLEITEMLIVROFISCAL](../PCCONTROLEITEMLIVROFISCAL.md), [PCCONTROLELIVROFISCAL](../PCCONTROLELIVROFISCAL.md), [PCEMPR](../PCEMPR.md), [PCEST](../PCEST.md), [PCESTCOM](../PCESTCOM.md), [PCESTENDERECO](../PCESTENDERECO.md), [PCESTOQUEDEPOSITO](../PCESTOQUEDEPOSITO.md), [PCESTOQUEDEPOSITOPROD](../PCESTOQUEDEPOSITOPROD.md), [PCFILIAL](../PCFILIAL.md), [PCFINANC](../PCFINANC.md), [PCFINANC2](../PCFINANC2.md), [PCHISTEST](../PCHISTEST.md), [PCHISTESTFILA](../PCHISTESTFILA.md), [PCHISTESTLOTE](../PCHISTESTLOTE.md), [PCLANC](../PCLANC.md), [PCLISTADIAS](../PCLISTADIAS.md), [PCLOGJOB](../PCLOGJOB.md), [PCLOGRECEST](../PCLOGRECEST.md), [PCLOG_RECALCULOPROD](../PCLOG_RECALCULOPROD.md), [PCLOTE](../PCLOTE.md), [PCMENSAGEMLOGFALHA](../PCMENSAGEMLOGFALHA.md), [PCMOV](../PCMOV.md), [PCMOVCOMPLE](../PCMOVCOMPLE.md), [PCMOVEND](../PCMOVEND.md), [PCMOVPREFAT](../PCMOVPREFAT.md), [PCNFENT](../PCNFENT.md), [PCNFSAID](../PCNFSAID.md), [PCNFSAIDPREFAT](../PCNFSAIDPREFAT.md), [PCOPC](../PCOPC.md), [PCOPI](../PCOPI.md), [PCOPILOTE](../PCOPILOTE.md), [PCPARAMFILIAL](../PCPARAMFILIAL.md), [PCPEDC](../PCPEDC.md), [PCPEDI](../PCPEDI.md), [PCPREREQMATCONSUMOC](../PCPREREQMATCONSUMOC.md), [PCPREREQMATCONSUMOI](../PCPREREQMATCONSUMOI.md), [PCPRODUT](../PCPRODUT.md), [PCRECALCULOPROD](../PCRECALCULOPROD.md), [PCRECFUNC](../PCRECFUNC.md), [PCREQUISICAODEPOSITO](../PCREQUISICAODEPOSITO.md), [PCROTDESCONTINUADAS](../PCROTDESCONTINUADAS.md), [PCSALDOMOVCONTABEIS](../PCSALDOMOVCONTABEIS.md), [PCSALDOMOVGERENCIAIS](../PCSALDOMOVGERENCIAIS.md), [PCTRANSFDEP](../PCTRANSFDEP.md), [PCTRANSFDEPDEVOL](../PCTRANSFDEPDEVOL.md)

### Comentários do Código (Oracle)

```text
Type padrão para executar os recalculos e analise
Type para analise do estoque reservado
Type para analise das vendas assisitdas
```

### Assinaturas e Parâmetros

#### `F_ANALISAR_ESTOQUE`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | TABLE |
| 1 | PSCODFILIAL | IN | VARCHAR2 |
| 2 | PNCODPRODUTO | IN | NUMBER |

#### `F_ARMAZENARSALDOSESTOQUE_504_T`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |
| 1 | VSCODFILIAL | IN | VARCHAR2 |

#### `F_ARMAZENARSALDOSESTOQUE_TST`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |
| 1 | VSCODFILIAL | IN | VARCHAR2 |

#### `F_CONS_HIST`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | PSOPERACAO | IN | VARCHAR2 |

#### `F_CONS_PRODUTO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | PSOPERACAO | IN | VARCHAR2 |

#### `F_PRC_CORRIGIR_PCHISTEST`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |
| 1 | VSCODFILIAL | IN | VARCHAR2 |
| 2 | VSCODPROD | IN | NUMBER |
| 3 | VDDTINICIAL | IN | DATE |
| 4 | VDDTFINAL | IN | DATE |
| 5 | VSGERAR_LOG | IN | VARCHAR2 |
| 6 | VSUSA_FUNCAO_1070 | IN | VARCHAR2 |

#### `F_RECRIAR_PCHISTEST`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |
| 1 | VSCODFILIAL | IN | VARCHAR2 |
| 2 | VDDATA_BASE | IN | DATE |
| 3 | VDDTINICIAL | IN | DATE |
| 4 | VDDTFINAL | IN | DATE |
| 5 | VSVALIDA_DELETE | IN | VARCHAR2 |
| 6 | VSLIMPOU_PCRECALCULOPROD | OUT | VARCHAR2 |
| 7 | VSLIMPOU_PCHISTESTFILA | OUT | VARCHAR2 |

#### `F_RETIRA`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | TABLE |
| 1 | PNCODPROD | IN | NUMBER |
| 2 | PNNUMPED | IN | NUMBER |

#### `F_VALIDAR_PERIODO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | TABLE |
| 1 | PSCODFILIAL | IN | VARCHAR2 |
| 2 | PNCODPROD | IN | NUMBER |
| 3 | PDDATA | IN | DATE |

#### `F_VALIDA_DTPRIMERIAMOV_TESTE`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |
| 1 | VSCODFILIAL | IN | VARCHAR2 |

#### `PKG_ANALISAR_ESTOQUE`

*Sem parâmetros.*

#### `PRC_ARMAZENARSALDOSESTOQUE`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PSCODFILIAL | IN | VARCHAR2 |

#### `PRC_ARMAZENARSALDOSESTOQUE_504`

*Sem parâmetros.*

#### `PRC_CORRIGIR_HIST_LOTE`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_ENTRADA | IN/OUT | PL/SQL RECORD |

#### `PRC_CORRIGIR_PCHISTEST`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_ENTRADA | IN | PL/SQL RECORD |

#### `PRC_CRIAR_ANALISEDOESTOQUE`

*Sem parâmetros.*

#### `PRC_CRIAR_LOGRECEST`

*Sem parâmetros.*

#### `PRC_CRIAR_PRODNAORECALCULADO`

*Sem parâmetros.*

#### `PRC_EXECUTAR_LISTA`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_ENTRADA | IN | PL/SQL RECORD |

#### `PRC_INS_LISTA_DIAS`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PDDTINICIAL | IN | DATE |
| 2 | PDDTFINAL | IN | DATE |

#### `PRC_INS_LOG`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PTLOG | IN | PL/SQL RECORD |

#### `PRC_INS_PCHISTEST`

*Sem parâmetros.*

#### `PRC_LIMPAR_ANALISEDOESTOQUE`

*Sem parâmetros.*

#### `PRC_LIMPAR_PRODNAORECALCULADO`

*Sem parâmetros.*

#### `PRC_LIMPAR_SALDOS`

*Sem parâmetros.*

#### `PRC_MONITORAR_ESTOQUE`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PTENTRADA_MONITOR | IN/OUT | PL/SQL RECORD |

#### `PRC_MONITORAR_LOTE`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PTENTRADA_MONITOR | IN/OUT | PL/SQL RECORD |

#### `PRC_MON_RESERV`

*Sem parâmetros.*

#### `PRC_MOV_CONT`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PSCODFILIAL | IN | VARCHAR2 |
| 2 | PNCODPROD | IN | NUMBER |
| 3 | PDDTINICIAL | IN | DATE |
| 4 | PDDTFINAL | IN | DATE |
| 5 | PSTIPOCHAMADA | IN | VARCHAR2 |

#### `PRC_MOV_END`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PSCODFILIAL | IN | VARCHAR2 |
| 2 | PNCODPROD | IN | NUMBER |
| 3 | PDDTINICIAL | IN | DATE |
| 4 | PDDTFINAL | IN | DATE |

#### `PRC_MOV_END_LOTE`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PSCODFILIAL | IN | VARCHAR2 |
| 2 | PNCODPROD | IN | NUMBER |
| 3 | PSNUMLOTE | IN | VARCHAR2 |
| 4 | PDDTINICIAL | IN | DATE |
| 5 | PDDTFINAL | IN | DATE |

#### `PRC_MOV_GER`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PSCODFILIAL | IN | VARCHAR2 |
| 2 | PNCODPROD | IN | NUMBER |
| 3 | PDDTINICIAL | IN | DATE |
| 4 | PDDTFINAL | IN | DATE |

#### `PRC_MOV_LOTE`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PSCODFILIAL | IN | VARCHAR2 |
| 2 | PNCODPROD | IN | NUMBER |
| 3 | PSNUMLOTE | IN | VARCHAR2 |
| 4 | PDDTINICIAL | IN | DATE |
| 5 | PDDTFINAL | IN | DATE |

#### `PRC_RECALCULO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_ENTRADA | IN/OUT | PL/SQL RECORD |

#### `PRC_RECRIAR_PCHISTEST`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PSCODFILIAL | IN | VARCHAR2 |
| 2 | PDDATA_BASE | IN | DATE |
| 3 | PDDTINICIAL | IN | DATE |
| 4 | PDDTFINAL | IN | DATE |

#### `PRC_REC_LOTE`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_ENTRADA | IN/OUT | PL/SQL RECORD |

#### `PRC_REC_PAT_LIQ`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PNCODROTINA | IN | NUMBER |
| 2 | PNCODFUNC | IN | NUMBER |
| 3 | PSCODFILIAL | IN | VARCHAR2 |
| 4 | PDDATA | IN | DATE |

#### `PRC_REC_TRANSITO_TV13`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PSCODFILIAL | IN | VARCHAR2 |
| 2 | PNCODPROD | IN | NUMBER |
| 3 | PDDATAINI | IN | DATE |

#### `PRC_RESERVADO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PENTRADA | IN | PL/SQL RECORD |

#### `PRC_VALIDAR_ESTOQUE_GERAL`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PSCODFILIAL | IN | VARCHAR2 |
| 2 | PNCODPROD | IN | NUMBER |
| 3 | PDDATA | IN | DATE |
| 4 | PSTIPOCHAMADA | IN | VARCHAR2 |

---
*Documentação gerada automaticamente.*
