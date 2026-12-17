# ⚙️ PACKAGE: PKG_FISCAL_JSON

**Tabelas `PC*` referenciadas:** —

### Assinaturas e Parâmetros

#### `ADD_JSON_PAIR`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_JSON | IN/OUT | CLOB |
| 2 | P_PRIMEIRO | IN/OUT | PL/SQL BOOLEAN |
| 3 | P_NOME | IN | VARCHAR2 |
| 4 | P_VALOR | IN | NUMBER |
| 4 | P_VALOR | IN | VARCHAR2 |
| 4 | P_VALOR | IN | DATE |

#### `ADD_JSON_PAIR_RAW`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_JSON | IN/OUT | CLOB |
| 2 | P_PRIMEIRO | IN/OUT | PL/SQL BOOLEAN |
| 3 | P_NOME | IN | VARCHAR2 |
| 4 | P_VALOR | IN | CLOB |

#### `ADD_JSON_PREFIX`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_JSON | IN/OUT | CLOB |
| 2 | P_PRIMEIRO | IN/OUT | PL/SQL BOOLEAN |
| 3 | P_NOME | IN | VARCHAR2 |

#### `APPEND_CLOB`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_DESTINO | IN/OUT | CLOB |
| 2 | P_TEXTO | IN | VARCHAR2 |

#### `JSON_ESCAPE`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | P_VALOR | IN | VARCHAR2 |

#### `JSON_FORMAT_NUMBER`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | P_VALOR | IN | NUMBER |

#### `JSON_OBTER_DATE`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | DATE |
| 1 | P_JSON | IN | CLOB |
| 2 | P_NOME | IN | VARCHAR2 |

#### `JSON_OBTER_NUMBER`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |
| 1 | P_JSON | IN | CLOB |
| 2 | P_NOME | IN | VARCHAR2 |

#### `JSON_OBTER_OBJETO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | CLOB |
| 1 | P_JSON | IN | CLOB |
| 2 | P_NOME | IN | VARCHAR2 |

#### `JSON_OBTER_STRING`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | P_JSON | IN | CLOB |
| 2 | P_NOME | IN | VARCHAR2 |

#### `PKG_FISCAL_JSON`

*Sem parâmetros.*

---
*Documentação gerada automaticamente.*
