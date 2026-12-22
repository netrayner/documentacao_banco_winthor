# ⚙️ PROCEDURE: P_CTBIMPORTACAO

**Tabelas `PC*` referenciadas:** [PCFILASALDOCNB](../tables/financeiro/PCFILASALDOCNB.md), [PCHISTORICO](../tables/fiscal/PCHISTORICO.md), [PCLANC](../tables/financeiro/PCLANC.md), [PCLANCAMENTO](../tables/financeiro/PCLANCAMENTO.md), [PCLOGINTEGRACAOCTB](../tables/outros/PCLOGINTEGRACAOCTB.md), [PCLOGLANCAMENTO](../tables/financeiro/PCLOGLANCAMENTO.md), [PCMODELOPC](../tables/outros/PCMODELOPC.md), [PCRATEIOCONTABILCC](../tables/financeiro/PCRATEIOCONTABILCC.md), [PCREGRAINTEGRACAOCTB](../tables/outros/PCREGRAINTEGRACAOCTB.md)

### Comentários do Código (Oracle)

```text
CURSOR
RECORD PARA TOTALIZAÇÃO CENTRO DE CUSTOS
CURSOR QUE CONTÉM OS LANCAMENTOS PAIS....
```

### Assinaturas e Parâmetros

#### `P_CTBIMPORTACAO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PCODFILIAL | IN | VARCHAR2 |
| 2 | PCODREGRA | IN | NUMBER |
| 3 | PDTINICIO | IN | DATE |
| 4 | PDTFINAL | IN | DATE |
| 5 | PCODFUNC | IN | NUMBER |
| 6 | PCAMPOSJOINCC | IN | VARCHAR2 |
| 7 | RETORNO | OUT | VARCHAR2 |

---
*Documentação gerada automaticamente.*
