# ⚙️ FUNCTION: F_GETSQL_VIEW_FATURAMENTO

**Tabelas `PC*` referenciadas:** —

### Comentários do Código (Oracle)

```text
"V%" is a table object refers to USER_VIEW to more details check :
@source https://ellebaek.wordpress.com/2010/12/06/converting-a-long-column-to-a-clob-on-the-fly/
This strategy solve the problem of long type corvetion to clob.
When size of characters string too much of 32k characters.
```

### Assinaturas e Parâmetros

#### `F_GETSQL_VIEW_FATURAMENTO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | CLOB |
| 1 | PDATAINI | IN | DATE |
| 2 | PDATAFIM | IN | DATE |
| 3 | PCODFILIAL | IN | VARCHAR2 |
| 4 | PCONDVENDA | IN | VARCHAR2 |
| 5 | PCODFISCAL | IN | VARCHAR2 |

---
*Documentação gerada automaticamente.*
