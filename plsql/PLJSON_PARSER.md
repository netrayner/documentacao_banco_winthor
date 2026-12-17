# ⚙️ PACKAGE: PLJSON_PARSER

**Tabelas `PC*` referenciadas:** —

### Assinaturas e Parâmetros

#### `GET_VERSION`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |

#### `LEXER`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | PL/SQL TABLE |
| 1 | JSRC | IN/OUT | PL/SQL RECORD |

#### `NEXT_CHAR`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | INDX | IN | NUMBER |
| 2 | S | IN/OUT | PL/SQL RECORD |

#### `NEXT_CHAR2`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | INDX | IN | NUMBER |
| 2 | S | IN/OUT | PL/SQL RECORD |
| 3 | AMOUNT | IN | NUMBER |

#### `PARSEOBJ`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | OBJECT |
| 1 | TOKENS | IN | PL/SQL TABLE |
| 2 | INDX | IN/OUT | BINARY_INTEGER |

#### `PARSER`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | OBJECT |
| 1 | STR | IN | VARCHAR2 |
| 1 | STR | IN | CLOB |

#### `PARSE_ANY`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | OBJECT |
| 1 | STR | IN | VARCHAR2 |
| 1 | STR | IN | CLOB |

#### `PARSE_LIST`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | OBJECT |
| 1 | STR | IN | VARCHAR2 |
| 1 | STR | IN | CLOB |

#### `PLJSON_PARSER`

*Sem parâmetros.*

#### `PREPARECLOB`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | PL/SQL RECORD |
| 1 | BUF | IN | CLOB |

#### `PREPAREVARCHAR2`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | PL/SQL RECORD |
| 1 | BUF | IN | VARCHAR2 |

#### `PRINT_TOKEN`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | T | IN | PL/SQL RECORD |

#### `REMOVE_DUPLICATES`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | OBJ | IN/OUT | OBJECT |

---
*Documentação gerada automaticamente.*
