# ⚙️ PACKAGE: FERRAMENTAS_DOCFISCAL

**Tabelas `PC*` referenciadas:** [PCDADOSXML](../tables/fiscal/PCDADOSXML.md), [PCESTADOTIMEZONE](../tables/fiscal/PCESTADOTIMEZONE.md), [PCFILIAL](../tables/core/PCFILIAL.md), [PCMOV](../tables/vendas/PCMOV.md), [PCMOVCOMPLE](../tables/vendas/PCMOVCOMPLE.md), [PCMOVCOMPLEPREFAT](../tables/outros/PCMOVCOMPLEPREFAT.md), [PCMOVPREFAT](../tables/outros/PCMOVPREFAT.md), [PCNFENT](../tables/compras/PCNFENT.md), [PCNFSAID](../tables/vendas/PCNFSAID.md), [PCNFSAIDPREFAT](../tables/outros/PCNFSAIDPREFAT.md), [PCROTDESCONTINUADAS](../tables/vendas/PCROTDESCONTINUADAS.md), [PCVIGENCIANTSEFAZ](../tables/outros/PCVIGENCIANTSEFAZ.md)

### Assinaturas e Parâmetros

#### `CCE_EM_VIGENCIA_DE_NT`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | P_IDENTIFICADORNT | IN | VARCHAR2 |
| 2 | P_AMBIENTE | IN | VARCHAR2 |
| 3 | P_UF_DOCUMENTO | IN | VARCHAR2 |
| 4 | P_DATADOCUMENTO | IN | DATE |

#### `CTE_DENEGADO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | P_SITUACAOCTE | IN | VARCHAR2 |

#### `CTE_EM_VIGENCIA_DE_NT`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | P_IDENTIFICADORNT | IN | VARCHAR2 |
| 2 | P_AMBIENTE | IN | VARCHAR2 |
| 3 | P_UF_DOCUMENTO | IN | VARCHAR2 |
| 4 | P_DATADOCUMENTO | IN | DATE |

#### `FERRAMENTAS_DOCFISCAL`

*Sem parâmetros.*

#### `FILIAL_EM_FECHAMENTO_DIARIO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | P_COD_FILIAL | IN | VARCHAR2 |

#### `GET_HORACERTA_TIMEZONE`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | DATE |
| 1 | P_UF | IN | VARCHAR2 |

#### `GRAVAR_DADOSXML`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | PDADOSXML | IN | PL/SQL RECORD |
| 2 | PMENSAGEMRETORNO | OUT | VARCHAR2 |

#### `GRAVAR_INFOXML`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | PINFOXML | IN | PL/SQL RECORD |
| 2 | PMENSAGEMRETORNO | OUT | VARCHAR2 |

#### `MDFE_EM_VIGENCIA_DE_NT`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | P_IDENTIFICADORNT | IN | VARCHAR2 |
| 2 | P_AMBIENTE | IN | VARCHAR2 |
| 3 | P_UF_DOCUMENTO | IN | VARCHAR2 |
| 4 | P_DATADOCUMENTO | IN | DATE |

#### `NFE_DENEGADA`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | P_SITUACAONFE | IN | VARCHAR2 |
| 2 | P_DATAEMISSAO | IN | DATE |
| 3 | P_AMBIENTE | IN | VARCHAR2 |
| 4 | P_UF | IN | VARCHAR2 |

#### `NFE_EM_VIGENCIA_DE_NT`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | P_IDENTIFICADORNT | IN | VARCHAR2 |
| 2 | P_AMBIENTE | IN | VARCHAR2 |
| 3 | P_UF_DOCUMENTO | IN | VARCHAR2 |
| 4 | P_DATADOCUMENTO | IN | DATE |

#### `NOTA_TECNICA_EM_VIGENCIA`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | P_TIPO_DOCUMENTO | IN | VARCHAR2 |
| 2 | P_IDENTIFICADORNT | IN | VARCHAR2 |
| 3 | P_AMBIENTE | IN | VARCHAR2 |
| 4 | P_UF_DOCUMENTO | IN | VARCHAR2 |
| 5 | P_DATA_INICIO_VIGENCIA | OUT | DATE |
| 6 | P_DATA_FIM_VIGENCIA | OUT | DATE |

#### `SINC_INFOXML_SAIDA_ENTRADA`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | PNUMTRANSVENDA | IN | NUMBER |
| 2 | PMENSAGEMRETORNO | OUT | VARCHAR2 |

---
*Documentação gerada automaticamente.*
