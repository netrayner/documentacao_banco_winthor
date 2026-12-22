# ⚙️ PACKAGE: PKG_MONITOR_TRIBUTARIO

**Tabelas `PC*` referenciadas:** [PCPARAMFILIAL](../tables/outros/PCPARAMFILIAL.md), [PCVERSAOBD](../tables/outros/PCVERSAOBD.md)

### Assinaturas e Parâmetros

#### `AMBIENTE_ESTA_PREPARADO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |

#### `CRIARTABELA_DEVAVULSA_ROT_111`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PDATA_INICIAL | IN | DATE |
| 2 | PDATA_FINAL | IN | DATE |
| 3 | PAMBIENTEPREPARADO | IN | PL/SQL BOOLEAN |

#### `CRIARTABELA_DEVOLUCAO_ROT_111`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PDATA_INICIAL | IN | DATE |
| 2 | PDATA_FINAL | IN | DATE |
| 3 | PAMBIENTEPREPARADO | IN | PL/SQL BOOLEAN |

#### `CRIARTABELA_MOV_ROTINA_111`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PDATA_INICIAL | IN | DATE |
| 2 | PDATA_FINAL | IN | DATE |
| 3 | PAMBIENTEPREPARADO | IN | PL/SQL BOOLEAN |

#### `CRIARTABELA_MOV_UNIFICADA`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PDATA_INICIAL | IN | DATE |
| 2 | PDATA_FINAL | IN | DATE |
| 3 | PAMBIENTEPREPARADO | IN | PL/SQL BOOLEAN |

#### `CRIARTABELA_NFENTSAID`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PDATA_INICIAL | IN | DATE |
| 2 | PDATA_FINAL | IN | DATE |
| 3 | PAMBIENTEPREPARADO | IN | PL/SQL BOOLEAN |

#### `CRIARTABELA_PCDEVAVULSO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PDATA_INICIAL | IN | DATE |
| 2 | PDATA_FINAL | IN | DATE |
| 3 | PAMBIENTEPREPARADO | IN | PL/SQL BOOLEAN |

#### `CRIARTABELA_PCDEVFORNEC`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PDATA_INICIAL | IN | DATE |
| 2 | PDATA_FINAL | IN | DATE |
| 3 | PAMBIENTEPREPARADO | IN | PL/SQL BOOLEAN |

#### `CRIARTABELA_PCESTCOM`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PDATA_INICIAL | IN | DATE |
| 2 | PDATA_FINAL | IN | DATE |
| 3 | PAMBIENTEPREPARADO | IN | PL/SQL BOOLEAN |

#### `CRIARTABELA_PCLANCINTER`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PDATA_INICIAL | IN | DATE |
| 2 | PDATA_FINAL | IN | DATE |
| 3 | PAMBIENTEPREPARADO | IN | PL/SQL BOOLEAN |

#### `CRIARTABELA_PCMOV`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PDATA_INICIAL | IN | DATE |
| 2 | PDATA_FINAL | IN | DATE |
| 3 | PAMBIENTEPREPARADO | IN | PL/SQL BOOLEAN |

#### `CRIARTABELA_PCNFBASEENT`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PDATA_INICIAL | IN | DATE |
| 2 | PDATA_FINAL | IN | DATE |
| 3 | PAMBIENTEPREPARADO | IN | PL/SQL BOOLEAN |

#### `CRIARTABELA_PCNFBASEENT_TUNIT`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PDATA_INICIAL | IN | DATE |
| 2 | PDATA_FINAL | IN | DATE |
| 3 | PAMBIENTEPREPARADO_TUNIT | IN | VARCHAR2 |

#### `CRIARTABELA_PCNFBASESAID`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PDATA_INICIAL | IN | DATE |
| 2 | PDATA_FINAL | IN | DATE |
| 3 | PAMBIENTEPREPARADO | IN | PL/SQL BOOLEAN |

#### `CRIARTABELA_PCNFENT`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PDATA_INICIAL | IN | DATE |
| 2 | PDATA_FINAL | IN | DATE |
| 3 | PAMBIENTEPREPARADO | IN | PL/SQL BOOLEAN |

#### `CRIARTABELA_PCNFSAID`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PDATA_INICIAL | IN | DATE |
| 2 | PDATA_FINAL | IN | DATE |
| 3 | PAMBIENTEPREPARADO | IN | PL/SQL BOOLEAN |

#### `CRIARTABELA_PCPRODTRIBVINC`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PDATA_INICIAL | IN | DATE |
| 2 | PDATA_FINAL | IN | DATE |
| 3 | PAMBIENTEPREPARADO | IN | PL/SQL BOOLEAN |

#### `CRIAR_ESTRUTURA_CONTROLEPROC`

*Sem parâmetros.*

#### `CRIAR_MONITOR_TRIBUTARIO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PDATAINICIAL | IN | DATE |
| 2 | PDATAFINAL | IN | DATE |

#### `DADOS_ESTAO_DESATUALIZADOS`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | PL/SQL BOOLEAN |

#### `EXISTE_TABELA_MONITOR`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | PTABELA | IN | VARCHAR2 |
| 2 | PDATA | IN | DATE |

#### `FINALIZAR_CARGA_MONITOR_TRIBUT`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PATUALIZADADOS | IN | VARCHAR2 |

#### `PKG_MONITOR_TRIBUTARIO`

*Sem parâmetros.*

#### `PREPARA_AMBIENTE_MONITOR_TRIB`

*Sem parâmetros.*

#### `TEM_DATA_ULTIMA_EXECUCAO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |

---
*Documentação gerada automaticamente.*
