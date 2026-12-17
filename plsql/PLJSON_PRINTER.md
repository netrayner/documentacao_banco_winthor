# ⚙️ PACKAGE: PLJSON_PRINTER

**Tabelas `PC*` referenciadas:** —

### Comentários do Código (Oracle)

```text
newline_char varchar2(2) := chr(10); -- Mac style
newline_char varchar2(2) := chr(13); -- Linux style
made public just for testing/profiling...
```

### Assinaturas e Parâmetros

#### `DBMS_OUTPUT_CLOB`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | MY_CLOB | IN | CLOB |
| 2 | DELIM | IN | VARCHAR2 |
| 3 | JSONP | IN | VARCHAR2 |

#### `ESCAPESTRING`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | STR | IN | VARCHAR2 |

#### `HTP_OUTPUT_CLOB`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | MY_CLOB | IN | CLOB |
| 2 | JSONP | IN | VARCHAR2 |

#### `PLJSON_PRINTER`

*Sem parâmetros.*

#### `PRETTY_PRINT`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | OBJ | IN | OBJECT |
| 2 | SPACES | IN | PL/SQL BOOLEAN |
| 3 | LINE_LENGTH | IN | NUMBER |
| 3 | BUF | IN/OUT | CLOB |
| 4 | LINE_LENGTH | IN | NUMBER |
| 5 | ERASE_CLOB | IN | PL/SQL BOOLEAN |

#### `PRETTY_PRINT_ANY`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | JSON_PART | IN | OBJECT |
| 2 | SPACES | IN | PL/SQL BOOLEAN |
| 3 | LINE_LENGTH | IN | NUMBER |
| 3 | BUF | IN/OUT | CLOB |
| 4 | LINE_LENGTH | IN | NUMBER |
| 5 | ERASE_CLOB | IN | PL/SQL BOOLEAN |

#### `PRETTY_PRINT_LIST`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | OBJ | IN | OBJECT |
| 2 | SPACES | IN | PL/SQL BOOLEAN |
| 3 | LINE_LENGTH | IN | NUMBER |
| 3 | BUF | IN/OUT | CLOB |
| 4 | LINE_LENGTH | IN | NUMBER |
| 5 | ERASE_CLOB | IN | PL/SQL BOOLEAN |

---
*Documentação gerada automaticamente.*
