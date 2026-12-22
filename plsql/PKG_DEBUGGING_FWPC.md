# ⚙️ PACKAGE: PKG_DEBUGGING_FWPC

**Tabelas `PC*` referenciadas:** [PCFWLOGDEBUG](../tables/outros/PCFWLOGDEBUG.md)

### Assinaturas e Parâmetros

#### `ATIVARDEBUG`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PSERVICO | IN | VARCHAR2 |
| 2 | PVERSAO | IN | VARCHAR2 |
| 3 | PTRANSACAO | IN | NUMBER |

#### `ATIVARDEBUG_SE_PARAMETRO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PSERVICO | IN | VARCHAR2 |
| 2 | PVERSAO | IN | VARCHAR2 |
| 3 | PTRANSACAO | IN | NUMBER |

#### `DESATIVARDEBUG`

*Sem parâmetros.*

#### `LOG`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PMSG | IN | VARCHAR2 |
| 2 | PTIPO | IN | VARCHAR2 |

#### `LOG_ERRO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PMSG | IN | VARCHAR2 |

#### `LOG_MSG`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PMSG | IN | VARCHAR2 |

#### `LOG_RETORNO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PCODMENS | IN | NUMBER |
| 2 | PMSG | IN | VARCHAR2 |

#### `LOG_SQL`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PMSG | IN | CLOB |
| 2 | PTIPO | IN | VARCHAR2 |

#### `PKG_DEBUGGING_FWPC`

*Sem parâmetros.*

---
*Documentação gerada automaticamente.*
