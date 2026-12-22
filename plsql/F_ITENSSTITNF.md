# ⚙️ FUNCTION: F_ITENSSTITNF

**Tabelas `PC*` referenciadas:** [PCCLIENT](../tables/core/PCCLIENT.md), [PCDADOSGENERICOS](../tables/outros/PCDADOSGENERICOS.md), [PCFILIAL](../tables/core/PCFILIAL.md), [PCFORNEC](../tables/core/PCFORNEC.md), [PCHISTEST](../tables/estoque-wms/PCHISTEST.md), [PCMOV](../tables/vendas/PCMOV.md), [PCMOVCOMPLE](../tables/vendas/PCMOVCOMPLE.md), [PCNFENT](../tables/compras/PCNFENT.md), [PCPRODUT](../tables/core/PCPRODUT.md)

### Comentários do Código (Oracle)

```text
DECLARES
```

### Assinaturas e Parâmetros

#### `F_ITENSSTITNF`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | TABLE |
| 1 | PCODFILIAL | IN | VARCHAR2 |
| 2 | PDTESTOQUE | IN | DATE |
| 3 | PDATAINICIAL | IN | DATE |
| 4 | PDATAFINAL | IN | DATE |
| 5 | PROTINA | IN | VARCHAR2 |
| 6 | PCONSIDQTDTOTALULTENTRADA | IN | VARCHAR2 |

---
*Documentação gerada automaticamente.*
