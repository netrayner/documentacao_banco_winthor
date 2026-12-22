# ⚙️ PACKAGE: PKG_LIMITECREDITO

**Tabelas `PC*` referenciadas:** [PCCLIENT](../tables/core/PCCLIENT.md), [PCCOB](../tables/core/PCCOB.md), [PCEMPR](../tables/core/PCEMPR.md), [PCLIMCRED](../tables/financeiro/PCLIMCRED.md), [PCPEDC](../tables/vendas/PCPEDC.md), [PCPLPAG](../tables/core/PCPLPAG.md), [PCPREST](../tables/financeiro/PCPREST.md), [PCSUPPLICLIENTE](../tables/vendas/PCSUPPLICLIENTE.md)

### Assinaturas e Parâmetros

#### `PKG_LIMITECREDITO`

*Sem parâmetros.*

#### `RETORNA_CONTAS_RECEBER_ABERTO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |
| 1 | CODIGOCLIENTE | IN | NUMBER |

#### `RETORNA_DIFERENCA_TIT_TERCEIRO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |
| 1 | CODIGOCLIENTE | IN | NUMBER |

#### `RETORNA_LIMITE_CREDITO_CLIENTE`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |
| 1 | CODIGOCLIENTE | IN | NUMBER |

#### `RETORNA_LIMITE_CREDITO_EXTRA`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |
| 1 | CODIGOCLIENTE | IN | NUMBER |
| 2 | CODIGOEMITENTE | IN | NUMBER |

#### `RETORNA_LIMITE_CREDITO_SAZONAL`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |
| 1 | CODIGOCLIENTE | IN | NUMBER |
| 2 | CODIGORCA | IN | NUMBER |

#### `RETORNA_LIMITE_CRED_DISPONIVEL`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |
| 1 | CODIGOCLIENTE | IN | NUMBER |
| 2 | UTILIZALIMITEEXTRA | IN | PL/SQL BOOLEAN |
| 3 | UTILIZALIMITEPARCEIROS | IN | PL/SQL BOOLEAN |
| 4 | NUMEROPEDIDOATUAL | IN | NUMBER |
| 5 | CODIGORCA | IN | NUMBER |
| 6 | CODIGOEMITENTE | IN | NUMBER |

#### `RETORNA_PEDIDOS_FATURAR`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |
| 1 | CODIGOCLIENTE | IN | NUMBER |
| 2 | NUMEROPEDIDOATUAL | IN | NUMBER |

#### `RETORNA_PERC_EXC_LIMITE_EXTRA`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |
| 1 | CODIGOEMITENTE | IN | NUMBER |

#### `RETORNA_TOTAL_CHEQUE`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |
| 1 | CODIGOCLIENTE | IN | NUMBER |

---
*Documentação gerada automaticamente.*
