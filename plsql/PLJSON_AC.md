# ⚙️ PACKAGE: PLJSON_AC

**Tabelas `PC*` referenciadas:** —

### Comentários do Código (Oracle)

```text
json type methods
E.I.Sarmas (github.com/dsnz)   2016-12-01   support for binary_double numbers
json_list type methods
```

### Assinaturas e Parâmetros

#### `ARRAY_APPEND`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_SELF | IN/OUT | OBJECT |
| 2 | ELEM | IN | PL/SQL BOOLEAN |
| 2 | ELEM | IN | NUMBER |
| 2 | ELEM | IN | OBJECT |
| 2 | ELEM | IN | BINARY_DOUBLE |
| 2 | ELEM | IN | VARCHAR2 |
| 3 | POSITION | IN | BINARY_INTEGER |

#### `ARRAY_COUNT`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |
| 1 | P_SELF | IN | OBJECT |

#### `ARRAY_GET`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | OBJECT |
| 1 | P_SELF | IN | OBJECT |
| 2 | POSITION | IN | BINARY_INTEGER |

#### `ARRAY_HEAD`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | OBJECT |
| 1 | P_SELF | IN | OBJECT |

#### `ARRAY_HTP`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_SELF | IN | OBJECT |
| 2 | SPACES | IN | PL/SQL BOOLEAN |
| 3 | CHARS_PER_LINE | IN | NUMBER |
| 4 | JSONP | IN | VARCHAR2 |

#### `ARRAY_LAST`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | OBJECT |
| 1 | P_SELF | IN | OBJECT |

#### `ARRAY_PATH`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | OBJECT |
| 1 | P_SELF | IN | OBJECT |
| 2 | JSON_PATH | IN | VARCHAR2 |
| 3 | BASE | IN | NUMBER |

#### `ARRAY_PATH_PUT`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_SELF | IN/OUT | OBJECT |
| 2 | JSON_PATH | IN | VARCHAR2 |
| 3 | ELEM | IN | PL/SQL BOOLEAN |
| 3 | ELEM | IN | NUMBER |
| 3 | ELEM | IN | OBJECT |
| 3 | ELEM | IN | BINARY_DOUBLE |
| 3 | ELEM | IN | VARCHAR2 |
| 4 | BASE | IN | NUMBER |

#### `ARRAY_PATH_REMOVE`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_SELF | IN/OUT | OBJECT |
| 2 | JSON_PATH | IN | VARCHAR2 |
| 3 | BASE | IN | NUMBER |

#### `ARRAY_PRINT`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_SELF | IN | OBJECT |
| 2 | SPACES | IN | PL/SQL BOOLEAN |
| 3 | CHARS_PER_LINE | IN | NUMBER |
| 4 | JSONP | IN | VARCHAR2 |

#### `ARRAY_REMOVE`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_SELF | IN/OUT | OBJECT |
| 2 | POSITION | IN | BINARY_INTEGER |

#### `ARRAY_REMOVE_FIRST`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_SELF | IN/OUT | OBJECT |

#### `ARRAY_REMOVE_LAST`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_SELF | IN/OUT | OBJECT |

#### `ARRAY_REPLACE`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_SELF | IN/OUT | OBJECT |
| 2 | POSITION | IN | BINARY_INTEGER |
| 3 | ELEM | IN | PL/SQL BOOLEAN |
| 3 | ELEM | IN | NUMBER |
| 3 | ELEM | IN | OBJECT |
| 3 | ELEM | IN | BINARY_DOUBLE |
| 3 | ELEM | IN | VARCHAR2 |

#### `ARRAY_TAIL`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | OBJECT |
| 1 | P_SELF | IN | OBJECT |

#### `ARRAY_TO_CHAR`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | P_SELF | IN | OBJECT |
| 2 | SPACES | IN | PL/SQL BOOLEAN |
| 3 | CHARS_PER_LINE | IN | NUMBER |

#### `ARRAY_TO_CLOB`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_SELF | IN | OBJECT |
| 2 | BUF | IN/OUT | CLOB |
| 3 | SPACES | IN | PL/SQL BOOLEAN |
| 4 | CHARS_PER_LINE | IN | NUMBER |
| 5 | ERASE_CLOB | IN | PL/SQL BOOLEAN |

#### `ARRAY_TO_JSON_VALUE`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | OBJECT |
| 1 | P_SELF | IN | OBJECT |

#### `JV_GET_BOOL`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | PL/SQL BOOLEAN |
| 1 | P_SELF | IN | OBJECT |

#### `JV_GET_DOUBLE`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | BINARY_DOUBLE |
| 1 | P_SELF | IN | OBJECT |

#### `JV_GET_NULL`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | P_SELF | IN | OBJECT |

#### `JV_GET_NUMBER`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |
| 1 | P_SELF | IN | OBJECT |

#### `JV_GET_STRING`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | P_SELF | IN | OBJECT |
| 2 | MAX_BYTE_SIZE | IN | NUMBER |
| 2 | BUF | IN/OUT | CLOB |
| 3 | MAX_CHAR_SIZE | IN | NUMBER |

#### `JV_GET_TYPE`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | P_SELF | IN | OBJECT |

#### `JV_HTP`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_SELF | IN | OBJECT |
| 2 | SPACES | IN | PL/SQL BOOLEAN |
| 3 | CHARS_PER_LINE | IN | NUMBER |
| 4 | JSONP | IN | VARCHAR2 |

#### `JV_IS_ARRAY`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | PL/SQL BOOLEAN |
| 1 | P_SELF | IN | OBJECT |

#### `JV_IS_BOOL`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | PL/SQL BOOLEAN |
| 1 | P_SELF | IN | OBJECT |

