# ⚙️ PACKAGE: FORMULA

**Tabelas `PC*` referenciadas:** [PCFORMULA](../tables/outros/PCFORMULA.md), [PCFORMULATIPO](../tables/outros/PCFORMULATIPO.md), [PCVARIAVEL](../tables/outros/PCVARIAVEL.md)

### Comentários do Código (Oracle)

```text
G_SUBSTITUIR_FORMULA BOOLEAN DEFAULT TRUE;
```

### Assinaturas e Parâmetros

#### `ATRIBUIVALOR`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PRVARIAVEIS | IN | PL/SQL RECORD |
| 2 | PTBVARIAVEIS | IN/OUT | PL/SQL TABLE |

#### `ATRIBUIVALORFORMULA`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PRVARIAVEIS | IN | PL/SQL RECORD |
| 2 | PTBVARIAVEIS | IN/OUT | PL/SQL TABLE |

#### `BUSCAVALOR`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | PTBVARIAVEIS | IN | PL/SQL TABLE |
| 2 | PNOME | IN | VARCHAR2 |
| 3 | PNOMEFORMULA | OUT | VARCHAR2 |

#### `CALCULAR`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | PL/SQL TABLE |
| 1 | PFORMULA | IN | CLOB |
| 2 | PTBVARIAVEIS | IN | PL/SQL TABLE |

#### `CALCULARREVERSO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | PL/SQL TABLE |
| 1 | PFORMULA | IN | CLOB |
| 2 | PTBVARIAVEIS | IN | PL/SQL TABLE |
| 3 | PRESULTADOESPERADO | IN | NUMBER |
| 4 | PVALORMINIMO | IN | NUMBER |
| 5 | PVALORMAXIMO | IN | NUMBER |

#### `CALCULARSUBFORMULA`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | PFORMULA | IN | CLOB |
| 2 | PTBVARIAVEIS | IN | PL/SQL TABLE |

#### `FORMULA`

*Sem parâmetros.*

#### `SUBSTITUIFORMULAS`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | CLOB |
| 1 | PFORMULA | IN | CLOB |
| 2 | VTBFORMULASSUBSTITUIDAS | OUT | PL/SQL TABLE |

#### `SUBSTITUIVARIAVEISF`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | CLOB |
| 1 | PFORMULA | IN | CLOB |
| 2 | PVARIAVEIS | IN | PL/SQL TABLE |

#### `TABELAVARIAVEIS`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | TABLE |
| 1 | PCODFORMULA | IN | VARCHAR2 |

---
*Documentação gerada automaticamente.*
