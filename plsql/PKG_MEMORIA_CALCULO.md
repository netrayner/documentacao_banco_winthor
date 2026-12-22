# ⚙️ PACKAGE: PKG_MEMORIA_CALCULO

**Tabelas `PC*` referenciadas:** [PCCENTRALMEMORIA](../tables/outros/PCCENTRALMEMORIA.md)

### Assinaturas e Parâmetros

#### `ADD_DETALHE_MEMORIA`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_CLOB | IN/OUT | CLOB |
| 2 | P_DESCRICAO | IN | VARCHAR2 |
| 3 | P_VALOR | IN | VARCHAR2 |

#### `ADD_LINHA_DETALHE`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_CLOB | IN/OUT | CLOB |
| 2 | P_TEXTO | IN | VARCHAR2 |

#### `ADD_TITULO_MEMORIA`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_CLOB | IN/OUT | CLOB |
| 2 | P_TEXTO | IN | VARCHAR2 |

#### `FINALIZAR`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_CLOB | IN/OUT | CLOB |

#### `FORMATAR_PERCENTUAL`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | P_VALOR | IN | NUMBER |

#### `FORMATAR_VALOR`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | P_VALOR | IN | NUMBER |

#### `GRAVAR_MEMORIA_CENTRAL`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_NUMTRANSITEM | IN | NUMBER |
| 2 | P_DETALHAMENTO | IN | CLOB |
| 3 | P_DETALHAMENTO_JSON | IN | CLOB |

#### `GRAVAR_MEMORIA_IMP_COFINS`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_NUMTRANSITEM | IN | NUMBER |
| 2 | P_DETALHAMENTO | IN | CLOB |

#### `GRAVAR_MEMORIA_IMP_DIFAL`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_NUMTRANSITEM | IN | NUMBER |
| 2 | P_DETALHAMENTO | IN | CLOB |

#### `GRAVAR_MEMORIA_IMP_FCP`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_NUMTRANSITEM | IN | NUMBER |
| 2 | P_DETALHAMENTO | IN | CLOB |

#### `GRAVAR_MEMORIA_IMP_ICMS`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_NUMTRANSITEM | IN | NUMBER |
| 2 | P_DETALHAMENTO | IN | CLOB |

#### `GRAVAR_MEMORIA_IMP_PIS`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_NUMTRANSITEM | IN | NUMBER |
| 2 | P_DETALHAMENTO | IN | CLOB |

#### `GRAVAR_MEMORIA_IMP_ST`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_NUMTRANSITEM | IN | NUMBER |
| 2 | P_DETALHAMENTO | IN | CLOB |

#### `INICIAR`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_CLOB | OUT | CLOB |

#### `PKG_MEMORIA_CALCULO`

*Sem parâmetros.*

---
*Documentação gerada automaticamente.*
