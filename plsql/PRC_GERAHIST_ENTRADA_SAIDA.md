# ⚙️ PROCEDURE: PRC_GERAHIST_ENTRADA_SAIDA

**Tabelas `PC*` referenciadas:** [PCCLIENT](../tables/core/PCCLIENT.md), [PCCONSUM](../tables/outros/PCCONSUM.md), [PCESTNFENTC](../tables/fiscal/PCESTNFENTC.md), [PCESTNFENTI](../tables/fiscal/PCESTNFENTI.md), [PCFILIAL](../tables/core/PCFILIAL.md), [PCMOV](../tables/vendas/PCMOV.md), [PCNFENT](../tables/compras/PCNFENT.md)

### Comentários do Código (Oracle)

```text
-----------  -----------------------------------------------------------
```

### Assinaturas e Parâmetros

#### `PRC_GERAHIST_ENTRADA_SAIDA`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PCODFILIAL | IN | VARCHAR2 |
| 2 | PDTINI | IN | DATE |
| 3 | PDTFIM | IN | DATE |
| 4 | PMSG | OUT | VARCHAR2 |

---
*Documentação gerada automaticamente.*
