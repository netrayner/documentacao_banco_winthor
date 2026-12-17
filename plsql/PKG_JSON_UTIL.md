# ⚙️ PACKAGE: PKG_JSON_UTIL

**Tabelas `PC*` referenciadas:** —

### Comentários do Código (Oracle)

```text
----------  -------------------------------------
GENERATE JSON FROM REF CURSOR
GENERATE JSON FROM SQL STATEMENT
```

### Assinaturas e Parâmetros

#### `PKG_JSON_UTIL`

*Sem parâmetros.*

#### `REF_CURSOR_TO_JSON`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | CLOB |
| 1 | P_REF_CURSOR | IN | REF CURSOR |
| 2 | P_MAX_ROWS | IN | NUMBER |
| 3 | P_SKIP_ROWS | IN | NUMBER |

#### `SQL_TO_JSON`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | CLOB |
| 1 | P_SQL | IN | VARCHAR2 |
| 2 | P_PARAM_NAMES | IN | TABLE |
| 3 | P_PARAM_VALUES | IN | TABLE |
| 4 | P_MAX_ROWS | IN | NUMBER |
| 5 | P_SKIP_ROWS | IN | NUMBER |

---
*Documentação gerada automaticamente.*
