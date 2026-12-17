# ⚙️ FUNCTION: F_USER_VIEWS_PTF

**Tabelas `PC*` referenciadas:** —

### Comentários do Código (Oracle)

```text
Gets collection of user views representing rows in USER_VIEWS. Resolved
through a dynamic SQL query against USER_VIEWS and the TEXT column is
converted from a LONG to a CLOB.
@param   view_name_like
LIKE expression used in a WHERE clause predicate against
USER_VIEWS.VIEW_NAME. Default '%', ie all.
@return  Collection that can be used in a FROM clause with a TABLE() cast.
@source  https://ellebaek.wordpress.com/2010/12/06/converting-a-long-column-to-a-clob-on-the-fly/
Create cursor, parse and bind.
Define columns through dummy object type instance.
Execute.
Fetch all rows, pipe each back.
```

### Assinaturas e Parâmetros

#### `F_USER_VIEWS_PTF`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | TABLE |
| 1 | VIEW_NAME_LIKE | IN | VARCHAR2 |

---
*Documentação gerada automaticamente.*
