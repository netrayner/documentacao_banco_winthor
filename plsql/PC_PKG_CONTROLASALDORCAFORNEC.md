# ⚙️ PACKAGE: PC_PKG_CONTROLASALDORCAFORNEC

**Tabelas `PC*` referenciadas:** [PCCONSUM](../tables/outros/PCCONSUM.md), [PCEMPR](../tables/core/PCEMPR.md), [PCEST](../tables/estoque-wms/PCEST.md), [PCFORNEC](../tables/core/PCFORNEC.md), [PCLOGSALDORCAFORNEC](../tables/financeiro/PCLOGSALDORCAFORNEC.md), [PCMOVSALDORCAFORNEC](../tables/financeiro/PCMOVSALDORCAFORNEC.md), [PCPEDC](../tables/vendas/PCPEDC.md), [PCPEDI](../tables/vendas/PCPEDI.md), [PCPRODUT](../tables/core/PCPRODUT.md), [PCROTINA](../tables/outros/PCROTINA.md), [PCSALDORCAFORNEC](../tables/financeiro/PCSALDORCAFORNEC.md)

### Comentários do Código (Oracle)

```text
Procedure utilizada realizar a movimentação, a mesma não faz chamada da função que retorna o saldo
```

### Assinaturas e Parâmetros

#### `PC_PKG_CONTROLASALDORCAFORNEC`

*Sem parâmetros.*

#### `PRC_ATUALIZA_MOVSALDORCAFORNEC`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_DATA_INICIO | IN | DATE |

#### `PRC_CANCELARITEM`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_CODUSUR | IN | NUMBER |
| 2 | P_NUMPED | IN | NUMBER |
| 3 | P_CODFORNEC | IN | NUMBER |
| 4 | P_CODPROD | IN | NUMBER |
| 5 | P_NUMSEQ | IN | NUMBER |
| 6 | P_CODROTINA | IN | NUMBER |
| 7 | P_CODFUNC | IN | NUMBER |
| 8 | P_MENSAGEM | OUT | VARCHAR2 |

#### `PRC_MOVIMENTASALDORCAFORNEC`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_CODUSUR | IN | NUMBER |
| 2 | P_NUMPED | IN | NUMBER |
| 3 | P_CODROTINA | IN | NUMBER |
| 4 | P_CODFUNC | IN | NUMBER |
| 5 | P_CODFILIAL | IN | VARCHAR2 |
| 6 | P_MENSAGEM | OUT | VARCHAR2 |

#### `PRC_VALIDAITEMSALDORCAFORNEC`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_CODUSUR | IN | NUMBER |
| 2 | P_NUMPED | IN | NUMBER |
| 3 | P_CODFORNEC | IN | NUMBER |
| 4 | P_CODPROD | IN | NUMBER |
| 5 | P_NUMSEQ | IN | NUMBER |
| 6 | P_NUMSEQANT | IN | NUMBER |
| 7 | P_PVENDA | IN | NUMBER |
| 8 | P_PBASERCA | IN | NUMBER |
| 9 | P_QT | IN | NUMBER |
| 10 | P_CODROTINA | IN | NUMBER |
| 11 | P_CODFUNC | IN | NUMBER |
| 12 | P_CODFILIAL | IN | VARCHAR2 |
| 13 | P_MENSAGEM | OUT | VARCHAR2 |

---
*Documentação gerada automaticamente.*
