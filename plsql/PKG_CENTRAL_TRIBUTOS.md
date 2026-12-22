# ⚙️ PACKAGE: PKG_CENTRAL_TRIBUTOS

**Tabelas `PC*` referenciadas:** [PCCONTROLETRIBUT](../tables/fiscal/PCCONTROLETRIBUT.md), [PCMOV](../tables/vendas/PCMOV.md), [PCMOVPREFAT](../tables/outros/PCMOVPREFAT.md), [PCNFSAID](../tables/vendas/PCNFSAID.md), [PCNFSAIDPREFAT](../tables/outros/PCNFSAIDPREFAT.md)

### Assinaturas e Parâmetros

#### `CALCULAR_E_GRAVAR_CBSIBS`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | PL/SQL RECORD |
| 1 | P_PARAMETROS_CENTRAL_TRIBUTOS | IN | PL/SQL RECORD |

#### `CALCULAR_E_GRAVAR_IS`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | PL/SQL RECORD |
| 1 | P_PARAMETROS_CENTRAL_TRIBUTOS | IN | PL/SQL RECORD |

#### `CALCULAR_E_GRAVAR_TODOS_TRIB`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | PL/SQL RECORD |
| 1 | P_PARAMETROS_CENTRAL_TRIBUTOS | IN | PL/SQL RECORD |

#### `CALC_E_GRAVAR_TODOS_TRIB_TEST`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_CODIGO_FILIAL | IN | VARCHAR2 |
| 2 | P_NUMERO_NOTA | IN | NUMBER |
| 3 | P_NUMERO_TRANSACAO | IN | NUMBER |
| 4 | P_NUMERO_PEDIDO | IN | NUMBER |
| 5 | P_TIPOMOVIMENTO | IN | VARCHAR2 |
| 6 | P_DEVOLUCAO | IN | VARCHAR2 |
| 7 | P_PRE_FATURAMENTO | IN | VARCHAR2 |
| 8 | P_ESPECIE | IN | VARCHAR2 |
| 9 | P_NFCIAP | IN | VARCHAR2 |
| 10 | P_CODIGO_MENSAGEM_RETORNO | OUT | NUMBER |
| 11 | P_MENSAGEM_RETORNO | OUT | VARCHAR2 |

#### `CONSULTAR_E_GRAVAR_COD_BENEF`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_PARAMETROS | IN | PL/SQL RECORD |

#### `DESERIALIZAR_E_GRAVAR_TRIBUTOS`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | PL/SQL RECORD |
| 1 | P_PARAMETROS_DESERIALIZADOR | IN | PL/SQL RECORD |

#### `PKG_CENTRAL_TRIBUTOS`

*Sem parâmetros.*

#### `RETORNA_GRAVARLOG`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |

---
*Documentação gerada automaticamente.*