#### `JV_IS_NULL`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | PL/SQL BOOLEAN |
| 1 | P_SELF | IN | OBJECT |

#### `JV_IS_NUMBER`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | PL/SQL BOOLEAN |
| 1 | P_SELF | IN | OBJECT |

#### `JV_IS_OBJECT`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | PL/SQL BOOLEAN |
| 1 | P_SELF | IN | OBJECT |

#### `JV_IS_STRING`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | PL/SQL BOOLEAN |
| 1 | P_SELF | IN | OBJECT |

#### `JV_PRINT`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_SELF | IN | OBJECT |
| 2 | SPACES | IN | PL/SQL BOOLEAN |
| 3 | CHARS_PER_LINE | IN | NUMBER |
| 4 | JSONP | IN | VARCHAR2 |

#### `JV_TO_CHAR`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | P_SELF | IN | OBJECT |
| 2 | SPACES | IN | PL/SQL BOOLEAN |
| 3 | CHARS_PER_LINE | IN | NUMBER |

#### `JV_TO_CLOB`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_SELF | IN | OBJECT |
| 2 | BUF | IN/OUT | CLOB |
| 3 | SPACES | IN | PL/SQL BOOLEAN |
| 4 | CHARS_PER_LINE | IN | NUMBER |
| 5 | ERASE_CLOB | IN | PL/SQL BOOLEAN |

#### `JV_VALUE_OF`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | P_SELF | IN | OBJECT |
| 2 | MAX_BYTE_SIZE | IN | NUMBER |
| 3 | MAX_CHAR_SIZE | IN | NUMBER |

#### `OBJECT_CHECK_DUPLICATE`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_SELF | IN/OUT | OBJECT |
| 2 | V_SET | IN | PL/SQL BOOLEAN |

#### `OBJECT_COUNT`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |
| 1 | P_SELF | IN | OBJECT |

#### `OBJECT_EXIST`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | PL/SQL BOOLEAN |
| 1 | P_SELF | IN | OBJECT |
| 2 | PAIR_NAME | IN | VARCHAR2 |

#### `OBJECT_GET`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | OBJECT |
| 1 | P_SELF | IN | OBJECT |
| 2 | POSITION | IN | BINARY_INTEGER |
| 2 | PAIR_NAME | IN | VARCHAR2 |

#### `OBJECT_GET_KEYS`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | OBJECT |
| 1 | P_SELF | IN | OBJECT |

#### `OBJECT_GET_VALUES`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | OBJECT |
| 1 | P_SELF | IN | OBJECT |

#### `OBJECT_HTP`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_SELF | IN | OBJECT |
| 2 | SPACES | IN | PL/SQL BOOLEAN |
| 3 | CHARS_PER_LINE | IN | NUMBER |
| 4 | JSONP | IN | VARCHAR2 |

#### `OBJECT_INDEX_OF`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |
| 1 | P_SELF | IN | OBJECT |
| 2 | PAIR_NAME | IN | VARCHAR2 |

#### `OBJECT_PATH`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | OBJECT |
| 1 | P_SELF | IN | OBJECT |
| 2 | JSON_PATH | IN | VARCHAR2 |
| 3 | BASE | IN | NUMBER |

#### `OBJECT_PATH_PUT`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_SELF | IN/OUT | OBJECT |
| 2 | JSON_PATH | IN | VARCHAR2 |
| 3 | ELEM | IN | PL/SQL BOOLEAN |
| 3 | ELEM | IN | NUMBER |
| 3 | ELEM | IN | OBJECT |
| 3 | ELEM | IN | BINARY_DOUBLE |
| 3 | ELEM | IN | VARCHAR2 |
| 4 | BASE | IN | NUMBER |

#### `OBJECT_PATH_REMOVE`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_SELF | IN/OUT | OBJECT |
| 2 | JSON_PATH | IN | VARCHAR2 |
| 3 | BASE | IN | NUMBER |

#### `OBJECT_PRINT`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_SELF | IN | OBJECT |
| 2 | SPACES | IN | PL/SQL BOOLEAN |
| 3 | CHARS_PER_LINE | IN | NUMBER |
| 4 | JSONP | IN | VARCHAR2 |

#### `OBJECT_PUT`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_SELF | IN/OUT | OBJECT |
| 2 | PAIR_NAME | IN | VARCHAR2 |
| 3 | PAIR_VALUE | IN | PL/SQL BOOLEAN |
| 3 | PAIR_VALUE | IN | NUMBER |
| 3 | PAIR_VALUE | IN | OBJECT |
| 3 | PAIR_VALUE | IN | BINARY_DOUBLE |
| 3 | PAIR_VALUE | IN | VARCHAR2 |
| 4 | POSITION | IN | BINARY_INTEGER |

#### `OBJECT_REMOVE`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_SELF | IN/OUT | OBJECT |
| 2 | PAIR_NAME | IN | VARCHAR2 |

#### `OBJECT_REMOVE_DUPLICATES`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_SELF | IN/OUT | OBJECT |

#### `OBJECT_TO_CHAR`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | P_SELF | IN | OBJECT |
| 2 | SPACES | IN | PL/SQL BOOLEAN |
| 3 | CHARS_PER_LINE | IN | NUMBER |

#### `OBJECT_TO_CLOB`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_SELF | IN | OBJECT |
| 2 | BUF | IN/OUT | CLOB |
| 3 | SPACES | IN | PL/SQL BOOLEAN |
| 4 | CHARS_PER_LINE | IN | NUMBER |
| 5 | ERASE_CLOB | IN | PL/SQL BOOLEAN |

#### `OBJECT_TO_JSON_VALUE`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | OBJECT |
| 1 | P_SELF | IN | OBJECT |

#### `PLJSON_AC`

*Sem parâmetros.*

---
*Documentação gerada automaticamente.*
