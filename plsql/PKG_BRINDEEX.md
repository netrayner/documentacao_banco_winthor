# ⚙️ PACKAGE: PKG_BRINDEEX

**Tabelas `PC*` referenciadas:** [PCBRINDEEX](../PCBRINDEEX.md), [PCBRINDEEXPREMIO](../PCBRINDEEXPREMIO.md), [PCBRINDEEXRESTRICOES](../PCBRINDEEXRESTRICOES.md), [PCBRINDEEXVALIDACOES](../PCBRINDEEXVALIDACOES.md), [PCBRINDEXPREMIOGENERICO](../PCBRINDEXPREMIOGENERICO.md), [PCCLIENT](../PCCLIENT.md), [PCEMBALAGEM](../PCEMBALAGEM.md), [PCEST](../PCEST.md), [PCFILIAL](../PCFILIAL.md), [PCGRUPOSCAMPANHAI](../PCGRUPOSCAMPANHAI.md), [PCMOV](../PCMOV.md), [PCPEDC](../PCPEDC.md), [PCPEDI](../PCPEDI.md), [PCPRACA](../PCPRACA.md), [PCPRODFILIAL](../PCPRODFILIAL.md), [PCPRODSIMIL](../PCPRODSIMIL.md), [PCPRODUT](../PCPRODUT.md), [PCUSUARI](../PCUSUARI.md)

### Assinaturas e Parâmetros

#### `CODPRODPREMIO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | TABLE |
| 1 | P_CODBREX | IN | NUMBER |
| 2 | P_GR | IN | NUMBER |
| 3 | PN_NUMPEDTV5 | IN | NUMBER |

#### `PKG_BRINDEEX`

*Sem parâmetros.*

#### `P_ATUALIZARQTBRINDE`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PCODCAMP | IN | NUMBER |
| 2 | PGRPREGRA | IN | NUMBER |
| 3 | PCODBRINDE | IN | NUMBER |
| 4 | PQTDE | IN | NUMBER |
| 5 | PRESULT | OUT | VARCHAR2 |

#### `P_GERARPREMIO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PDADOS | IN | TABLE |
| 2 | PFILIALESTOQUE | IN | VARCHAR2 |
| 3 | PN_NUMPEDTV5 | IN | NUMBER |
| 4 | PRESULT | OUT | TABLE |

#### `P_VALIDARPEDIDO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PN_CODCLI | IN | NUMBER |
| 2 | PS_ORIGEMPED | IN | VARCHAR2 |
| 3 | PS_CODFILIAL | IN | VARCHAR2 |
| 4 | PN_CODEMITENTE | IN | NUMBER |
| 5 | PN_CODUSUR | IN | NUMBER |
| 6 | PN_CODPLPAG | IN | NUMBER |
| 7 | PD_DATA | IN | DATE |
| 8 | PN_NUMREGIAO | IN | NUMBER |
| 9 | PN_CODPROD | IN | NUMBER |
| 10 | PN_NUMPED | IN | NUMBER |
| 11 | PN_NUMPEDTV5 | IN | NUMBER |
| 12 | APURACAO | OUT | TABLE |
| 13 | MSG | OUT | VARCHAR2 |
| 14 | CRITICAS | OUT | PL/SQL TABLE |

#### `REL_BRINDES`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | TABLE |
| 1 | PN_CODCLI | IN | NUMBER |
| 1 | PN_NUMPED | IN | NUMBER |
| 2 | PS_ORIGEMPED | IN | VARCHAR2 |
| 2 | PN_NUMPEDTV5 | IN | NUMBER |
| 3 | PS_CODFILIAL | IN | VARCHAR2 |
| 4 | PN_CODEMITENTE | IN | NUMBER |
| 5 | PN_CODUSUR | IN | NUMBER |
| 6 | PN_CODPLPAG | IN | NUMBER |
| 7 | PD_DATA | IN | DATE |
| 8 | PN_NUMREGIAO | IN | NUMBER |
| 9 | PN_CODPROD | IN | NUMBER |
| 10 | PN_NUMPED | IN | NUMBER |
| 11 | PN_NUMPEDTV5 | IN | NUMBER |

#### `REL_BRINDES_DEBUG`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PN_NUMPED | IN | NUMBER |
| 2 | PN_NUMPEDTV5 | IN | NUMBER |

#### `RESTRICOES_BRINDES`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | TABLE |
| 1 | PN_NUMPED | IN | NUMBER |
| 2 | PN_NUMPEDTV5 | IN | NUMBER |

#### `VALIDARTV5`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | PN_NUMPED | IN | NUMBER |
| 2 | PN_NUMPEDTV5 | IN | NUMBER |
| 3 | PCODBREX | IN | NUMBER |

---
*Documentação gerada automaticamente.*
