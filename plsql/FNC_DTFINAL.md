# ⚙️ FUNCTION: FNC_DTFINAL

**Tabelas `PC*` referenciadas:** [PCDATAS](../tables/outros/PCDATAS.md), [PCDIASUTEIS](../tables/outros/PCDIASUTEIS.md)

### Comentários do Código (Oracle)

```text
---------------------  ------------------------------------
Declaracao de Variaveis
Verificar a existência de PCDATAS
Se tiver todas as datas do periodo
```

### Assinaturas e Parâmetros

#### `FNC_DTFINAL`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | DATE |
| 1 | PDTINICIAL | IN | DATE |
| 2 | PNUMDIAS | IN | NUMBER |
| 3 | PDESCONTADIASNUTEIS | IN | VARCHAR2 |
| 4 | PCODFILIAL | IN | VARCHAR2 |

---
*Documentação gerada automaticamente.*
