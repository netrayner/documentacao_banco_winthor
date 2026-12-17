# ⚙️ FUNCTION: F_LONG_TO_CLOB

**Tabelas `PC*` referenciadas:** —

### Comentários do Código (Oracle)

```text
Fetches LONG column value and converts it to a CLOB.
@param   dbms_sql_cursor
DBMS_SQL cursor parsed, prepared (given column "defined"
with DBMS_SQL.DEFINE_COLUMN_LONG) and executed.
@param   col_id  Column ID.
@return  LONG column value as a CLOB.
@Source  https://ellebaek.wordpress.com/2010/12/06/converting-a-long-column-to-a-clob-on-the-fly/
Create CLOB.
Piecewise fetching of the LONG column, appending to the CLOB.
```

### Assinaturas e Parâmetros

#### `F_LONG_TO_CLOB`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | CLOB |
| 1 | DBMS_SQL_CURSOR | IN | NUMBER |
| 2 | COL_ID | IN | NUMBER |

---
*Documentação gerada automaticamente.*
