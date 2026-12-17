# ⚙️ PACKAGE: PKG_CONTINGENCIA_SVC

**Tabelas `PC*` referenciadas:** [PCCFO](../PCCFO.md), [PCDEVFORNEC](../PCDEVFORNEC.md), [PCDOCREFERENCIADO](../PCDOCREFERENCIADO.md), [PCESTCOM](../PCESTCOM.md), [PCFILIAL](../PCFILIAL.md), [PCINUTILIZARNFE](../PCINUTILIZARNFE.md), [PCLOGFATURAMENTO](../PCLOGFATURAMENTO.md), [PCMOV](../PCMOV.md), [PCMOVCOMPLE](../PCMOVCOMPLE.md), [PCNFCAN](../PCNFCAN.md), [PCNFENT](../PCNFENT.md), [PCNFSAID](../PCNFSAID.md)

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
