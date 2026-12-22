# ⚙️ PACKAGE: PKG_RECEBIMENTOANTECIPADO

**Tabelas `PC*` referenciadas:** [PCCOB](../tables/core/PCCOB.md), [PCCONSUM](../tables/outros/PCCONSUM.md), [PCCONTROI](../tables/outros/PCCONTROI.md), [PCCRECLI](../tables/outros/PCCRECLI.md), [PCMOVCR](../tables/financeiro/PCMOVCR.md), [PCORCAVENDAC](../tables/vendas/PCORCAVENDAC.md), [PCPEDC](../tables/vendas/PCPEDC.md), [PCPRESTANTECIPADA](../tables/fiscal/PCPRESTANTECIPADA.md), [PCROTINAI](../tables/outros/PCROTINAI.md)

### Comentários do Código (Oracle)

```text
DADOS PCPRESTANTECIPADA ------------------------------
```

### Assinaturas e Parâmetros

#### `ATUALIZAR_STATUS`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PMENSAGEM | OUT | VARCHAR2 |
| 2 | PNUMTRANSPAGADIANTADO | IN | NUMBER |
| 3 | PMATRICULA | IN | NUMBER |

#### `CONSULTA_PAGANTECIPADO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | TABLE |
| 1 | PCODFILIAL | IN | VARCHAR2 |
| 2 | PCODCLI | IN | NUMBER |
| 3 | PNUMPED | IN | NUMBER |

#### `CONSULTA_STATUS`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | TABLE |
| 1 | PCODFILIAL | IN | VARCHAR2 |
| 2 | PCODCLI | IN | NUMBER |
| 3 | PNUMPED | IN | NUMBER |

#### `CRIAR_RECEB_ANTECIPADO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PSTATUS | OUT | VARCHAR2 |
| 2 | PMENSAGEM | OUT | VARCHAR2 |
| 3 | PNUMTRANSPAGOADIANTADO | OUT | NUMBER |
| 4 | PCODIGO | OUT | NUMBER |
| 5 | PNUMTRANS | OUT | NUMBER |
| 6 | PCODCLI | IN | NUMBER |
| 7 | PNUMPED | IN | NUMBER |
| 8 | PVALOR | IN | NUMBER |
| 9 | PCODFILIAL | IN | VARCHAR2 |
| 10 | PVALORPEDIDO | IN | NUMBER |
| 11 | PCODCOBPGTO | IN | VARCHAR2 |
| 12 | PDTEMISSAOPED | IN | DATE |
| 13 | PDTGERACAOPGTO | IN | DATE |
| 14 | PDTCONFIRMACAOPGTO | IN | DATE |
| 15 | PDTPGTO | IN | DATE |
| 16 | PMATRICULAGERACAO | IN | NUMBER |
| 17 | PMATRICULACONFIRMACAO | IN | NUMBER |
| 18 | PNSUTEF | IN | VARCHAR2 |
| 19 | PNSUHOST | IN | VARCHAR2 |
| 20 | PCODREDE | IN | VARCHAR2 |
| 21 | PQTDPARCELATEF | IN | NUMBER |
| 22 | PNOME_CARTEIRA_DIGITAL | IN | VARCHAR2 |
| 23 | PCODADMINISTRADORA | IN | VARCHAR2 |
| 24 | PCODBANDEIRA | IN | VARCHAR2 |
| 25 | PNUMTRANSPAGDIGITAL | IN | VARCHAR2 |
| 26 | PNUMCAIXAFISCAL | IN | NUMBER |
| 27 | PCODFUNCCHECKOUT | IN | NUMBER |
| 28 | PNUMCAIXA | IN | NUMBER |
| 29 | PQUITAPCPREST | IN | VARCHAR2 |
| 30 | PEXECUTACOMMITROLLBACK | IN | VARCHAR2 |

#### `ESTORNAR_RECEB_ANTECIPADO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PSTATUS | OUT | VARCHAR2 |
| 2 | PMENSAGEM | OUT | VARCHAR2 |
| 3 | PCODCLI | IN | NUMBER |
| 4 | PNUMPED | IN | NUMBER |
| 5 | PVALOR | IN | NUMBER |
| 6 | PNUMTRANSPAGOADIANTADO | IN | NUMBER |
| 7 | PMATRICULAESTORNO | IN | NUMBER |
| 8 | PEXECUTACOMMITROLLBACK | IN | VARCHAR2 |

#### `ESTORNO_RECEBIMENTO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PMENSAGEM | OUT | VARCHAR2 |
| 2 | PNUMTRANSPAGADIANTADO | IN | NUMBER |
| 3 | PMATRICULA | IN | NUMBER |

#### `PKG_RECEBIMENTOANTECIPADO`

*Sem parâmetros.*

#### `SOLICITA_CANCELAMENTO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PMENSAGEM | OUT | VARCHAR2 |
| 2 | PNUMTRANSPAGADIANTADO | IN | NUMBER |
| 3 | PMATRICULA | IN | NUMBER |

---
*Documentação gerada automaticamente.*
