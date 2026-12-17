# ⚙️ PACKAGE: PLJSON_EXT

**Tabelas `PC*` referenciadas:** —

### Comentários do Código (Oracle)

```text
<p>This package contains the path implementation and adds support for dates
and binary lob's. Dates are not a part of the JSON standard, so it's up to
you to specify how you would like to handle dates. The
current implementation specifies a date to be a string which follows the
format: <code>yyyy-mm-dd hh24:mi:ss</code>. If your needs differ from this,
then you must rewrite the functions in the implementation.</p>
@headercom
This package contains extra methods to lookup types and
JSON Path getters
JSON Path putters
Pretty print with JSON Path - obsolete in 0.9.4 - obj.path(v_path).(to_char,print,htp)
```

### Assinaturas e Parâmetros

#### `BASE64`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | OBJECT |
| 0 | (RETORNO) | OUT | BLOB |
| 1 | L | IN | OBJECT |
| 1 | BINARYDATA | IN | BLOB |

#### `DECODE`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | BLOB |
| 1 | V | IN | OBJECT |

#### `DECODEBASE64CLOB2BLOB`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | BLOB |
| 1 | P_CLOB | IN | CLOB |

#### `ENCODE`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | OBJECT |
| 1 | BINARYDATA | IN | BLOB |

#### `ENCODEBASE64BLOB2CLOB`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | CLOB |
| 1 | P_BLOB | IN | BLOB |

#### `GET_BOOL`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | PL/SQL BOOLEAN |
| 1 | OBJ | IN | OBJECT |
| 2 | PATH | IN | VARCHAR2 |
| 3 | BASE | IN | NUMBER |

#### `GET_DATE`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | DATE |
| 1 | OBJ | IN | OBJECT |
| 2 | PATH | IN | VARCHAR2 |
| 3 | BASE | IN | NUMBER |

#### `GET_DOUBLE`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | BINARY_DOUBLE |
| 1 | OBJ | IN | OBJECT |
| 2 | PATH | IN | VARCHAR2 |
| 3 | BASE | IN | NUMBER |

#### `GET_JSON`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | OBJECT |
| 1 | OBJ | IN | OBJECT |
| 2 | PATH | IN | VARCHAR2 |
| 3 | BASE | IN | NUMBER |

#### `GET_JSON_LIST`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | OBJECT |
| 1 | OBJ | IN | OBJECT |
| 2 | PATH | IN | VARCHAR2 |
| 3 | BASE | IN | NUMBER |

#### `GET_JSON_VALUE`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | OBJECT |
| 1 | OBJ | IN | OBJECT |
| 2 | V_PATH | IN | VARCHAR2 |
| 3 | BASE | IN | NUMBER |

#### `GET_NUMBER`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |
| 1 | OBJ | IN | OBJECT |
| 2 | PATH | IN | VARCHAR2 |
| 3 | BASE | IN | NUMBER |

#### `GET_STRING`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | OBJ | IN | OBJECT |
| 2 | PATH | IN | VARCHAR2 |
| 3 | BASE | IN | NUMBER |

#### `IS_DATE`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | PL/SQL BOOLEAN |
| 1 | V | IN | OBJECT |

#### `IS_INTEGER`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | PL/SQL BOOLEAN |
| 1 | V | IN | OBJECT |

#### `PARSEPATH`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | OBJECT |
| 1 | JSON_PATH | IN | VARCHAR2 |
| 2 | BASE | IN | NUMBER |

#### `PLJSON_EXT`

*Sem parâmetros.*

#### `PP`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | OBJ | IN | OBJECT |
| 2 | V_PATH | IN | VARCHAR2 |

#### `PP_HTP`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | OBJ | IN | OBJECT |
| 2 | V_PATH | IN | VARCHAR2 |

#### `PUT`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | OBJ | IN/OUT | OBJECT |
| 2 | PATH | IN | VARCHAR2 |
| 3 | ELEM | IN | DATE |
| 3 | ELEM | IN | PL/SQL BOOLEAN |
| 3 | ELEM | IN | NUMBER |
| 3 | ELEM | IN | OBJECT |
| 3 | ELEM | IN | BINARY_DOUBLE |
| 3 | ELEM | IN | VARCHAR2 |
| 4 | BASE | IN | NUMBER |

#### `REMOVE`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | OBJ | IN/OUT | OBJECT |
| 2 | PATH | IN | VARCHAR2 |
| 3 | BASE | IN | NUMBER |

#### `TO_DATE`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | DATE |
| 1 | V | IN | OBJECT |

#### `TO_DATE2`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | DATE |
| 1 | V | IN | OBJECT |

#### `TO_JSON_VALUE`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | OBJECT |
| 1 | D | IN | DATE |

---
*Documentação gerada automaticamente.*
