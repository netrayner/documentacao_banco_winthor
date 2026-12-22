# ⚙️ PACKAGE: PKG_FINANCEIRO_SCRIPTS

**Tabelas `PC*` referenciadas:** [PCLANC](../tables/financeiro/PCLANC.md), [PCLANCBLOQ](../tables/financeiro/PCLANCBLOQ.md), [PCRATEIOCENTROCUSTO](../tables/fiscal/PCRATEIOCENTROCUSTO.md), [PCRATEIOCENTROCUSTOBLOQ](../tables/fiscal/PCRATEIOCENTROCUSTOBLOQ.md)

### Assinaturas e Parâmetros

#### `GET_CODROTINA`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |
| 1 | P_CODROTINA | IN | NUMBER |

#### `GET_PCLANC`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |

#### `GET_PCRATEIOCENTROCUSTO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |

#### `GET_PCRATEIOCENTROCUSTOBLOQ`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |

#### `PKG_FINANCEIRO_SCRIPTS`

*Sem parâmetros.*

#### `TEM_PCLANC`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | PL/SQL BOOLEAN |
| 1 | P_RECNUM | IN | NUMBER |

#### `TEM_PCLANCBLOQ`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | PL/SQL BOOLEAN |
| 1 | P_RECNUM | IN | NUMBER |

#### `TEM_PCRATEIOCENTROCUSTO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | PL/SQL BOOLEAN |
| 1 | P_RECNUM | IN | NUMBER |

#### `TEM_PCRATEIOCENTROCUSTOBLOQ`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | PL/SQL BOOLEAN |
| 1 | P_RECNUM | IN | NUMBER |

---
*Documentação gerada automaticamente.*
