# ⚙️ FUNCTION: F_CTBRETORNAGESTAOXCONTABIL

**Tabelas `PC*` referenciadas:** [PCLANCINTERMEDIARIA](../tables/financeiro/PCLANCINTERMEDIARIA.md), [PCREGRACONTABIL](../tables/financeiro/PCREGRACONTABIL.md)

### Comentários do Código (Oracle)

```text
TIPO TABELA_CONTABILXGESTAO := TABELA_CONTABILXGESTAO();
```

### Assinaturas e Parâmetros

#### `F_CTBRETORNAGESTAOXCONTABIL`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | TABLE |
| 1 | PTIPOMOVIMENTACAO | IN | VARCHAR2 |
| 2 | PDATAINI | IN | DATE |
| 3 | PDATAFIM | IN | DATE |
| 4 | PCODPLANOCONTA | IN | NUMBER |
| 5 | PCONTAFIXA | IN | VARCHAR2 |
| 6 | PCODFILIAL | IN | VARCHAR2 |

---
*Documentação gerada automaticamente.*
