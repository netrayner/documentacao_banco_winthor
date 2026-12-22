# ⚙️ PACKAGE: PKG_VALIDA_CUSTO

**Tabelas `PC*` referenciadas:** [PCCOMPOSICAO](../tables/outros/PCCOMPOSICAO.md), [PCCONSUM](../tables/outros/PCCONSUM.md), [PCEST](../tables/estoque-wms/PCEST.md), [PCESTCOM](../tables/compras/PCESTCOM.md), [PCHISTEST](../tables/estoque-wms/PCHISTEST.md), [PCMOV](../tables/vendas/PCMOV.md), [PCMOVCOMPLE](../tables/vendas/PCMOVCOMPLE.md), [PCNFCUSTO_JSON](../tables/fiscal/PCNFCUSTO_JSON.md), [PCNFENT](../tables/compras/PCNFENT.md), [PCNFSAID](../tables/vendas/PCNFSAID.md), [PCPRODUT](../tables/core/PCPRODUT.md), [PCTRANSFVIRT](../tables/vendas/PCTRANSFVIRT.md)

### Assinaturas e Parâmetros

#### `BUSCA_COMPOSICAO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |
| 1 | VNCODPROD | IN | NUMBER |

#### `BUSCA_CUSTO_ANT`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | PL/SQL RECORD |
| 1 | P_EXECUCAO | IN | PL/SQL RECORD |

#### `BUSCA_CUSTO_DEV`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | PL/SQL RECORD |
| 1 | P_EXECUCAO | IN | PL/SQL RECORD |

#### `BUSCA_CUSTO_ENTRADA`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | PL/SQL RECORD |
| 1 | P_EXECUCAO | IN | PL/SQL RECORD |

#### `BUSCA_CUSTO_HISTEST`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | PL/SQL RECORD |
| 1 | P_EXECUCAO | IN | PL/SQL RECORD |

#### `BUSCA_CUSTO_VENDA`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | PL/SQL RECORD |
| 1 | P_EXECUCAO | IN | PL/SQL RECORD |

#### `PKG_VALIDA_CUSTO`

*Sem parâmetros.*

#### `VERSAO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |

---
*Documentação gerada automaticamente.*
