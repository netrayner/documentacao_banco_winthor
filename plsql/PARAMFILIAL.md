# ⚙️ PACKAGE: PARAMFILIAL

**Tabelas `PC*` referenciadas:** [PCMETAPARAMFILIAL](../tables/vendas/PCMETAPARAMFILIAL.md), [PCPARAMFILIAL](../tables/outros/PCPARAMFILIAL.md)

### Assinaturas e Parâmetros

#### `OBTERCOMOBOOLEAN`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | NOMEPARAM | IN | VARCHAR2 |
| 2 | CODFILIAL | IN | VARCHAR2 |
| 3 | VALORTRUE | IN | VARCHAR2 |
| 4 | VALORFALSE | IN | VARCHAR2 |

#### `OBTERCOMODATE`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | DATE |
| 1 | NOMEPARAM | IN | VARCHAR2 |
| 2 | CODFILIAL | IN | VARCHAR2 |

#### `OBTERCOMONUMBER`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |
| 1 | NOMEPARAM | IN | VARCHAR2 |
| 2 | CODFILIAL | IN | VARCHAR2 |

#### `OBTERCOMOVARCHAR2`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | NOMEPARAM | IN | VARCHAR2 |
| 2 | PCODFILIAL | IN | VARCHAR2 |

#### `PARAMETROEXISTE`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | PL/SQL BOOLEAN |
| 1 | NOMEPARAM | IN | VARCHAR2 |
| 2 | PCODFILIAL | IN | VARCHAR2 |

#### `PARAMFILIAL`

*Sem parâmetros.*

---
*Documentação gerada automaticamente.*
