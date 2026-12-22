# ⚙️ PACKAGE: PKG_CONTINGENCIA_SVC

**Tabelas `PC*` referenciadas:** [PCCFO](../tables/outros/PCCFO.md), [PCDEVFORNEC](../tables/compras/PCDEVFORNEC.md), [PCDOCREFERENCIADO](../tables/outros/PCDOCREFERENCIADO.md), [PCESTCOM](../tables/compras/PCESTCOM.md), [PCFILIAL](../tables/core/PCFILIAL.md), [PCINUTILIZARNFE](../tables/fiscal/PCINUTILIZARNFE.md), [PCLOGFATURAMENTO](../tables/vendas/PCLOGFATURAMENTO.md), [PCMOV](../tables/vendas/PCMOV.md), [PCMOVCOMPLE](../tables/vendas/PCMOVCOMPLE.md), [PCNFCAN](../tables/fiscal/PCNFCAN.md), [PCNFENT](../tables/compras/PCNFENT.md), [PCNFSAID](../tables/vendas/PCNFSAID.md)

### Assinaturas e Parâmetros

#### `CANCELAR_NUMERACAONFE`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | PL/SQL BOOLEAN |
| 1 | P_CODFILIAL | IN | VARCHAR2 |
| 2 | P_DTEMISSAO | IN | DATE |
| 3 | P_NUMNOTA | IN | NUMBER |
| 4 | P_CODCLIFORNEC | IN | NUMBER |
| 5 | P_CHAVENFE | IN | VARCHAR2 |
| 6 | P_PROTOCOLOCANCELAMENTO | IN | VARCHAR2 |
| 7 | P_DTCANCEL | IN | DATE |
| 8 | P_TIPOMOV | IN | VARCHAR2 |
| 9 | P_MENSAGEM | OUT | VARCHAR2 |

#### `DUPLICARNFE`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | PL/SQL BOOLEAN |
| 1 | P_CODFILIAL | IN | VARCHAR2 |
| 2 | P_NUMNOTA | IN | NUMBER |
| 3 | P_SERIE | IN | VARCHAR2 |
| 4 | P_CHAVENFE | IN | VARCHAR2 |
| 5 | P_PROTOCOLONFE | IN | VARCHAR2 |
| 6 | P_SITUACAONFE | IN | NUMBER |
| 7 | P_TIPOMOV | IN | VARCHAR2 |
| 8 | P_MENSAGEM | OUT | VARCHAR2 |

#### `GERARCONTRAPARTIDA`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | PL/SQL BOOLEAN |
| 1 | P_NUMTRANSACAO | IN | NUMBER |
| 2 | P_TIPOMOV | IN | VARCHAR2 |
| 3 | P_MENSAGEM | OUT | VARCHAR2 |

#### `GERAR_LOG`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_MOVIMENTO | IN | VARCHAR2 |
| 2 | P_MENSAGEM | IN | VARCHAR2 |

#### `OBTER_CFOPINVERSO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |
| 1 | P_CODFISCAL | IN | NUMBER |

#### `PKG_CONTINGENCIA_SVC`

*Sem parâmetros.*

---
*Documentação gerada automaticamente.*
