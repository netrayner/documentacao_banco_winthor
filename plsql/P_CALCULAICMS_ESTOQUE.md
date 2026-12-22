# ⚙️ PROCEDURE: P_CALCULAICMS_ESTOQUE

**Tabelas `PC*` referenciadas:** [PCCLIENT](../tables/core/PCCLIENT.md), [PCHISTEST](../tables/estoque-wms/PCHISTEST.md), [PCMOV](../tables/vendas/PCMOV.md), [PCNFENT](../tables/compras/PCNFENT.md), [PCNFSAID](../tables/vendas/PCNFSAID.md), [PCTEMP_ENTRADA_ESTOQUE](../tables/fiscal/PCTEMP_ENTRADA_ESTOQUE.md)

### Comentários do Código (Oracle)

```text
Parametro PTIPOREG88MG
1 - Aquisições do período
2 - Produtos contidos no estoque
3 - Produtos contidos no estoque inclusive aquisições do período
4 - Entradas de produtos vendidos fora do estado ou orgão publico estadual
CONSTANTES
Variáveis
movimentação de entrada dentro do período de todos os produtos
Inserindo dados temporarios (itens da entrada que compoem o ICMS)
```

### Assinaturas e Parâmetros

#### `P_CALCULAICMS_ESTOQUE`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PCODFILIAL | IN | VARCHAR2 |
| 2 | PDTESTOQUE | IN | DATE |
| 3 | PDATAINICIAL | IN | DATE |
| 4 | PDATAFINAL | IN | DATE |
| 5 | PTIPOREG88MG | IN | NUMBER |
| 6 | MSG | OUT | VARCHAR2 |

---
*Documentação gerada automaticamente.*
