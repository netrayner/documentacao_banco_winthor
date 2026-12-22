# ⚙️ PACKAGE: PKG_MONITOR_TRIBUTARIO_CONSULT

**Tabelas `PC*` referenciadas:** [PCPARAMFILIAL](../tables/outros/PCPARAMFILIAL.md)

### Assinaturas e Parâmetros

#### `GET_CREATE_LISTA_TABELA_MONIT`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |

#### `GET_CREATE_TABELA_CONTROLEPROC`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |

#### `GET_CREATE_TABELA_LOG`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |

#### `GET_CREATE_TABELA_TELEMETRIA`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |

#### `GET_INDICES_CONTROLEPROC`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |

#### `GET_INDICES_DEVAVULSA_ROT_111`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |

#### `GET_INDICES_DEVOLUCAO_ROT_111`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |

#### `GET_INDICES_MOV_ROTINA_111`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |

#### `GET_INDICES_MOV_UNIFICADA`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |

#### `GET_INDICES_NFENTSAID`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |

#### `GET_INDICES_NOTAS_CONTABIL`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |

#### `GET_INDICES_PCDEVAVULSO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |

#### `GET_INDICES_PCDEVFORNEC`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |

#### `GET_INDICES_PCESTCOM`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |

#### `GET_INDICES_PCMOV`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |

#### `GET_INDICES_PCNFBASEENT`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |

#### `GET_INDICES_PCNFBASESAID`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |

#### `GET_INDICES_PCNFENT`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |

#### `GET_INDICES_PCNFSAID`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |

#### `GET_INDICES_PROD_TRIB_VINC`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |

#### `GET_INDICES_TELEMETRIA`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |

#### `GET_VALORES_DEVAVULSA_ROT_111`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | CLOB |
| 1 | PDATA_INICIAL | IN | DATE |
| 2 | PDATA_FINAL | IN | DATE |

#### `GET_VALORES_DEVOLUCAO_ROT_111`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | CLOB |
| 1 | PDATA_INICIAL | IN | DATE |
| 2 | PDATA_FINAL | IN | DATE |

#### `GET_VALORES_MOV_ROTINA_111`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | CLOB |
| 1 | PDATA_INICIAL | IN | DATE |
| 2 | PDATA_FINAL | IN | DATE |

#### `GET_VALORES_MOV_UNIFICADA`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | PDATA_INICIAL | IN | DATE |
| 2 | PDATA_FINAL | IN | DATE |

#### `GET_VALORES_NFENTSAID`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | PDATA_INICIAL | IN | DATE |
| 2 | PDATA_FINAL | IN | DATE |

#### `GET_VALORES_NOTAS_CONTABIL`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | PDATA_INICIAL | IN | DATE |
| 2 | PDATA_FINAL | IN | DATE |

#### `GET_VALORES_PCDEVAVULSO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | PDATA_INICIAL | IN | DATE |
| 2 | PDATA_FINAL | IN | DATE |

#### `GET_VALORES_PCDEVFORNEC`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | PDATA_INICIAL | IN | DATE |
| 2 | PDATA_FINAL | IN | DATE |

#### `GET_VALORES_PCESTCOM`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | PDATA_INICIAL | IN | DATE |
| 2 | PDATA_FINAL | IN | DATE |

#### `GET_VALORES_PCMOV`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | PDATA_INICIAL | IN | DATE |
| 2 | PDATA_FINAL | IN | DATE |

#### `GET_VALORES_PCNFBASEENT`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | PDATA_INICIAL | IN | DATE |
| 2 | PDATA_FINAL | IN | DATE |

#### `GET_VALORES_PCNFBASESAID`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | PDATA_INICIAL | IN | DATE |
| 2 | PDATA_FINAL | IN | DATE |

#### `GET_VALORES_PCNFENT`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | PDATA_INICIAL | IN | DATE |
| 2 | PDATA_FINAL | IN | DATE |

#### `GET_VALORES_PCNFSAID`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | PDATA_INICIAL | IN | DATE |
| 2 | PDATA_FINAL | IN | DATE |

#### `GET_VALORES_PROD_TRIB_VINC`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |

#### `GET_VALORES_TABELA_MONITOR`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | PTABELA | IN | VARCHAR2 |

#### `PKG_MONITOR_TRIBUTARIO_CONSULT`

*Sem parâmetros.*

---
*Documentação gerada automaticamente.*
