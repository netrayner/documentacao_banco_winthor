# ⚙️ PROCEDURE: P_CTBCONTABILIZALANCAMENTOS

**Tabelas `PC*` referenciadas:** [PCCENTROCUSTO](../tables/fiscal/PCCENTROCUSTO.md), [PCCENTRORECEITA](../tables/outros/PCCENTRORECEITA.md), [PCCONSOLIDARECEITA](../tables/outros/PCCONSOLIDARECEITA.md), [PCENCERRAMENTO](../tables/outros/PCENCERRAMENTO.md), [PCFILASALDOCNB](../tables/financeiro/PCFILASALDOCNB.md), [PCITENSCLASSIFICACAOCR](../tables/outros/PCITENSCLASSIFICACAOCR.md), [PCLANCAMENTO](../tables/financeiro/PCLANCAMENTO.md), [PCLANCINTERMEDIARIA](../tables/financeiro/PCLANCINTERMEDIARIA.md), [PCLANCINTERMEDIARIACC](../tables/financeiro/PCLANCINTERMEDIARIACC.md), [PCLOGLANCAMENTO](../tables/financeiro/PCLOGLANCAMENTO.md), [PCMODELOPC](../tables/outros/PCMODELOPC.md), [PCPRODCIAP](../tables/fiscal/PCPRODCIAP.md), [PCRATEIOCONTABILCC](../tables/financeiro/PCRATEIOCONTABILCC.md), [PCRATEIOCONTABILCR](../tables/financeiro/PCRATEIOCONTABILCR.md), [PCREGRACONTABIL](../tables/financeiro/PCREGRACONTABIL.md)

### Comentários do Código (Oracle)

```text
VARIÁVEIS
```

### Assinaturas e Parâmetros

#### `P_CTBCONTABILIZALANCAMENTOS`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PCODFILIAL | IN | VARCHAR2 |
| 2 | PCODREGRA | IN | NUMBER |
| 3 | PDTINICIO | IN | DATE |
| 4 | PDTFINAL | IN | DATE |
| 5 | PCODPLANOCONTA | IN | NUMBER |
| 6 | PCODFUNCLOGADO | IN | NUMBER |
| 7 | PGERAADVERTENCIAS | IN | VARCHAR2 |
| 8 | PCONSOLIDAR | IN | VARCHAR2 |
| 9 | RESULTADO | OUT | VARCHAR2 |

---
*Documentação gerada automaticamente.*
