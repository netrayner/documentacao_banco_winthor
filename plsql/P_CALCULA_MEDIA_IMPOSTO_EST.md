# ⚙️ PROCEDURE: P_CALCULA_MEDIA_IMPOSTO_EST

**Tabelas `PC*` referenciadas:** [PCHISTEST](../tables/estoque-wms/PCHISTEST.md), [PCLISTAPROD_TMP](../tables/fiscal/PCLISTAPROD_TMP.md), [PCMOV](../tables/vendas/PCMOV.md), [PCMOVCOMPLE](../tables/vendas/PCMOVCOMPLE.md), [PCNFENT](../tables/compras/PCNFENT.md)

### Comentários do Código (Oracle)

```text
Programa criado para manter um conta corrente das saidas com relação
às entradas - UEPS
V_DIFERENCA_QT_ESTOQUE   NUMBER;
AND V.CODPROD IN ()
```

### Assinaturas e Parâmetros

#### `P_CALCULA_MEDIA_IMPOSTO_EST`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PCODFILIAL | IN | VARCHAR2 |
| 2 | PDTINICIAL | IN | DATE |
| 3 | PDTFINAL | IN | DATE |
| 4 | PCALCULAMEDIACOMBASEQTDESTOQUE | IN | VARCHAR2 |
| 5 | PATUALIZAMEDIADIASEGUINTEENT | IN | VARCHAR2 |
| 6 | PQTMESES_ENT | IN | NUMBER |
| 7 | MSG | OUT | VARCHAR2 |

---
*Documentação gerada automaticamente.*
