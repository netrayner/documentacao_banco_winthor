# ⚙️ PACKAGE: PKG_PROCESSOS_FISCAIS

**Tabelas `PC*` referenciadas:** [PCFILIAL](../PCFILIAL.md), [PCMOV](../PCMOV.md), [PCMOVCOMPLE](../PCMOVCOMPLE.md), [PCNFENT](../PCNFENT.md), [PCNFSAID](../PCNFSAID.md), [PCNFSAIDPREFAT](../PCNFSAIDPREFAT.md), [PCPRODUT](../PCPRODUT.md), [PCTRIBUT](../PCTRIBUT.md)

### Assinaturas e Parâmetros

#### `PKG_PROCESSOS_FISCAIS`

*Sem parâmetros.*

#### `PROCESSAR_CT_SAIDA`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | P_NUMTRANSACAO | IN | NUMBER |

#### `PROCESSAR_NF_ENTRADA`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | P_NUMTRANSACAO | IN | NUMBER |
| 2 | P_CODCONT | IN | NUMBER |

#### `PROCESSAR_NF_SAIDA`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | P_NUMTRANSACAO | IN | NUMBER |
| 2 | P_PREFAT | IN | VARCHAR2 |

#### `VALIDAR_CADASTRO_PRODUTO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | P_CODPROD | IN | NUMBER |

#### `VALIDAR_CADASTRO_TRIBUT_VENDA`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | P_CODST | IN | NUMBER |

#### `VALIDAR_ICMS`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | V_ICMS | IN | PL/SQL RECORD |

#### `VALIDAR_NOTA_ENTRADA`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | P_NUMTRANSACAO | IN | NUMBER |
| 2 | P_CODCONT | IN | NUMBER |

#### `VALIDAR_NOTA_SAIDA`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | P_NUMTRANSACAO | IN | NUMBER |
| 2 | P_PREFAT | IN | VARCHAR2 |

---
*Documentação gerada automaticamente.*
